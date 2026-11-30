---
title: "Offensive Security Foundations & Methodologies"
aliases:
  - "Getting Started"
  - "Infosec Getting Started"
  - "OffSec Foundations"
  - "Penetration Testing Lifecycle"
tags:
  - offensive-security/foundations
  - owasp/top-10
  - network/protocols
  - methodology/recon
  - defense/threat-modeling
  - mitre/t1595
date_created: 2026-09-26
last_modified: 2026-09-27
status: evergreen
classification: restricted
summary: "Dual-lens offensive security foundations covering the penetration testing lifecycle, CIA triad inversion, OWASP Top 10 attack mapping, STRIDE threat modeling, and production Sigma detection rules."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  The Codex / [[01 - Offensive Security/The Codex Neural Hub|01 - Offensive Security]] / <span style="color: #ff0055;">Getting Started</span>
</div>

<div class="mission-header" style="border-top: 3px solid #ff0055;">
  <div class="mission-top-strip">
    <span class="mission-id">[OP_NODE: OFFSEC-0x01 // CLEARANCE: RED_TEAM_LEAD]</span>
    <span class="mission-clearance">STANDARDS: PTES / OWASP / ATT&amp;CK</span>
  </div>
  <h1 class="mission-title">OFFENSIVE SECURITY <span class="accent-crimson">FOUNDATIONS</span> &amp; <span class="accent-cyan">METHODOLOGIES</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    Master operational primer bridging offensive adversary tactics and defensive architectural resilience. Establishes the engagement lifecycle from initial scoping to privilege escalation and blue team telemetry ingestion.
  </div>
  <div class="mission-metrics-row">
    <div class="mission-metric">FRAMEWORK: <strong>OWASP TOP 10 (2025/2026)</strong></div>
    <div class="mission-metric">ENGAGEMENT PARADIGMS: <strong>BLACK / GREY / WHITE BOX</strong></div>
    <div class="mission-metric">DEFENSE STANDARD: <strong style="color: #00f0ff;">STRIDE / DREAD</strong></div>
  </div>
</div>

<div class="glass-box topic-offsec" style="margin: 18px 0;">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> RED TEAM METHODOLOGY SUITE // FOUNDATIONS
    </span>
    <span class="hud-badge badge-offsec">PILLAR 01 // OFFENSIVE</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-offsec">
      <div class="hud-label">FRAMEWORK ALIGNMENT</div>
      <div class="hud-value">OWASP TOP 10</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">SCANNING ENGINE</div>
      <div class="hud-value">NMAP / SMB / NC</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">SHELL MECHANICS</div>
      <div class="hud-value">REVERSE / BIND / WEB</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">CORE STANDARD</div>
      <div class="hud-value"><span class="hud-badge badge-neon">PTES / ATT&amp;CK</span></div>
    </div>
  </div>
</div>

> [!insight] The Security Engineering Calculus
> Information security is the systematic discipline of preserving the **CIA Triad** (Confidentiality, Integrity, Availability) across electronic, tangible, and human vectors. In offensive engagements, we model real-world adversary behavior to discover control failures before malicious threat actors exploit them.

---

## 🗺️ Non-Mermaid Penetration Testing Lifecycle

<div class="tactical-pipeline" style="margin: 20px 0;">
  <div class="pipeline-node is-active">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">01</span>
      <span class="hud-badge badge-neon">SCOPE</span>
    </div>
    <div class="pipeline-node-title">[[01 - Offensive Security/Getting Started|Scope &amp; Recon]]</div>
    <div class="pipeline-node-desc">Rules of Engagement, passive OSINT, and attack surface boundaries.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">02</span>
      <span class="hud-badge badge-cyan">PROBE</span>
    </div>
    <div class="pipeline-node-title">[[01 - Offensive Security/Enumeration|Service Discovery]]</div>
    <div class="pipeline-node-desc">Port sweeps, protocol versioning, banner grabbing, and NSE scripting.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-danger">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">03</span>
      <span class="hud-badge badge-crimson">BREACH</span>
    </div>
    <div class="pipeline-node-title">[[01 - Offensive Security/Initial FootHold|Initial Foothold]]</div>
    <div class="pipeline-node-desc">Public exploit weaponization, unrestricted upload, and web shells.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">04</span>
      <span class="hud-badge badge-neon">SHELL</span>
    </div>
    <div class="pipeline-node-title">[[01 - Offensive Security/Types Of Shells|Interactive Access]]</div>
    <div class="pipeline-node-desc">Reverse / Bind shells, TTY stabilization, and command execution.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">05</span>
      <span class="hud-badge badge-cyan">STAGE</span>
    </div>
    <div class="pipeline-node-title">[[01 - Offensive Security/File Transfer|Payload Staging]]</div>
    <div class="pipeline-node-desc">Egress tunnels, base64 memory carving, and LOLBAS downloading.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-violet">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">06</span>
      <span class="hud-badge" style="background: rgba(176,38,255,0.2); border: 1px solid #b026ff; color:#b026ff;">ROOT</span>
    </div>
    <div class="pipeline-node-title">[[01 - Offensive Security/Privilege Escalation|Privilege Escalation]]</div>
    <div class="pipeline-node-desc">SUID binary hijack, token impersonation, and kernel exploitation.</div>
  </div>
</div>

---

# ⚔️ SECTION 01 // RED TEAM OPERATIONS
*Adversary Tradecraft, Scoping Protocols, OWASP Exploitation &amp; Initial Probing*

### 1. The Adversary CIA Triad Inversion

Red team operations systematically weaponize the inverse of the defensive CIA triad:
- **Confidentiality $\to$ Disclosure:** Exfiltrating proprietary source code, credentials, and customer PII via encrypted channels.
- **Integrity $\to$ Alteration:** In-memory patching of security binaries (e.g. `AmsiScanBuffer`), unauthorized database updates, and backdoor insertion.
- **Availability $\to$ Disruption:** Stress-testing infrastructure resilience, resource exhaustion, and simulation of ransomware encryption triggers.

### 2. Assessment Paradigms Matrix

| Engagement Model | Operational Visibility | Strategic Vector | Tactical Footprint |
| :--- | :--- | :--- | :--- |
| **Black-Box** | Zero prior knowledge (IP/Domain only). | Simulates external adversary; uncovers exposed perimeter flaws. | High volume, broad discovery sweeps. |
| **Grey-Box** | Partial knowledge (Subnet, user credentials). | Simulates compromised employee or insider threat. Highly efficient. | Targeted, surgical credential abuse. |
| **White-Box** | Complete access (Source code, diagrams, admin credentials). | Comprehensive audit; discovers architectural and logic flaws. | In-depth code auditing &amp; design review. |

### 3. Tactical Initial Probing & Anonymous Surface Scans

Before engaging in aggressive exploitation, low-noise reconnaissance maps ingress points and misconfigured services.

> [!code-red]
> ```bash
> # 1. Rapid top 1,000 ports discovery (SYN stealth scan, open ports only)
> sudo nmap -sS -n --open -T4 10.129.42.253 -oA initial_recon
> 
> # 2. Comprehensive service versioning and default safe scripts
> sudo nmap -sV -sC -p 21,22,80,443,445 10.129.42.253 -oA service_audit
> 
> # 3. Enumerate open SMB shares anonymously (Null Session)
> smbclient -N -L //10.129.42.253
> 
> # 4. Anonymous LDAP base naming contexts query
> ldapsearch -x -H ldap://10.129.42.253 -s base namingcontexts
> ```

### 4. OWASP Top 10 Web Application Attack Vectors

<div class="decision-matrix" style="margin: 18px 0;">
  <div class="decision-trigger-box">
    <span class="decision-trigger-label">EXPLOIT VECTOR</span>
    <span class="decision-trigger-text">OWASP Top 10 Web Vulnerability Categorization</span>
  </div>
  <div class="decision-branches-grid">
    <div class="decision-branch-card branch-opt-a" style="border-left: 3px solid #ff0055;">
      <div class="branch-condition" style="color: #ff0055;">⚡ A01: BROKEN ACCESS CONTROL</div>
      <div class="branch-action">IDOR &amp; Privilege Escalation</div>
      <div class="branch-subtext">Direct object tampering (e.g. <code>/api/user/1042</code> &rarr; <code>/api/user/1</code>) bypassing UI-layer restrictions to access administrator endpoints.</div>
    </div>
    <div class="decision-branch-card branch-opt-b" style="border-left: 3px solid #ffb800;">
      <div class="branch-condition" style="color: #ffb800;">⚡ A03: INJECTION</div>
      <div class="branch-action">SQLi / Command Injection / SSTI</div>
      <div class="branch-subtext">Untrusted user input executed directly in backend database or shell interpreters (e.g. <code>; /bin/bash -i &gt;&amp; /dev/tcp/...</code>).</div>
    </div>
    <div class="decision-branch-card branch-opt-c" style="border-left: 3px solid #00f0ff;">
      <div class="branch-condition" style="color: #00f0ff;">⚡ A10: SERVER-SIDE REQUEST FORGERY</div>
      <div class="branch-action">Cloud Metadata &amp; Internal Loopback</div>
      <div class="branch-subtext">Coercing the server to fetch <code>http://169.254.169.254/latest/meta-data/</code> to steal temporary STS access keys in AWS/GCP.</div>
    </div>
  </div>
</div>

---

# 🛡️ SECTION 02 // BLUE & PURPLE TEAM DEFENSE
*Threat Modeling (STRIDE), Defense-in-Depth, Windows Event Logging &amp; Sigma Rules*

### 1. Dual-Lens Defensive Architecture

<div class="dual-lens-panel" style="margin: 18px 0;">
  <div class="lens-card lens-red">
    <div class="lens-header">
      <span>⚔️ ADVERSARY VECTOR // INITIAL PROBE</span>
      <span class="hud-badge badge-crimson">MITRE: T1595.001</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>Anonymous SMB &amp; RPC Enumeration:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #ff0055; background: rgba(255,0,85,0.1); padding: 6px; border-radius: 4px;">
        smbclient -N -L //10.129.42.253 &amp;&amp; rpcclient -U "" -N 10.129.42.253
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Adversary maps accessible network shares, pulls domain SID lists, and discovers password policy parameters without valid credentials.</p>
    </div>
  </div>
  <div class="lens-card lens-blue">
    <div class="lens-header">
      <span>🛡️ DEFENDER TELEMETRY // DETECTION</span>
      <span class="hud-badge badge-cyan">EVENT ID 4624 / 5140</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>Windows Security Event ID 4624 (Logon Type 3) + 5140:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #00f0ff; background: rgba(0,240,255,0.1); padding: 6px; border-radius: 4px;">
        LogonType: 3 &amp;&amp; TargetUserName: ANONYMOUS LOGON &amp;&amp; ShareName: *IPC$
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Triggers alerting when anonymous null sessions connect to network administrative shares (<code>IPC$</code>, <code>ADMIN$</code>, <code>C$</code>).</p>
    </div>
  </div>
</div>

### 2. STRIDE Threat Modeling Architecture

| STRIDE Threat | Security Property | Offensive Realization | Defensive Mitigation |
| :--- | :--- | :--- | :--- |
| **Spoofing** | Authenticity | Adversary impersonates trusted user via stolen NTLM hash. | Enforce MFA, SMB signing, and Kerberos armoring (FAST). |
| **Tampering** | Integrity | Adversary modifies payload files or alters database records. | SHA-256 integrity hashing and file integrity monitoring (FIM). |
| **Repudiation** | Non-repudiability | Adversary clears event logs via `wevtutil cl Security`. | Centralized immutable log streaming (WEC / Syslog to SIEM). |
| **Info Disclosure** | Confidentiality | Memory dumping of LSASS credentials via Procdump. | Credential Guard, LSA protection, and EDR kernel hooks. |
| **Denial of Service**| Availability | SYN flood attacks or CPU resource exhaustion. | Rate limiting, SYN cookies, and redundant load balancing. |
| **Elevation of Priv**| Authorization | SUID abuse, sudo caching, or Windows token impersonation. | Enforce Least Privilege and disable `SeImpersonatePrivilege`. |

### 3. Production Sigma Rule: Anonymous SMB Share Enumeration

> [!code-blue]
> ```yaml
> title: Anonymous SMB Null Session Share Enumeration
> id: 7b21849a-e567-4d92-911a-038d58c1aa19
> status: production
> description: Detects network logon attempts utilizing ANONYMOUS LOGON against SMB shares, indicating reconnaissance.
> author: GHOST_NET Blue Team Lead
> references:
>   - https://attack.mitre.org/techniques/T1595/
>   - https://attack.mitre.org/techniques/T1078/
> tags:
>   - attack.reconnaissance
>   - attack.discovery
>   - attack.t1595
>   - attack.t1078
> logsource:
>   product: windows
>   service: security
> detection:
>   selection_logon:
>     EventID: 4624
>     LogonType: 3
>     TargetUserName: 'ANONYMOUS LOGON'
>   selection_share:
>     EventID: 5140
>     ShareName:
>       - '*\IPC$'
>       - '*\ADMIN$'
>       - '*\C$'
>   condition: selection_logon or selection_share
> falsepositives:
>   - Legacy domain controllers in older Windows Server environments (investigate and modernize)
> level: medium
> ```

### 4. Purple Team Verification Checklist

<div class="evidence-vault" style="margin: 18px 0;">
  <div class="evidence-card">
    <div class="evidence-head">
      <span class="evidence-name">📋 Atomic Red Team // T1595.002 Port &amp; Service Probe</span>
      <span class="hud-badge badge-neon">VERIFIED</span>
    </div>
    <div style="font-size: 11px; color: #8faec5; line-height: 1.6; margin-top: 6px;">
      <strong>Execution Vector:</strong> Run <code>smbclient -N -L //&lt;TARGET_IP&gt;</code> from testing node.<br>
      <strong>SIEM Verification:</strong> Confirm Event ID 4624 is received with <code>TargetUserName: ANONYMOUS LOGON</code>.<br>
      <strong>Remediation:</strong> Enforce <code>RestrictNullSessAccess=1</code> in Windows Registry: <code>HKLM\System\CurrentControlSet\Services\LanmanServer\Parameters</code>.
    </div>
  </div>
</div>

---

## 🔗 Neural Links & Context
* **Master Vault Hub:** [[01 - Offensive Security/The Codex Neural Hub|The Codex Neural Hub]]
* **Port &amp; Service Recon:** [[01 - Offensive Security/Enumeration|Network &amp; Service Enumeration Workflows]]
* **Initial Compromise:** [[01 - Offensive Security/Initial FootHold|Initial Foothold &amp; Web Application Exploitation]]
* **Command Execution:** [[01 - Offensive Security/Types Of Shells|Reverse, Bind &amp; Web Shell Mastery]]
* **Payload Egress:** [[01 - Offensive Security/File Transfer|File Transfer &amp; Staging Protocols]]
* **Privilege Escalation:** [[01 - Offensive Security/Privilege Escalation|Local Privilege Escalation (Root UID 0)]]
* **Defensive Baseline:** [[01 - Offensive Security/Attack Surface Telemetry & Threat Defense Nexus|Attack Surface Telemetry &amp; Threat Defense Nexus]]
* **Forensic Triage:** [[00 - Incident Response/Nexus Incident|Nexus Incident Forensic Triage]]

---
## 🔗 Domain Connection
- [[01 - Offensive Security/Offensive Security|🥷 01 - Offensive Security]]
