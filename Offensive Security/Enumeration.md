---
title: "Network & Service Enumeration Workflows"
aliases:
  - "Target Enumeration"
  - "Service Fingerprinting"
  - "Network Enumeration"
  - "Port Scanning & Service Discovery"
tags:
  - offensive-security/enumeration
  - nmap/scanning
  - reconnaissance/network
  - defense/detection
  - blue-team/zeek
  - mitre/t1046
date_created: 2026-09-26
last_modified: 2026-09-27
status: evergreen
classification: restricted
summary: "Dual-lens network enumeration manual covering stealth SYN/FIN/Xmas scanning, IDS evasion, banner grabbing, Zeek conn.log analysis, Suricata signatures, and production Sigma detection rules."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  The Codex / [[01 - Offensive Security/The Codex Neural Hub|01 - Offensive Security]] / <span style="color: #ff0055;">Enumeration</span>
</div>

<div class="cyber-bar-header">
  <div class="cyber-bar-left">
    <div class="cyber-bar-breadcrumb">[OP_NODE: OFFSEC-0x02 // PHASE: RECON // T1046]</div>
    <h1 class="cyber-bar-title">Network &amp; Service Enumeration Workflows</h1>
  </div>
  <div class="cyber-bar-right">
    <span class="hud-badge badge-crimson">RED: PROBING</span>
    <span class="hud-badge badge-cyan">BLUE: ZEEK / SIGMA</span>
  </div>
</div>

<div class="glass-box topic-offsec" style="margin: 18px 0;">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> RECONNAISSANCE ENGINE // SURFACE PROBING
    </span>
    <span class="hud-badge badge-offsec">PHASE: ENUMERATION</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-offsec">
      <div class="hud-label">ENGAGEMENT SCOPE</div>
      <div class="hud-value">GREY / BLACK BOX</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">PRIMARY TOOLS</div>
      <div class="hud-value">NMAP / MASSCAN / NC</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">MITRE ATT&amp;CK</div>
      <div class="hud-value">T1046 (SERVICE DISCOVERY)</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">DOWNSTREAM PIVOT</div>
      <div class="hud-value"><span class="hud-badge badge-neon">[[01 - Offensive Security/Initial FootHold|INITIAL FOOTHOLD]]</span></div>
    </div>
  </div>
</div>

> [!insight] The Iterative Reconnaissance Axiom
> Enumeration is not an isolated step—it is an aggressive feedback loop. Initial high-speed sweeps map reachable IP boundaries; targeted TCP/UDP probes isolate listening sockets; banner grabbing confirms service identity; and targeted scripting interrogates application logic. The reliability of your initial foothold is directly dictated by the mathematical precision of your enumeration telemetry.

---

## 🗺️ Non-Mermaid Tactical Enumeration Pipeline

<div class="tactical-pipeline" style="margin: 20px 0;">
  <div class="pipeline-node is-active">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">01</span>
      <span class="hud-badge badge-neon">SWEEP</span>
    </div>
    <div class="pipeline-node-title">Host &amp; Fast Port Discovery</div>
    <div class="pipeline-node-desc">SYN sweep top 1,000 ports via <code>nmap -sS --open</code> or stateless Masscan.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">02</span>
      <span class="hud-badge badge-cyan">BANNER</span>
    </div>
    <div class="pipeline-node-title">Raw Protocol Grabbing</div>
    <div class="pipeline-node-desc">Socket negotiation via Netcat &amp; OpenSSL to strip software headers.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-danger">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">03</span>
      <span class="hud-badge badge-crimson">AUDIT</span>
    </div>
    <div class="pipeline-node-title">Deep Version &amp; NSE Probing</div>
    <div class="pipeline-node-desc">Full 65,535 scan (<code>-p-</code>) and non-destructive NSE scripts on open ports.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-violet">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">04</span>
      <span class="hud-badge" style="background: rgba(176,38,255,0.2); border: 1px solid #b026ff; color:#b026ff;">PIVOT</span>
    </div>
    <div class="pipeline-node-title">Weaponization Gateway</div>
    <div class="pipeline-node-desc">Transfer confirmed services to [[01 - Offensive Security/Initial FootHold|Initial Foothold]] &amp; [[01 - Offensive Security/Types Of Shells|Shell Forge]].</div>
  </div>
</div>

---

# ⚔️ SECTION 01 // RED TEAM OPERATIONS
*Advanced Weaponization, Evasion Mechanics &amp; Tactical Port Fingerprinting*

### 1. Multi-Stage Scanning & Evasion Syntax

High-volume scanning with default flags triggers instantaneous SOC threshold alerts and IP shun policies. Red team operators must throttle packet transmission rates, fragment IP headers, randomize decoy origins, and manipulate source ports.

> [!code-red]
> ```bash
> # STAGE 1: Ultra-fast top 1,000 port SYN sweep (raw packet speed)
> sudo nmap -sS -n --open -T4 --min-rate 1000 -oA recon_fast_syn 10.129.42.190
> 
> # STAGE 2: Full 65,535 TCP port background discovery
> sudo nmap -sS -n -p- --open --min-rate 2500 -oA recon_full_tcp 10.129.42.190 &
> 
> # STAGE 3: Stealth Evasion Scan (MTU fragmentation + 10 random decoys + DNS source port)
> sudo nmap -sS -Pn -n --mtu 24 -D RND:10 -g 53 --scan-delay 150ms -p 22,80,443,445 10.129.42.190
> 
> # STAGE 4: Targeted Service Fingerprinting & Safe NSE Scripts
> sudo nmap -sV -sC --version-intensity 7 -p 22,80,443 -oA recon_services 10.129.42.190
> 
> # STAGE 5: High-value UDP sweep (DNS, SNMP, NTP, TFTP, Kerberos, IKE)
> sudo nmap -sU --open -p 53,69,88,123,161,500 -oA recon_udp 10.129.42.190
> ```

### 2. Scanning Archetype Decision Matrix

<div class="decision-matrix" style="margin: 18px 0;">
  <div class="decision-trigger-box">
    <span class="decision-trigger-label">SELECTION</span>
    <span class="decision-trigger-text">Network Security Context: Firewall / WAF / IDS Filtering Strategy</span>
  </div>
  <div class="decision-branches-grid">
    <div class="decision-branch-card branch-opt-a" style="border-left: 3px solid #00f0ff;">
      <div class="branch-condition" style="color: #00f0ff;">⚡ STATEFUL FIREWALL FILTERING SYN</div>
      <div class="branch-action">FIN / NULL / Xmas Scans (<code>-sF / -sN / -sX</code>)</div>
      <div class="branch-subtext">Exploits RFC 793 loophole: closed ports reply with RST; open ports silently drop non-SYN packets. Bypasses naive stateless packet filters.</div>
    </div>
    <div class="decision-branch-card branch-opt-b" style="border-left: 3px solid #b026ff;">
      <div class="branch-condition" style="color: #b026ff;">⚡ AGGRESSIVE SOC IPS MONITORING</div>
      <div class="branch-action">Decoy Flooding &amp; Source Spoofing (<code>-D RND:20 -g 53</code>)</div>
      <div class="branch-subtext">Mixes your true IP address with 20 spoofed alive hosts. Floods SIEM with conflicting attribution, preventing single-IP blocklisting.</div>
    </div>
    <div class="decision-branch-card branch-opt-c" style="border-left: 3px solid #ff0055;">
      <div class="branch-condition" style="color: #ff0055;">⚡ DEEP PACKET INSPECTION (DPI)</div>
      <div class="branch-action">MTU Packet Fragmentation &amp; Padding (<code>--mtu 16 --data-length 32</code>)</div>
      <div class="branch-subtext">Splits the TCP header across multiple 16-byte IP fragments and appends random garbage bytes to defeat signature matching engines.</div>
    </div>
  </div>
</div>

### 3. Raw Socket Banner Grabbing & Protocol Interrogation

When automated scanners report ambiguous version strings, interactive socket interrogation reveals raw server headers, OS builds, and internal backend routing.

> [!code-purple]
> ```bash
> # 1. Direct cleartext banner grabbing with netcat
> nc -nv -w 3 10.129.42.190 22
> nc -nv -w 3 10.129.42.190 80
> 
> # 2. Encrypted TLS service banner extraction with OpenSSL s_client
> openssl s_client -connect 10.129.42.190:443 -brief
> 
> # 3. Low-level HTTP server header probe
> printf "HEAD / HTTP/1.1\r\nHost: 10.129.42.190\r\nConnection: close\r\n\r\n" | nc -nv 10.129.42.190 80
> 
> # 4. Anonymous SMB null-session enumeration
> smbclient -N -L //10.129.42.190
> rpcclient -U "" -N 10.129.42.190 -c "enumdomusers; querydominfo"
> ```

---

# 🛡️ SECTION 02 // BLUE & PURPLE TEAM DEFENSE
*Network Forensics, Suricata Signatures, Zeek Telemetry &amp; Detection Engineering*

### 1. Network Telemetry & Artifact Signatures

Network scanners generate distinct network-layer footprints:
- **SYN Half-Open Scans:** Flood of TCP SYN packets followed immediately by RST packets without completing the 3-way handshake (`SYN` $\to$ `SYN-ACK` $\to$ `RST`).
- **Xmas Scans:** Packets with `FIN, PSH, URG` flags active simultaneously, violating RFC standards.
- **Zeek `weird.log` & `conn.log`:** Flags connections with `history` strings `ShAdD` (SYN scan) or `S0` (connection attempt with zero reply).

<div class="dual-lens-panel" style="margin: 18px 0;">
  <div class="lens-card lens-red">
    <div class="lens-header">
      <span>⚔️ ADVERSARY ATTACK VECTOR</span>
      <span class="hud-badge badge-crimson">MITRE: T1046</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>SYN Port Sweep &amp; Service Fingerprinting:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #ff0055; background: rgba(255,0,85,0.1); padding: 6px; border-radius: 4px;">
        nmap -sS -sV -p 1-65535 10.129.42.190
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Adversary rapidly discovers all listening TCP ports and fingerprints daemon versions to identify exploitable CVEs.</p>
    </div>
  </div>
  <div class="lens-card lens-blue">
    <div class="lens-header">
      <span>🛡️ DEFENDER DETECTION SIGNATURE</span>
      <span class="hud-badge badge-cyan">SURICATA / ZEEK / SYSMON</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>Suricata Portscan Signature + Zeek conn.log:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #00f0ff; background: rgba(0,240,255,0.1); padding: 6px; border-radius: 4px;">
        alert tcp $EXTERNAL_NET any -> $HOME_NET any (flags:SFPU; sid:2000001;)
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Triggers alert on illegal TCP flag combinations and threshold rates exceeding 15 unique destination ports in under 3 seconds.</p>
    </div>
  </div>
</div>

### 2. Suricata & Snort Network Intrusion Detection Rules

> [!code-blue]
> ```yaml
> # Suricata Signature: High-Speed SYN Sweep Detection
> alert tcp $EXTERNAL_NET any -> $HOME_NET any (
>     msg:"GHOST_NET - Rapid Inbound TCP SYN Port Sweep Detected";
>     flags:S,12;
>     threshold:type both, track by_src, count 20, seconds 2;
>     classtype:attempted-recon;
>     sid:3000010;
>     rev:1;
> )
> 
> # Suricata Signature: Nmap TCP Xmas Tree Scan Pattern
> alert tcp $EXTERNAL_NET any -> $HOME_NET any (
>     msg:"GHOST_NET - Nmap TCP Xmas Scan Detected";
>     flags:FPU,12;
>     classtype:attempted-recon;
>     sid:3000011;
>     rev:1;
> )
> ```

### 3. Production Sigma Rule: Rapid Port Scanning Activity

> [!code-blue]
> ```yaml
> title: Rapid Network Service Scanning & Port Sweep
> id: 4f1349a7-9304-4b55-a226-e17f09f0df11
> status: production
> description: Detects a single external host connecting to an anomalous count of destination ports within a short time window.
> author: GHOST_NET Blue Team Lead
> references:
>   - https://attack.mitre.org/techniques/T1046/
> tags:
>   - attack.discovery
>   - attack.t1046
> logsource:
>   category: firewall
> detection:
>   selection:
>     action: 
>       - 'blocked'
>       - 'denied'
>       - 'rejected'
>   timeframe: 10s
>   condition: selection | count(destination.port) by source.ip > 25
> falsepositives:
>   - Vulnerability scanners authorized during maintenance windows
>   - High-throughput DNS or load-balancer healthcheck nodes
> level: high
> ```

### 4. Purple Team Emulation & Validation Checklist

<div class="evidence-vault" style="margin: 18px 0;">
  <div class="evidence-card">
    <div class="evidence-head">
      <span class="evidence-name">📋 Atomic Red Team // T1046 Port Discovery Emulation</span>
      <span class="hud-badge badge-neon">VERIFIED</span>
    </div>
    <div style="font-size: 11px; color: #8faec5; line-height: 1.6; margin-top: 6px;">
      <strong>Execution Command:</strong> <code>nmap -sS -p 1-1024 10.129.42.190</code><br>
      <strong>Target SIEM Index:</strong> <code>zeek-conn-*</code> &amp; <code>firewall-*</code><br>
      <strong>Expected Metric:</strong> Zeek produces <code>weird</code> record: <code>bad_TCP_checksum</code> or <code>SYN_after_close</code>.<br>
      <strong>Mitigation Action:</strong> Deploy <code>iptables -A INPUT -p tcp -m recent --name portscan --set -j DROP</code> to auto-jail scanning origins.
    </div>
  </div>
</div>

---

## 🔗 Neural Links & Context
* **Master Vault Hub:** [[01 - Offensive Security/The Codex Neural Hub|The Codex Neural Hub]]
* **Foundation Primer:** [[01 - Offensive Security/Getting Started|Offensive Security Foundations & Methodologies]]
* **Initial Access & Exploitation:** [[01 - Offensive Security/Initial FootHold|Initial Foothold & Web Shells]]
* **Interactive Shell Forge:** [[01 - Offensive Security/Types Of Shells|Types Of Shells]]
* **Payload Egress & Staging:** [[01 - Offensive Security/File Transfer|File Transfer & Payload Staging]]
* **Kernel & Sockets Telemetry:** [[01 - Offensive Security/Linux Process & System Internals Command Map|Linux Process Internals Map]]
* **Baseline Delta Engine:** [[01 - Offensive Security/Attack Surface Telemetry & Threat Defense Nexus|Attack Surface Telemetry & Threat Defense Nexus]]

---
## 🔗 Domain Connection
- [[01 - Offensive Security/Offensive Security|🥷 01 - Offensive Security]]
