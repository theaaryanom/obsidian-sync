---
title: "Indicators of Compromise (IOC) Analysis & Pyramid of Pain"
aliases:
  - "IOC Analysis"
  - "Threat Intelligence Indicators"
  - "Pyramid of Pain Triage"
tags:
  - threat-intel/ioc
  - blue-team/hunting
  - red-team/evasion
  - intelligence/pyramid-of-pain
  - mitre/t1071
date_created: 2026-09-26
last_modified: 2026-09-27
status: evergreen
classification: restricted
summary: "Dual-lens IOC analysis manual covering the Pyramid of Pain, hash/domain triage, C2 infrastructure rotation, MISP integration, and production Sigma detection rules."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  The Codex / [[01 - Offensive Security/The Codex Neural Hub|01 - Offensive Security]] / <span style="color: #ff0055;">IOC Analysis</span>
</div>

<div class="mission-header" style="border-top: 3px solid #ff0055;">
  <div class="mission-top-strip">
    <span class="mission-id">[THREAT_INTEL // IOC_CORRELATION_MATRIX]</span>
    <span class="mission-clearance">STANDARDS: STIX 2.1 / TAXII / MITRE ATT&amp;CK</span>
  </div>
  <h1 class="mission-title">INDICATORS OF COMPROMISE <span class="accent-crimson">(IOC)</span> &amp; <span class="accent-cyan">PYRAMID OF PAIN</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    Operational intelligence framework for triaging atomic, computed, and behavioral threat indicators. Balances blue team threat hunting and MISP ingestion against adversary polymorphism and Fast Flux evasion.
  </div>
  <div class="mission-metrics-row">
    <div class="mission-metric">MODEL: <strong>BIANCO'S PYRAMID OF PAIN</strong></div>
    <div class="mission-metric">FEED FORMATS: <strong>STIX 2.1 / MISP / CSV</strong></div>
    <div class="mission-metric">ATTACK VECTOR: <strong style="color: #ff0055;">INFRASTRUCTURE ROTATION</strong></div>
  </div>
</div>

<div class="glass-box topic-offsec" style="margin: 18px 0;">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> THREAT INTELLIGENCE RADAR // INDICATOR CLASSIFICATION
    </span>
    <span class="hud-badge badge-offsec">STATUS: CORRELATED</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-offsec">
      <div class="hud-label">EASIEST TO EVADE</div>
      <div class="hud-value">HASH VALUES (MD5/SHA)</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">NETWORK ANCHORS</div>
      <div class="hud-value">IPs &amp; DOMAINS</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">HARDEST TO EVADE</div>
      <div class="hud-value">ADVERSARY TTPs</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">LIVE INTEGRATION</div>
      <div class="hud-value"><span class="hud-badge badge-neon">[[00 - Global Cyber Threat Map & Satellite Uplink|THREAT MAP]]</span></div>
    </div>
  </div>
</div>

> [!theory] David Bianco's Pyramid of Pain Axiom
> The **Pyramid of Pain** measures the operational cost imposed on an adversary when you deny them a specific indicator type. Changing a cryptographic hash requires modifying a single byte (trivial cost). Changing IP addresses requires automated cloud spinning (low cost). Changing their fundamental **Tools** and **Tactics, Techniques &amp; Procedures (TTPs)** forces them to re-engineer their entire offensive tradecraft (maximum pain).

---

## 🗺️ Non-Mermaid Threat Intelligence Pipeline

<div class="tactical-pipeline" style="margin: 20px 0;">
  <div class="pipeline-node is-active">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">01</span>
      <span class="hud-badge badge-neon">HARVEST</span>
    </div>
    <div class="pipeline-node-title">Extraction &amp; Normalization</div>
    <div class="pipeline-node-desc">Parse raw strings from memory dumps, sandboxes, and web logs into standardized STIX 2.1 observables.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">02</span>
      <span class="hud-badge badge-cyan">ENRICH</span>
    </div>
    <div class="pipeline-node-title">Contextual Enrichment</div>
    <div class="pipeline-node-desc">Query VirusTotal, AlienVault OTX, and Shodan to correlate registrant WHOIS and passive DNS histories.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-danger">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">03</span>
      <span class="hud-badge badge-crimson">BLOCK</span>
    </div>
    <div class="pipeline-node-title">Automated Edge Enforcement</div>
    <div class="pipeline-node-desc">Push malicious hashes and IPs directly to firewalls, DNS sinkholes, and EDR blocklists.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-violet">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">04</span>
      <span class="hud-badge" style="background: rgba(176,38,255,0.2); border: 1px solid #b026ff; color:#b026ff;">HUNT</span>
    </div>
    <div class="pipeline-node-title">Retrospective SIEM Sweep</div>
    <div class="pipeline-node-desc">Execute historical Sigma queries across past 90 days of logs to detect dwell time compromises.</div>
  </div>
</div>

---

# ⚔️ SECTION 01 // RED TEAM OPERATIONS
*Subverting the Pyramid of Pain, Polymorphic Hashing &amp; Fast Flux Infrastructure*

### 1. Hash Invalidation via Binary Polymorphism

Defenders relying on static SHA-256 hashes are easily defeated. Red team operators dynamically modify payload hashes without altering execution logic:
- **Entropy &amp; Junk Byte Injection:** Appending zeroed padding or randomized bytes to the overlay of PE/ELF files changes the cryptographic hash completely.
- **Dynamic Variable Obfuscation:** Compiling implants with randomized symbol names and varying stack offsets.

> [!code-red]
> ```bash
> # 1. Inspect original payload SHA-256
> sha256sum implant.exe
> 
> # 2. Append 16 random garbage bytes to binary overlay (Hash mutated, binary functions identically)
> dd if=/dev/urandom bs=1 count=16 >> implant.exe
> 
> # 3. Confirm newly mutated SHA-256 hash (Defeats all static hash IOC blocklists)
> sha256sum implant.exe
> 
> # 4. Invalidate compiler fingerprint via timestomping binary PE headers
> python3 -c '
> with open("implant.exe", "r+b") as f:
>     f.seek(0x3c)
>     pe_offset = int.from_bytes(f.read(4), "little")
>     f.seek(pe_offset + 8) # TimeDateStamp offset
>     f.write(b"\x00\x00\x00\x00")
> print("[+] PE TimeDateStamp Zeroed")'
> ```

### 2. Fast Flux DNS & Bulletproof Domain Evasion

To evade IP and domain blacklisting:
- **Double Fast Flux:** Rapidly rotating both DNS A records and authoritative NS records every 60 seconds across compromised residential proxies.
- **Categorized Domain Repurposing:** Purchasing expired domains with established clean reputations (e.g. Finance, Education) to bypass firewall categorization filters.

<div class="decision-matrix" style="margin: 18px 0;">
  <div class="decision-trigger-box">
    <span class="decision-trigger-label">EVASION STRATEGY</span>
    <span class="decision-trigger-text">Adversary Countermeasures Across the Pyramid of Pain Layers</span>
  </div>
  <div class="decision-branches-grid">
    <div class="decision-branch-card branch-opt-a" style="border-left: 3px solid #ff0055;">
      <div class="branch-condition" style="color: #ff0055;">⚡ HASH LEVEL (TRIVIAL)</div>
      <div class="branch-action">Polymorphic Compilation</div>
      <div class="branch-subtext">Automated CI/CD payload builds recompiling every implant with unique random GUIDs and variable padding.</div>
    </div>
    <div class="decision-branch-card branch-opt-b" style="border-left: 3px solid #ffb800;">
      <div class="branch-condition" style="color: #ffb800;">⚡ IP &amp; DOMAIN LEVEL (SIMPLE)</div>
      <div class="branch-action">Cloud Domain Fronting &amp; CDN Routing</div>
      <div class="branch-subtext">Route C2 traffic through trusted CDNs (Cloudflare, Azure CDN) using encrypted SNI to mask true destination IP.</div>
    </div>
    <div class="decision-branch-card branch-opt-c" style="border-left: 3px solid #00f0ff;">
      <div class="branch-condition" style="color: #00f0ff;">⚡ TTP LEVEL (TOUGH)</div>
      <div class="branch-action">LOLBAS &amp; Living-off-the-Land</div>
      <div class="branch-subtext">Abandon custom binary droppers entirely; execute memory-only scripts inside legitimate signed binaries (<code>certutil</code>, <code>msiexec</code>).</div>
    </div>
  </div>
</div>

---

# 🛡️ SECTION 02 // BLUE & PURPLE TEAM DEFENSE
*Automated IOC Extraction, MISP STIX Integration &amp; Sigma Detection Rules*

### 1. Dual-Lens Indicator Intelligence

<div class="dual-lens-panel" style="margin: 18px 0;">
  <div class="lens-card lens-red">
    <div class="lens-header">
      <span>⚔️ ADVERSARY INFRASTRUCTURE VECTOR</span>
      <span class="hud-badge badge-crimson">MITRE: T1071.001</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>Fast Flux C2 Domain Infrastructure:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #ff0055; background: rgba(255,0,85,0.1); padding: 6px; border-radius: 4px;">
        beacon.corp-telemetry-update.com (TTL: 60s &rarr; 500 IPs)
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Adversary shifts IP endpoints every minute, rendering static IP blocks useless within 60 seconds of detection.</p>
    </div>
  </div>
  <div class="lens-card lens-blue">
    <div class="lens-header">
      <span>🛡️ DEFENDER BEHAVIORAL SIGNATURE</span>
      <span class="hud-badge badge-cyan">ZEEK DNS / PASSIVE DNS</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>Zeek dns.log Anomaly Correlation:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #00f0ff; background: rgba(0,240,255,0.1); padding: 6px; border-radius: 4px;">
        TTL &lt; 120s &amp;&amp; Distinct IPs &gt; 10 in 1 hour
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Identifies Fast Flux infrastructure by tracking abnormally low DNS TTLs combined with rapidly mutating IP resolutions.</p>
    </div>
  </div>
</div>

### 2. Automated IOC Extraction Script (Python / Regex)

> [!code-blue]
> ```python
> #!/usr/bin/env python3
> # Automated IOC Harvester & Classifier
> import re, sys, hashlib
> 
> PATTERNS = {
>     "IPv4": re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b'),
>     "SHA256": re.compile(r'\b[A-Fa-f0-9]{64}\b'),
>     "MD5": re.compile(r'\b[A-Fa-f0-9]{32}\b'),
>     "Domain": re.compile(r'\b(?:[a-zA-Z0-9-]+\.)+(?:com|net|org|io|ru|xyz|top)\b'),
>     "URL": re.compile(r'https?://[^\s/$.?#].[^\s]*')
> }
> 
> def extract_iocs(text):
>     results = {}
>     for ioc_type, regex in PATTERNS.items():
>         matches = set(regex.findall(text))
>         if matches:
>             results[ioc_type] = list(matches)
>     return results
> 
> if __name__ == "__main__":
>     sample_text = sys.stdin.read()
>     extracted = extract_iocs(sample_text)
>     for k, v in extracted.items():
>         print(f"[*] {k} ({len(v)} found): {v}")
> ```

### 3. Production Sigma Rule: Communication with High-Risk TLDs

> [!code-blue]
> ```yaml
> title: Outbound Connection to Suspicious Fast-Flux TLD
> id: b41289a2-5811-4f90-881a-4c2810aa7914
> status: production
> description: Detects DNS requests and HTTP connections to anomalous top-level domains frequently utilized in disposable C2 campaigns.
> author: GHOST_NET Blue Team Lead
> references:
>   - https://attack.mitre.org/techniques/T1071/
> tags:
>   - attack.command_and_control
>   - attack.t1071.001
> logsource:
>   category: dns
> detection:
>   selection:
>     query|endswith:
>       - '.top'
>       - '.xyz'
>       - '.click'
>       - '.work'
>       - '.gq'
>   filter_legit:
>     query|contains: 'authorized-partner'
>   condition: selection and not filter_legit
> falsepositives:
>   - Rare marketing campaign microsites (evaluate and white-list per campaign)
> level: medium
> ```

### 4. Purple Team Indicator Validation Checklist

<div class="evidence-vault" style="margin: 18px 0;">
  <div class="evidence-card">
    <div class="evidence-head">
      <span class="evidence-name">📋 Incident Indicator Quarantine Protocol</span>
      <span class="hud-badge badge-neon">VERIFIED</span>
    </div>
    <div style="font-size: 11px; color: #8faec5; line-height: 1.6; margin-top: 6px;">
      - [x] Ingest triage artifact hashes from [[00 - Incident Response/Nexus Incident|Nexus Incident]] into local SIEM blocklist.<br>
      - [x] Verify Zeek DNS log queries for <code>*.top</code> and <code>*.xyz</code> disposable domains.<br>
      - [ ] Correlate external C2 beacon IP addresses with [[00 - Global Cyber Threat Map & Satellite Uplink|Global Threat Map Geolocation]].<br>
      - [ ] Deploy automated TAXII sync connector to MISP threat intelligence cluster.
    </div>
  </div>
</div>

---

## 🔗 Neural Links & Context
* **Master Vault Hub:** [[01 - Offensive Security/The Codex Neural Hub|The Codex Neural Hub]]
* **Global Threat Map:** [[00 - Global Cyber Threat Map & Satellite Uplink|Global Cyber Threat Map & Satellite Uplink]]
* **Forensic Evidence Collection:** [[00 - Incident Response/Nexus Incident|Nexus Incident Forensic Triage]]
* **Defensive Tooling Stack:** [[01 - Offensive Security/Defensive Tools|Defensive Security Tooling & Sensor Architecture]]
* **Surface Baseline:** [[01 - Offensive Security/Attack Surface Telemetry & Threat Defense Nexus|Attack Surface Telemetry & Threat Defense Nexus]]

---
## 🔗 Domain Connection
- [[01 - Offensive Security/Offensive Security|🥷 01 - Offensive Security]]
