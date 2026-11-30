---
title: "Threat Intelligence & Adversary Dossiers"
aliases:
  - "Threat Intelligence Studio"
  - "Adversary Dossier Studio"
  - "Target Surface & CTI Systems"
tags:
  - system/design-system
  - ui/threat-intel
  - threat-intel/apt-dossiers
  - reconnaissance/target-matrix
  - codex/tactical-library
date_created: 2026-09-26
last_modified: 2026-09-26
status: Operational Design Studio
progress: 100
summary: "Visual architectures and interactive intelligence profiling widgets for nation-state APT actors, MITRE heatmaps, target infiltration tables, dark web feeds, phishing funnels, and quarantine containment."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  [[00 - Tactical UI Component Library|00 - Tactical UI Library]] / <span style="color: #00F5FF;">04 - Threat Intelligence & Adversary Dossiers</span>
</div>

<!-- MISSION HUD HEADER -->
<div class="mission-header">
  <div class="mission-top-strip">
    <span class="mission-id">[INTEL_STUDIO // ADVERSARY_PROFILING_v3.8]</span>
    <span class="mission-clearance">CLEARANCE: RED_TEAM_LEAD // TOP_SECRET</span>
  </div>
  <h1 class="mission-title">THREAT INTELLIGENCE & <span class="accent-cyan">ADVERSARY</span> <span class="accent-crimson">DOSSIERS</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    Next-generation cyber threat intelligence (CTI) visualization: nation-state APT dossiers, MITRE ATT&CK tactical matrices, scope target infiltration tables, dark web onion leak monitors, and digital quarantine isolation.
  </div>
  <div class="mission-metrics-row">
    <div class="mission-metric">INTEL ENGINES: <strong>7 PROFILING MODULES</strong></div>
    <div class="mission-metric">THREAT COVERAGE: <strong style="color: #ff0055;">NATION-STATE & SYNDICATES</strong></div>
    <div class="mission-metric">HUD COLORWAY: <strong style="color: #00f0ff;">CRIMSON / CYAN / GOLD</strong></div>
  </div>
</div>

<div class="neon-ribbon neon-ribbon-crimson">
  <span>⚡</span>
  <span><strong>CTI ANALYST DIRECTIVE:</strong> Ground all threat actor profiles in structured Diamond Model metadata, MITRE ATT&CK mappings, and tactical indicators of compromise.</span>
</div>

---

## 🧭 THREAT INTEL QUICK-MATRIX

| Component Name | Visual Style | Primary Use Case | Primary Accent |
| :--- | :--- | :--- | :--- |
| **[[#1. Threat Actor Dossier Card (threat-actor-dossier)|APT Actor Dossier]]** | Biometric style intelligence profile card | Nation-state threat groups, Diamond model, known malware | `#ff0055` Breach Crimson |
| **[[#2. MITRE Attack Surface Matrix (mitre-matrix-grid)|MITRE Surface Matrix]]** | Multi-column ATT&CK tactic grid | Technique coverage, execution risk, detection probability | `#00f5ff` Cyber Cyan |
| **[[#3. Target Infiltration Matrix Table (target-matrix-table)|Target Matrix Table]]** | Glow-bordered scope table | Engagement assets, IP ranges, critical vulnerabilities, footholds | `#00ff66` Matrix Green |
| **[[#4. Dark Web & Underworld Threat Feed (darkweb-feed-card)|Dark Web Feed Card]]** | Tor .onion leak alert monitor | Stolen credentials, forum mentions, database dump alerts | `#b026ff` Stealth Violet |
| **[[#5. Phishing & Social Engineering Funnel (phish-campaign-card)|Phish Campaign Card]]** | 4-stage funnel conversion grid | Phishing tests, email delivery, click rates, MFA bypass | `#ffb800` Breach Amber |
| **[[#6. Digital Biohazard Quarantine Chamber (quarantine-chamber-box)|Quarantine Chamber]]** | Hazard-striped malware isolation cell | High-risk sample containment, sandbox detonation status | `#ff0055` Hazard Crimson |
| **[[#7. Wireless & RF Reconnaissance Widget (wireless-recon-card)|Wireless Recon Card]]** | Signal meter with RSSI level bar | 802.11 WiFi auditing, SDR signal discovery, rogue APs | `#00f5ff` Cyber Cyan |

---

## 🕵️ 1. THREAT ACTOR DOSSIER CARD (`threat-actor-dossier`)

### 🎯 Overview & Use Cases
Creates comprehensive threat group intelligence sheets (e.g. APT28, Lazarus, Volt Typhoon, BlackCat). Tracks country of origin, target sectors, diamond model metadata, and signature toolkits.

### 🔬 Live Visual Render

<div class="threat-actor-dossier">
  <div class="dossier-top">
    <div>
      <span class="dossier-alias">THREAT GROUP: APT-29 // COZY BEAR</span>
      <div style="color: #627d98; font-size: 11px; margin-top: 2px;">ATT&CK ID: G0016 | Affiliation: Russian SVR</div>
    </div>
    <span class="dossier-tag">CRITICAL THREAT // ACTIVE</span>
  </div>
  <div class="dossier-grid">
    <div class="dossier-cell"><span class="d-label">Primary Motivation:</span> Espionage & Intelligence Theft</div>
    <div class="dossier-cell"><span class="d-label">Target Verticals:</span> Government, Defense, Energy, Think Tanks</div>
    <div class="dossier-cell"><span class="d-label">Signature Tools:</span> WellMess, Duke Malware, Cobalt Strike, EnvyScout</div>
    <div class="dossier-cell"><span class="d-label">Initial Vectors:</span> Supply Chain Compromise, Password Spraying, Spearphishing</div>
  </div>
  <div style="font-size: 11px; color: #8faec5; margin-top: 10px; background: rgba(5, 9, 16, 0.6); padding: 8px 12px; border-radius: 4px;">
    Recent Campaign: <strong style="color: #ff0055;">Operation Midnight Blizzard</strong> (Cloud tenant compromise & OAuth application abuse).
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Threat Actor Dossier</summary>

```html
<div class="threat-actor-dossier">
  <div class="dossier-top">
    <div>
      <span class="dossier-alias">THREAT GROUP: [NAME / ALIAS]</span>
      <div style="color: #627d98; font-size: 11px; margin-top: 2px;">ATT&CK ID: [G####] | Origin: [State / Group]</div>
    </div>
    <span class="dossier-tag">SEVERITY // [STATUS]</span>
  </div>
  <div class="dossier-grid">
    <div class="dossier-cell"><span class="d-label">Motivation:</span> [Espionage / Financial]</div>
    <div class="dossier-cell"><span class="d-label">Target Sectors:</span> [Industries]</div>
    <div class="dossier-cell"><span class="d-label">Key Tools:</span> [Tool Names]</div>
    <div class="dossier-cell"><span class="d-label">Attack Vectors:</span> [Techniques]</div>
  </div>
</div>
```
</details>

---

## 🗺️ 2. MITRE ATT&CK SURFACE MATRIX (`mitre-matrix-grid`)

### 🎯 Overview & Use Cases
Organizes tactical offensive techniques across standardized MITRE ATT&CK stages. Highlights tested techniques, detection difficulty, and operational execution status.

### 🔬 Live Visual Render

<div class="mitre-matrix-grid">
  <div class="mitre-column">
    <div class="mitre-col-header">INITIAL ACCESS</div>
    <div class="mitre-item-cell" style="border-left-color: #00ff66;">
      <span class="mitre-tech-id">T1566.001</span>
      <div class="mitre-tech-name">Spearphishing Attachment</div>
    </div>
    <div class="mitre-item-cell" style="border-left-color: #ffb800;">
      <span class="mitre-tech-id">T1190</span>
      <div class="mitre-tech-name">Exploit Public-Facing App</div>
    </div>
  </div>
  <div class="mitre-column">
    <div class="mitre-col-header">EXECUTION</div>
    <div class="mitre-item-cell" style="border-left-color: #ff0055;">
      <span class="mitre-tech-id">T1059.001</span>
      <div class="mitre-tech-name">PowerShell Scripting</div>
    </div>
    <div class="mitre-item-cell" style="border-left-color: #00f0ff;">
      <span class="mitre-tech-id">T1204.002</span>
      <div class="mitre-tech-name">Malicious File Execution</div>
    </div>
  </div>
  <div class="mitre-column">
    <div class="mitre-col-header">PERSISTENCE</div>
    <div class="mitre-item-cell" style="border-left-color: #b026ff;">
      <span class="mitre-tech-id">T1543.003</span>
      <div class="mitre-tech-name">Windows Service Creation</div>
    </div>
    <div class="mitre-item-cell" style="border-left-color: #00ff66;">
      <span class="mitre-tech-id">T1078.004</span>
      <div class="mitre-tech-name">Cloud Service Principal Backdoor</div>
    </div>
  </div>
  <div class="mitre-column">
    <div class="mitre-col-header">DEFENSE EVASION</div>
    <div class="mitre-item-cell" style="border-left-color: #ff0055;">
      <span class="mitre-tech-id">T1562.001</span>
      <div class="mitre-tech-name">Disable Security Tools (AMSI)</div>
    </div>
    <div class="mitre-item-cell" style="border-left-color: #00f0ff;">
      <span class="mitre-tech-id">T1055.012</span>
      <div class="mitre-tech-name">Process Hollowing</div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for MITRE Surface Matrix</summary>

```html
<div class="mitre-matrix-grid">
  <div class="mitre-column">
    <div class="mitre-col-header">[TACTIC NAME]</div>
    <div class="mitre-item-cell" style="border-left-color: #00ff66;">
      <span class="mitre-tech-id">[T####]</span>
      <div class="mitre-tech-name">[Technique Name]</div>
    </div>
  </div>
</div>
```
</details>

---

## 🎯 3. TARGET INFILTRATION MATRIX TABLE (`target-matrix-table`)

### 🎯 Overview & Use Cases
Replaces dull Markdown tables with a glowing, cyber-styled tactical scope ledger. Perfect for tracking engaged hosts, open ports, confirmed vulnerabilities, and compromised access levels.

### 🔬 Live Visual Render

<table class="target-matrix-table">
  <thead>
    <tr>
      <th>TARGET HOST / IP</th>
      <th>OPEN PORTS</th>
      <th>SERVICES / VENDORS</th>
      <th>VULNERABILITY</th>
      <th>STATUS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong style="color: #00f0ff;">10.10.11.204</strong> (dc01.corp.local)</td>
      <td>53, 88, 135, 389, 445</td>
      <td>Active Directory Domain Services</td>
      <td>NoPac / SamAccountName Spoofing</td>
      <td><span style="color: #ff0055; font-weight: bold;">👑 COMPROMISED</span></td>
    </tr>
    <tr>
      <td><strong style="color: #00f0ff;">10.10.11.210</strong> (gitlab.corp.local)</td>
      <td>22, 80, 443</td>
      <td>GitLab Enterprise v13.10.2</td>
      <td>RCE via ExifTool Metadata (CVE-2021-22205)</td>
      <td><span style="color: #00ff66; font-weight: bold;">✓ FOOTHOLD</span></td>
    </tr>
    <tr>
      <td><strong style="color: #00f0ff;">10.10.11.225</strong> (vpn.corp.local)</td>
      <td>443, 1194</td>
      <td>Pulse Secure Connect v9.1</td>
      <td>Arbitrary File Read (CVE-2019-11510)</td>
      <td><span style="color: #ffb800; font-weight: bold;">⚡ EXPLOITING</span></td>
    </tr>
  </tbody>
</table>

<details>
<summary>📋 Click to expand copy-paste code template for Target Matrix Table</summary>

```html
<table class="target-matrix-table">
  <thead>
    <tr>
      <th>TARGET HOST</th>
      <th>PORTS</th>
      <th>SERVICE</th>
      <th>VULNERABILITY</th>
      <th>STATUS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong style="color: #00f0ff;">[IP / HOSTNAME]</strong></td>
      <td>[PORTS]</td>
      <td>[SERVICE]</td>
      <td>[CVE / FLAW]</td>
      <td><span style="color: #00ff66; font-weight: bold;">[STATUS]</span></td>
    </tr>
  </tbody>
</table>
```
</details>

---

## 🧅 4. DARK WEB & THREAT UNDERWORLD FEED (`darkweb-feed-card`)

### 🎯 Overview & Use Cases
Records intelligence gathered from dark web forums, Tor `.onion` leak blogs, Russian cybercrime markets, and Telegram breach channels.

### 🔬 Live Visual Render

<div class="darkweb-feed-card">
  <div style="display: flex; justify-content: space-between; border-bottom: 1px solid rgba(176, 38, 255, 0.3); padding-bottom: 8px; margin-bottom: 12px;">
    <div style="display: align-items: center; gap: 8px;">
      <span class="onion-badge">TOR .ONION LEAK WATCH</span>
      <span style="color: #e0f7f6; font-weight: 700; font-size: 12px;">UNDERWORLD THREAT RECON</span>
    </div>
    <span style="color: #00ff66; font-size: 11px;">RELAY: CONNECTED</span>
  </div>
  <div class="darkweb-item-row">
    <div>
      <span style="color: #ff0055; font-weight: 700;">[BREACH_DROP]</span>
      <span style="color: #e0f7f6; margin-left: 6px;">TargetCorp Employee SSO Credential Dump (2,400 Records)</span>
    </div>
    <span style="color: #8faec5; font-size: 10px;">Market: BreachForums</span>
  </div>
  <div class="darkweb-item-row">
    <div>
      <span style="color: #ffb800; font-weight: 700;">[ACCESS_SALE]</span>
      <span style="color: #e0f7f6; margin-left: 6px;">Fortinet SSL-VPN Enterprise Domain Admin Access ($8,500)</span>
    </div>
    <span style="color: #8faec5; font-size: 10px;">Broker: @ShadowBroker</span>
  </div>
  <div class="darkweb-item-row">
    <div>
      <span style="color: #00f5ff; font-weight: 700;">[EXPLOIT_POC]</span>
      <span style="color: #e0f7f6; margin-left: 6px;">Microsoft Exchange Remote Code Execution Pre-Auth 0-Day</span>
    </div>
    <span style="color: #8faec5; font-size: 10px;">Forum: Exploit.in</span>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Dark Web Feed Card</summary>

```html
<div class="darkweb-feed-card">
  <div style="display: flex; justify-content: space-between; border-bottom: 1px solid rgba(176, 38, 255, 0.3); padding-bottom: 8px; margin-bottom: 12px;">
    <div style="display: flex; align-items: center; gap: 8px;">
      <span class="onion-badge">[FEED BADGE]</span>
      <span style="color: #e0f7f6; font-weight: 700; font-size: 12px;">[TITLE]</span>
    </div>
    <span style="color: #00ff66; font-size: 11px;">[STATUS]</span>
  </div>
  <div class="darkweb-item-row">
    <div>
      <span style="color: #ff0055; font-weight: 700;">[TAG]</span>
      <span style="color: #e0f7f6; margin-left: 6px;">[Threat Detail]</span>
    </div>
    <span style="color: #8faec5; font-size: 10px;">[Source]</span>
  </div>
</div>
```
</details>

---

## 🎣 5. PHISHING & SOCIAL ENGINEERING FUNNEL (`phish-campaign-card`)

### 🎯 Overview & Use Cases
Documents authorized red team phishing engagements, credential harvesting campaigns, device registration lures, and Evilginx2 reverse-proxy MFA bypass statistics.

### 🔬 Live Visual Render

<div class="phish-campaign-card">
  <div class="phish-header">
    <span class="phish-title">🎣 PHISHING CAMPAIGN: OPERATION OKTA_DEVICE_REG</span>
    <span style="color: #00ff66; font-size: 11px; font-weight: 700;">TOOL: EVILGINX2 (MFA BYPASS)</span>
  </div>
  <div class="phish-funnel-grid">
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #00f0ff;">250</div>
      <div class="phish-lbl">EMAILS DELIVERED</div>
    </div>
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #ffb800;">142</div>
      <div class="phish-lbl">LINKS CLICKED (56.8%)</div>
    </div>
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #ff0055;">88</div>
      <div class="phish-lbl">CREDS HARVESTED (35.2%)</div>
    </div>
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #b026ff;">64</div>
      <div class="phish-lbl">SESSION COOKIES (25.6%)</div>
    </div>
  </div>
  <div style="font-size: 11px; color: #8faec5; background: rgba(5, 9, 16, 0.6); padding: 8px 12px; border-radius: 4px;">
    Lure Template: <strong style="color: #fff;">Urgent IT Security Mandate</strong> | Domain: <code style="color: #ffb800;">okta-verify-sso.com</code> | FIDO2 Protection: <strong style="color: #ff0055;">Bypassed via Push Notification Spam</strong>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Phish Campaign Card</summary>

```html
<div class="phish-campaign-card">
  <div class="phish-header">
    <span class="phish-title">🎣 PHISHING CAMPAIGN: [OPERATION_NAME]</span>
    <span style="color: #00ff66; font-size: 11px; font-weight: 700;">TOOL: [Evilginx / GoPhish]</span>
  </div>
  <div class="phish-funnel-grid">
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #00f0ff;">[N]</div>
      <div class="phish-lbl">DELIVERED</div>
    </div>
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #ffb800;">[N]</div>
      <div class="phish-lbl">OPENED / CLICKED</div>
    </div>
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #ff0055;">[N]</div>
      <div class="phish-lbl">CREDS HARVESTED</div>
    </div>
    <div class="phish-metric-box">
      <div class="phish-num" style="color: #b026ff;">[N]</div>
      <div class="phish-lbl">MFA BYPASSED</div>
    </div>
  </div>
</div>
```
</details>

---

## ☣️ 6. DIGITAL BIOHAZARD QUARANTINE CHAMBER (`quarantine-chamber-box`)

### 🎯 Overview & Use Cases
A containment visual for dangerous malware samples, ransomware executables, wiper prototypes, or high-risk reverse-engineering dumps requiring strict digital isolation.

### 🔬 Live Visual Render

<div class="quarantine-chamber-box">
  <div class="quarantine-hazard-strip"></div>
  <div class="quarantine-content">
    <div class="quarantine-header">
      <span class="quarantine-title">☣️ DIGITAL BIOHAZARD CONTAINMENT // LEVEL-4 ISOLATION</span>
      <span class="quarantine-seal">SEAL STATUS: HERMETIC AIR-GAP</span>
    </div>
    <div class="quarantine-spec-grid">
      <div class="q-spec-cell"><span class="q-label">SAMPLE SHA256:</span><span class="q-val" style="color: #ff0055;">e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</span></div>
      <div class="q-spec-cell"><span class="q-label">SAMPLE CLASSIFICATION:</span><span class="q-val" style="color: #ffb800;">Ransomware.Win64.LockBit3.0 (Unpacked)</span></div>
      <div class="q-spec-cell"><span class="q-label">SANDBOX HYPERVISOR:</span><span class="q-val">QEMU/KVM MicroVM (Zero NIC Passthrough)</span></div>
      <div class="q-spec-cell"><span class="q-label">KILL SWITCH PROTOCOL:</span><span class="q-val" style="color: #00ff66;">Hardware RAM Purge on Egress Attempt</span></div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Quarantine Chamber</summary>

```html
<div class="quarantine-chamber-box">
  <div class="quarantine-hazard-strip"></div>
  <div class="quarantine-content">
    <div class="quarantine-header">
      <span class="quarantine-title">☣️ DIGITAL BIOHAZARD CONTAINMENT // [LEVEL]</span>
      <span class="quarantine-seal">SEAL: [STATUS]</span>
    </div>
    <div class="quarantine-spec-grid">
      <div class="q-spec-cell"><span class="q-label">HASH:</span><span class="q-val" style="color: #ff0055;">[SHA256]</span></div>
      <div class="q-spec-cell"><span class="q-label">MALWARE TYPE:</span><span class="q-val">[CLASSIFICATION]</span></div>
      <div class="q-spec-cell"><span class="q-label">ENV:</span><span class="q-val">[HYPERVISOR]</span></div>
    </div>
  </div>
</div>
```
</details>

---

## 📶 7. WIRELESS & RF RECONNAISSANCE WIDGET (`wireless-recon-card`)

### 🎯 Overview & Use Cases
Records 802.11 Wi-Fi networks, software-defined radio (SDR) captures, Bluetooth LE beacon tracking, and rogue access point deployments.

### 🔬 Live Visual Render

<div class="wireless-recon-card">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0, 240, 255, 0.2); padding-bottom: 8px; margin-bottom: 12px;">
    <span style="color: #00f0ff; font-weight: 700; font-size: 12px;">📶 802.11 WIRELESS RECONNAISSANCE // MONITOR MODE</span>
    <span style="color: #00ff66; font-size: 11px;">INTERFACE: wlan0mon</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px;">
    <div>
      <div style="display: flex; justify-content: space-between; font-size: 11px;">
        <span style="color: #fff; font-weight: bold;">Corp-Secure-WPA3</span>
        <span style="color: #00ff66;">-42 dBm (Excellent)</span>
      </div>
      <div class="rssi-meter-bar"><div class="rssi-meter-fill" style="width: 88%;"></div></div>
      <div style="color: #627d98; font-size: 10px; margin-top: 3px;">BSSID: <code>AA:BB:CC:11:22:33</code> | CH: 36 (5 GHz) | Handshake: <strong style="color: #00ff66;">Captured</strong></div>
    </div>
    <div>
      <div style="display: flex; justify-content: space-between; font-size: 11px;">
        <span style="color: #fff; font-weight: bold;">Corp-Guest-Open</span>
        <span style="color: #ffb800;">-68 dBm (Moderate)</span>
      </div>
      <div class="rssi-meter-bar"><div class="rssi-meter-fill" style="width: 52%;"></div></div>
      <div style="color: #627d98; font-size: 10px; margin-top: 3px;">BSSID: <code>AA:BB:CC:11:22:34</code> | CH: 6 (2.4 GHz) | Captive Portal: <strong style="color: #ff0055;">Bypassed</strong></div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Wireless Recon Card</summary>

```html
<div class="wireless-recon-card">
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0, 240, 255, 0.2); padding-bottom: 8px; margin-bottom: 12px;">
    <span style="color: #00f0ff; font-weight: 700; font-size: 12px;">📶 [WIRELESS / RF TITLE]</span>
    <span style="color: #00ff66; font-size: 11px;">[INTERFACE / FREQ]</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px;">
    <div>
      <div style="display: flex; justify-content: space-between; font-size: 11px;">
        <span style="color: #fff; font-weight: bold;">[SSID]</span>
        <span style="color: #00ff66;">[-XX dBm]</span>
      </div>
      <div class="rssi-meter-bar"><div class="rssi-meter-fill" style="width: 80%;"></div></div>
      <div style="color: #627d98; font-size: 10px; margin-top: 3px;">BSSID: <code>[MAC]</code> | CH: [Channel]</div>
    </div>
  </div>
</div>
```
</details>

---

<div style="text-align: center; color: #4d6980; font-family: monospace; font-size: 11px; margin-top: 30px; border-top: 1px solid rgba(255, 255, 255, 0.05); padding-top: 15px;">
  GHOST_NET DESIGN SYSTEM // 04 - THREAT INTELLIGENCE & ADVERSARY DOSSIERS // THE CODEX VAULT
</div>
