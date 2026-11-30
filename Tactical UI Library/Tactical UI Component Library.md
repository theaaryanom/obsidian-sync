---
title: "Tactical UI Component Library & Style Matrix"
aliases:
  - "UI Component Library"
  - "Tactical Styles"
  - "Cyber HUD Design System"
tags:
  - system/design-system
  - ui/components
  - codex/master-registry
date_created: 2026-09-26
last_modified: 2026-09-27
status: Master Registry
progress: 100
summary: "Centralized design system, style matrix, and component repository for all notes in The Codex. Fully replaces Mermaid diagrams with high-impact cyber HUD components."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  [[Cyber Command Deck|The Codex]] / <span style="color: #00F5FF;">Tactical UI Component Library</span>
</div>

<!-- MISSION HUD HEADER (Archetype 2 Demo) -->
<div class="mission-header">
  <div class="mission-top-strip">
    <span class="mission-id">[SYS_DESIGN // MASTER_UI_SPEC_v3.8]</span>
    <span class="mission-clearance">CENTRALIZED REGISTRY // UNRESTRICTED</span>
  </div>
  <h1 class="mission-title">TACTICAL <span class="accent-cyan">UI COMPONENT</span> <span class="accent-violet">LIBRARY</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    The single source of truth for all visual architectures, data telemetry widgets, and layout archetypes in <strong>The Codex</strong>. Every note created must draw from these modular blocks without repeating identical layouts back-to-back.
  </div>
  <div class="mission-metrics-row">
    <div class="mission-metric">REGISTRY NODES: <strong>9 ARCHETYPES</strong></div>
    <div class="mission-metric">MERMAID POLICY: <strong style="color: #ff0055;">STRICTLY PROHIBITED</strong></div>
    <div class="mission-metric">COLOR PALETTE: <strong style="color: #00f0ff;">NEON CYBER HUD</strong></div>
  </div>
</div>

> [!important] CORE DESIGN SYSTEM LAWS
> 1. **ZERO MERMAID TOLERANCE:** Never use ````mermaid` blocks in any note. Replace all flows, attack chains, and decision trees with the native **Tactical Cyber UI Components** demonstrated below.
> 2. **STYLE DIVERSIFICATION DOCTRINE:** Rotate layout archetypes dynamically. A note on *Privilege Escalation* should feel visually distinct from a note on *Initial Foothold* or *Incident Response*.
> 3. **CLICKABLE LINK INTEGRATION:** All component cards and references support standard bidirectional `[[wikilinks]]`.

<div class="neon-ribbon neon-ribbon-cyan" style="margin: 20px 0;">
  <span>🌟</span>
  <span><strong>NEXT-GEN DESIGN SUITE:</strong> Explore the <a class="internal-link" href="Futuristic Design Systems Collection">Futuristic UI Design Systems Collection</a> featuring 6 radical design families: Quantum Cryolattice, Phantom Stealth-Ops, Aether Liquid-Holo, Retro Grid-84, Solaris Orbital, and Bio-Hazard-X.</span>
</div>

<div class="neon-ribbon neon-ribbon-purple" style="margin: 20px 0;">
  <span>⚡</span>
  <span><strong>HOLOGRAPHIC GLASSMORPHISM SUITE:</strong> Explore the new <a class="internal-link" href="Holographic Cyber Operational Systems">Holographic Cyber Operational Systems</a> — frosted glassmorphism, iridescent glowing borders, and pure cybersecurity telemetry (Red, Blue, Purple, Malware, Reverse Eng, DFIR, Threat Hunt, DevSecOps). Zero RF/Physics.</span>
</div>

---

## 🎨 1. HEADER ARCHETYPES (Rotate Across Notes)

### Archetype 1: Terminal Operator Banner (`nexus-header`)
*Best suited for: Initial Access, Enumeration, Hands-on Pentesting, Command Guides.*

<div class="nexus-header">
  <div>
    <div class="nexus-title-group">
      <div class="nexus-terminal-icon">&gt;_</div>
      <h1 class="nexus-title">Initial <span class="highlight">FootHold</span></h1>
    </div>
    <div class="nexus-tag-bar">
      <span class="nexus-tag tag-purple">#offensive-security</span>
      <span class="nexus-tag tag-pink">#pentesting</span>
      <span class="nexus-tag tag-cyan">#enumeration</span>
      <span class="nexus-tag tag-mint">#initial-access</span>
    </div>
  </div>
  <div class="nexus-meta-box">
    <div class="nexus-meta-date">Last updated <span style="color:#e0f7f6;">Sep 27, 2026</span> <span class="nexus-status-pill">Active</span></div>
    <div class="nexus-progress-container">
      <div class="nexus-progress-bar">
        <div class="nexus-progress-fill" style="width: 85%;"></div>
      </div>
      <span class="nexus-progress-text">85%</span>
    </div>
  </div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Archetype 1</strong></summary>

```html
<div class="nexus-header">
  <div>
    <div class="nexus-title-group">
      <div class="nexus-terminal-icon">&gt;_</div>
      <h1 class="nexus-title">Topic <span class="highlight">Accent</span></h1>
    </div>
    <div class="nexus-tag-bar">
      <span class="nexus-tag tag-purple">#tag-one</span>
      <span class="nexus-tag tag-pink">#tag-two</span>
      <span class="nexus-tag tag-cyan">#tag-three</span>
      <span class="nexus-tag tag-mint">#tag-four</span>
    </div>
  </div>
  <div class="nexus-meta-box">
    <div class="nexus-meta-date">Last updated <span style="color:#e0f7f6;">YYYY-MM-DD</span> <span class="nexus-status-pill">Active</span></div>
    <div class="nexus-progress-container">
      <div class="nexus-progress-bar">
        <div class="nexus-progress-fill" style="width: 75%;"></div>
      </div>
      <span class="nexus-progress-text">75%</span>
    </div>
  </div>
</div>
```
</details>

---

### Archetype 2: Mission & Threat HUD Banner (`mission-header`)
*Best suited for: Incident Triage, Threat Actors, Operation Overviews, Active Directory Raids.*

<div class="mission-header">
  <div class="mission-top-strip">
    <span class="mission-id">[OP_ORDER // OPERATION_NIGHTFALL]</span>
    <span class="mission-clearance">SEVERITY 1 // CRITICAL</span>
  </div>
  <h1 class="mission-title">ACTIVE DIRECTORY <span class="accent-crimson">FOREST TAKEOVER</span></h1>
  <div class="mission-metrics-row">
    <div class="mission-metric">TARGET DOMAIN: <strong>CORP.LOCAL</strong></div>
    <div class="mission-metric">COMPROMISE VECTOR: <strong style="color: #ff0055;">ADCS ESC1 ABUSE</strong></div>
    <div class="mission-metric">KERBEROS TGT: <strong style="color: #05ffa1;">ACQUIRED</strong></div>
  </div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Archetype 2</strong></summary>

```html
<div class="mission-header">
  <div class="mission-top-strip">
    <span class="mission-id">[OP_ORDER // CODE_NAME]</span>
    <span class="mission-clearance">SEVERITY // CLASSIFICATION</span>
  </div>
  <h1 class="mission-title">PRIMARY <span class="accent-cyan">KEYWORD</span> <span class="accent-crimson">ACTION</span></h1>
  <div class="mission-metrics-row">
    <div class="mission-metric">METRIC 1: <strong>VALUE</strong></div>
    <div class="mission-metric">METRIC 2: <strong style="color: #00f0ff;">VALUE</strong></div>
    <div class="mission-metric">STATUS: <strong style="color: #05ffa1;">VALUE</strong></div>
  </div>
</div>
```
</details>

---

### Archetype 3: Cyber Bar Banner (`cyber-bar-header`)
*Best suited for: Reference Sheets, Cheatsheets, Quick Syntax Maps, DevSecOps Tooling.*

<div class="cyber-bar-header">
  <div class="cyber-bar-left">
    <div class="cyber-bar-breadcrumb">OFFSEC / SYSTEMS / COMMAND MAP</div>
    <h1 class="cyber-bar-title">Linux Process &amp; System Internals</h1>
  </div>
  <div class="cyber-bar-right">
    <span class="hud-badge badge-cyan">SYSTEM MONITOR</span>
    <span class="hud-badge badge-neon">ONLINE</span>
  </div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Archetype 3</strong></summary>

```html
<div class="cyber-bar-header">
  <div class="cyber-bar-left">
    <div class="cyber-bar-breadcrumb">BREADCRUMB // PATH</div>
    <h1 class="cyber-bar-title">Note Title Goes Here</h1>
  </div>
  <div class="cyber-bar-right">
    <span class="hud-badge badge-cyan">BADGE 1</span>
    <span class="hud-badge badge-neon">BADGE 2</span>
  </div>
</div>
```
</details>

---

## 🚀 2. FLOW & ARCHITECTURE COMPONENTS (Zero Mermaid)

### Component 1: Tactical Pipeline Flow (`tactical-pipeline`)
*Replaces Mermaid flowcharts with high-contrast, interactive step cards and status states.*

<div class="tactical-pipeline">
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">01</span>
      <span class="hud-badge badge-cyan">DONE</span>
    </div>
    <div class="pipeline-node-title">Surface Discovery</div>
    <div class="pipeline-node-desc">Passive DNS recon, Shodan fingerprinting, TLS auditing.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-active">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">02</span>
      <span class="hud-badge badge-neon">ENGAGED</span>
    </div>
    <div class="pipeline-node-title">Initial Foothold</div>
    <div class="pipeline-node-desc">Unrestricted file upload exploitation leading to Web Shell.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-danger">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">03</span>
      <span class="hud-badge badge-crimson">TARGET</span>
    </div>
    <div class="pipeline-node-title">Root Escalation</div>
    <div class="pipeline-node-desc">SUID binary hijack &amp; sudo token manipulation.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-violet">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">04</span>
      <span class="hud-badge" style="background: rgba(176,38,255,0.2); border: 1px solid #b026ff; color:#b026ff;">PERSIST</span>
    </div>
    <div class="pipeline-node-title">Lateral Movement</div>
    <div class="pipeline-node-desc">Pass-the-Hash / WinRM access across internal subnet.</div>
  </div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Tactical Pipeline</strong></summary>

```html
<div class="tactical-pipeline">
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">01</span>
      <span class="hud-badge badge-cyan">COMPLETE</span>
    </div>
    <div class="pipeline-node-title">Phase One Title</div>
    <div class="pipeline-node-desc">Description of actions and mechanics.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-active">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">02</span>
      <span class="hud-badge badge-neon">ACTIVE</span>
    </div>
    <div class="pipeline-node-title">Phase Two Title</div>
    <div class="pipeline-node-desc">Description of active exploitation step.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-danger">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">03</span>
      <span class="hud-badge badge-crimson">TARGET</span>
    </div>
    <div class="pipeline-node-title">Phase Three Title</div>
    <div class="pipeline-node-desc">Description of final objective.</div>
  </div>
</div>
```
</details>

---

### Component 2: Multi-Branch Decision & Evasion Matrix (`decision-matrix`)
*Replaces Mermaid decision diamonds (`A -->|if true| B`) with conditional cyber evaluation cards.*

<div class="decision-matrix">
  <div class="decision-trigger-box">
    <span class="decision-trigger-label">EVALUATION</span>
    <span class="decision-trigger-text">Endpoint Defense Assessment: EDR / AMSI / AppLocker Hooking</span>
  </div>
  <div class="decision-branches-grid">
    <div class="decision-branch-card branch-opt-a">
      <div class="branch-condition" style="color: #00f0ff;">⚡ IF AMSI DETECTED</div>
      <div class="branch-action">In-Memory AmsiScanBuffer Patch</div>
      <div class="branch-subtext">Overwrites <code>amsi.dll</code> instructions in local memory space without touching disk.</div>
    </div>
    <div class="decision-branch-card branch-opt-b">
      <div class="branch-condition" style="color: #b026ff;">⚡ IF USERLAND HOOKS DETECTED</div>
      <div class="branch-action">Direct System Calls (TartarusGate)</div>
      <div class="branch-subtext">Executes raw assembly syscall stubs to bypass AV/EDR hooks placed in <code>ntdll.dll</code>.</div>
    </div>
    <div class="decision-branch-card branch-opt-c">
      <div class="branch-condition" style="color: #ff0055;">⚡ IF APPLOCKER ENFORCED</div>
      <div class="branch-action">InstallUtil / MSBuild Execution</div>
      <div class="branch-subtext">Executes malicious payload inside Microsoft-signed trusted system binaries.</div>
    </div>
  </div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Decision Matrix</strong></summary>

```html
<div class="decision-matrix">
  <div class="decision-trigger-box">
    <span class="decision-trigger-label">TRIGGER</span>
    <span class="decision-trigger-text">Evaluation Condition / Inspection Check</span>
  </div>
  <div class="decision-branches-grid">
    <div class="decision-branch-card branch-opt-a">
      <div class="branch-condition" style="color: #00f0ff;">⚡ CONDITION 1</div>
      <div class="branch-action">Action / Technique 1</div>
      <div class="branch-subtext">Technical rationale and implementation detail.</div>
    </div>
    <div class="decision-branch-card branch-opt-b">
      <div class="branch-condition" style="color: #b026ff;">⚡ CONDITION 2</div>
      <div class="branch-action">Action / Technique 2</div>
      <div class="branch-subtext">Technical rationale and implementation detail.</div>
    </div>
  </div>
</div>
```
</details>

---

### Component 3: Cyber Kill Chain Track (`kill-chain-strip`)
*Compact 7-phase progress tracker for campaign stages.*

<div class="kill-chain-strip">
  <div class="kc-phase is-done">Recon</div>
  <div class="kc-phase is-done">Weaponize</div>
  <div class="kc-phase is-done">Deliver</div>
  <div class="kc-phase is-active">Exploit</div>
  <div class="kc-phase is-locked">Install</div>
  <div class="kc-phase is-locked">C2</div>
  <div class="kc-phase is-locked">Actions</div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Kill Chain Strip</strong></summary>

```html
<div class="kill-chain-strip">
  <div class="kc-phase is-done">Recon</div>
  <div class="kc-phase is-done">Weaponize</div>
  <div class="kc-phase is-active">Deliver</div>
  <div class="kc-phase is-locked">Exploit</div>
  <div class="kc-phase is-locked">Install</div>
  <div class="kc-phase is-locked">C2</div>
  <div class="kc-phase is-locked">Actions</div>
</div>
```
</details>

---

## 📊 3. DATA & TELEMETRY PANELS

### Panel 1: Glassmorphism Incident/Target HUD (`glass-box` + `hud-grid`)
*High-impact telemetry dashboard with cyber corner ticks.*

<div class="glass-box topic-ir">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> BLUE TEAM INCIDENT ROOM // TRIAGE ACTIVE
    </span>
    <span class="hud-badge badge-ir">SEVERITY 1 // HOST ISOLATED</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-ir">
      <div class="hud-label">INCIDENT STATUS</div>
      <div class="hud-value">CONTAINED</div>
    </div>
    <div class="hud-card topic-ir">
      <div class="hud-label">PRIMARY ARTIFACT</div>
      <div class="hud-value">JAVA-UPDATE.MSI</div>
    </div>
    <div class="hud-card topic-ir">
      <div class="hud-label">MEMORY DUMP</div>
      <div class="hud-value">ACQUIRED</div>
    </div>
    <div class="hud-card topic-ir">
      <div class="hud-label">EXFIL PACKAGE</div>
      <div class="hud-value"><span class="hud-badge badge-crimson">DIAGNOSTICS.ZIP</span></div>
    </div>
  </div>
</div>

<details>
<summary><strong style="color: #00f0ff; cursor: pointer;">📋 Copy HTML Template: Glassmorphism HUD</strong></summary>

```html
<div class="glass-box topic-ir">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> TELEMETRY HEADER TITLE
    </span>
    <span class="hud-badge badge-cyan">STATUS BADGE</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-ir">
      <div class="hud-label">FIELD 1</div>
      <div class="hud-value">VALUE 1</div>
    </div>
    <div class="hud-card topic-ir">
      <div class="hud-label">FIELD 2</div>
      <div class="hud-value">VALUE 2</div>
    </div>
  </div>
</div>
```
</details>

---

### Panel 2: Vulnerability CVSS & Exploit Gauge (`cvss-panel`)
*Instant CVSS score circle, vector code breakdown, and mitigation priority.*

<div class="cvss-panel">
  <div class="cvss-score-circle">
    <span class="cvss-val">9.8</span>
    <span class="cvss-sub">CRITICAL</span>
  </div>
  <div class="cvss-details">
    <div style="font-family: monospace; font-size: 13px; font-weight: 800; color: #ffffff;">
      CVE-2024-3400 // PAN-OS GlobalProtect Command Injection
    </div>
    <div class="cvss-vector-str">
      VECTOR: <code>CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H</code>
    </div>
    <div style="font-size: 11px; color: #8faec5;">
      EPSS Score: <strong style="color: #ff0055;">92.4%</strong> | Exploit In Wild: <strong style="color: #05ffa1;">CONFIRMED</strong> | CWE-77
    </div>
  </div>
  <div>
    <span class="hud-badge badge-crimson">PATCH IMMEDIATELY</span>
  </div>
</div>

---

### Panel 3: Forensic Evidence Locker (`evidence-vault` + `evidence-card`)
*Cryptographic SHA-256 integrity cards for malware artifacts, logs, and memory captures.*

<div class="evidence-vault">
  <div class="evidence-card">
    <div class="evidence-head">
      <span class="evidence-name">📄 mimikatz.exe (x64)</span>
      <span class="hud-badge badge-crimson">MALICIOUS</span>
    </div>
    <div class="evidence-hash">e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</div>
    <div style="font-size: 11px; color: #8faec5;">
      Acquired: <code>C:\Windows\Temp\</code> | Size: <code>1.24 MB</code> | Integrity: <strong>VERIFIED</strong>
    </div>
  </div>
  <div class="evidence-card">
    <div class="evidence-head">
      <span class="evidence-name">📦 triage_mem_dump.raw</span>
      <span class="hud-badge badge-cyan">FORENSIC RAM</span>
    </div>
    <div class="evidence-hash">8f4e2b10a9c84e12bb45f9104de36814238e814a09c488319f6a495123490abc</div>
    <div style="font-size: 11px; color: #8faec5;">
      Acquired: WinPmem Raw Dump | Size: <code>16.0 GB</code> | Volatility: <strong>READY</strong>
    </div>
  </div>
</div>

---

### Panel 4: Red-to-Blue Dual-Lens Split (`dual-lens-panel`)
*Direct side-by-side offensive attack technique vs. defensive detection signature.*

<div class="dual-lens-panel">
  <div class="lens-card lens-red">
    <div class="lens-header">
      <span>⚔️ RED TEAM // OFFENSIVE VECTOR</span>
      <span class="hud-badge badge-crimson">T1003.001</span>
    </div>
    <div style="font-size: 12px; color: #e0f7f6; line-height: 1.5;">
      <strong>LSASS Memory Dumping via Procdump:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #ff0055; background: rgba(255,0,85,0.1); padding: 6px; border-radius: 4px;">
        procdump.exe -ma lsass.exe lsass.dmp
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Extracts encrypted credentials, Kerberos tickets, and NT hashes from process memory.</p>
    </div>
  </div>
  <div class="lens-card lens-blue">
    <div class="lens-header">
      <span>🛡️ BLUE TEAM // DETECTION &amp; SIGMA</span>
      <span class="hud-badge badge-cyan">EVENT ID 10 / 4656</span>
    </div>
    <div style="font-size: 12px; color: #e0f7f6; line-height: 1.5;">
      <strong>Sysmon Event ID 10 (ProcessAccess):</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #00f0ff; background: rgba(0,240,255,0.1); padding: 6px; border-radius: 4px;">
        TargetImage: *lsass.exe &amp;&amp; GrantedAccess: 0x1FFFFF
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Alerts immediately when any non-SYSTEM binary requests full access rights to LSASS.</p>
    </div>
  </div>
</div>

---

### Panel 5: Tactical Terminal Execution Card (`term-card`)
*Realistic macOS/Linux styled console with execution telemetry and OpSec metrics.*

<div class="term-card">
  <div class="term-topbar">
    <div class="term-dots">
      <span class="term-dot dot-red"></span>
      <span class="term-dot dot-yellow"></span>
      <span class="term-dot dot-green"></span>
    </div>
    <span class="term-title">kali@nexus-ops:~# nmap -p- --min-rate 2000 10.10.11.42</span>
    <span class="hud-badge badge-neon">OPSEC: MEDIUM</span>
  </div>
  <div class="term-body">
    <span class="term-prompt">operator@ghostnet:~$</span> <span class="term-cmd">nmap -sV -sC -p 22,80,445,8080 10.10.11.42</span><br>
    <span style="color: #627d98;">PORT     STATE SERVICE     VERSION</span><br>
    <span style="color: #05ffa1;">22/tcp   open  ssh         OpenSSH 8.9p1 Ubuntu</span><br>
    <span style="color: #05ffa1;">80/tcp   open  http        Apache httpd 2.4.52</span><br>
    <span style="color: #05ffa1;">445/tcp  open  microsoft-ds Windows Server 2022</span><br>
    <span style="color: #ff0055;">8080/tcp open  http-proxy  Apache Tomcat/9.0.43 (VULNERABLE)</span>
  </div>
</div>

---

### Panel 6: C2 Implant Beacon & Agent Telemetry Matrix (`c2-beacon-card`)
*Real-time Command & Control agent status, process injection context, and interactive operational controls.*

<div class="c2-beacon-card">
  <div class="c2-beacon-top">
    <div class="c2-beacon-listener">
      <span class="c2-radar-dot"></span> LISTENER // REVERSE_HTTPS [PORT 443] // BEACON ID: 0x7F2A
    </div>
    <span class="hud-badge badge-neon">CHECK-IN: 3s AGO</span>
  </div>
  <div class="c2-beacon-grid">
    <div class="c2-beacon-item">
      <div class="c2-beacon-label">TARGET AGENT</div>
      <div class="c2-beacon-val">CORP-WKS-09 // SYSTEM*</div>
    </div>
    <div class="c2-beacon-item">
      <div class="c2-beacon-label">EGRESS / INTERNAL IP</div>
      <div class="c2-beacon-val">198.51.100.44 ➔ 10.10.14.88</div>
    </div>
    <div class="c2-beacon-item">
      <div class="c2-beacon-label">INJECTED PROCESS</div>
      <div class="c2-beacon-val">svchost.exe [PID: 4128]</div>
    </div>
    <div class="c2-beacon-item">
      <div class="c2-beacon-label">SLEEP &amp; JITTER</div>
      <div class="c2-beacon-val">30s (15% Jitter)</div>
    </div>
  </div>
  <div class="c2-actions-bar">
    <span class="c2-action-btn">⚡ INTERACTIVE SHELL</span>
    <span class="c2-action-btn">🔄 PROCESS MIGRATE</span>
    <span class="c2-action-btn">🌐 SOCKS5 PROXY (:1080)</span>
    <span class="c2-action-btn">🗝️ MIMIKATZ IN-MEMORY</span>
    <span class="c2-action-btn btn-danger">❌ KILL BEACON</span>
  </div>
</div>

---

### Panel 7: MITRE ATT&CK Tactical Heatmap Grid (`mitre-matrix-grid`)
*Embedded threat intelligence grid mapping active techniques, severity heat levels, and TTP coverage.*

<div class="mitre-matrix-grid">
  <div class="mitre-tactic-col">
    <div class="mitre-tactic-head">RECON</div>
    <div class="mitre-card heat-monitored">
      <span class="mitre-id">T1595</span>
      <span class="mitre-technique">Active Scanning</span>
    </div>
    <div class="mitre-card heat-monitored">
      <span class="mitre-id">T1592</span>
      <span class="mitre-technique">Host Gather</span>
    </div>
  </div>

  <div class="mitre-tactic-col">
    <div class="mitre-tactic-head">INITIAL ACCESS</div>
    <div class="mitre-card heat-critical">
      <span class="mitre-id">T1190</span>
      <span class="mitre-technique">Public Exploit</span>
    </div>
    <div class="mitre-card heat-active">
      <span class="mitre-id">T1566</span>
      <span class="mitre-technique">Phishing Spear</span>
    </div>
  </div>

  <div class="mitre-tactic-col">
    <div class="mitre-tactic-head">EXECUTION</div>
    <div class="mitre-card heat-critical">
      <span class="mitre-id">T1059.001</span>
      <span class="mitre-technique">PowerShell</span>
    </div>
    <div class="mitre-card heat-active">
      <span class="mitre-id">T1059.004</span>
      <span class="mitre-technique">Unix Shell</span>
    </div>
  </div>

  <div class="mitre-tactic-col">
    <div class="mitre-tactic-head">PRIVESC</div>
    <div class="mitre-card heat-critical">
      <span class="mitre-id">T1548.003</span>
      <span class="mitre-technique">Sudo Caching</span>
    </div>
    <div class="mitre-card heat-critical">
      <span class="mitre-id">T1068</span>
      <span class="mitre-technique">Kernel Exploit</span>
    </div>
  </div>

  <div class="mitre-tactic-col">
    <div class="mitre-tactic-head">DEF EVASION</div>
    <div class="mitre-card heat-active">
      <span class="mitre-id">T1562.001</span>
      <span class="mitre-technique">Disable AMSI</span>
    </div>
    <div class="mitre-card heat-active">
      <span class="mitre-id">T1055</span>
      <span class="mitre-technique">Process Inject</span>
    </div>
  </div>

  <div class="mitre-tactic-col">
    <div class="mitre-tactic-head">CREDENTIALS</div>
    <div class="mitre-card heat-critical">
      <span class="mitre-id">T1003.001</span>
      <span class="mitre-technique">LSASS Dump</span>
    </div>
    <div class="mitre-card heat-active">
      <span class="mitre-id">T1558.003</span>
      <span class="mitre-technique">Kerberoasting</span>
    </div>
  </div>
</div>

---

### Flow 4: Network Pivot Enclave & Lateral Movement Map (`network-pivot-flow`)
*Replaces Mermaid network diagrams with multi-enclave security zones, pivot tunnels, and compromise levels.*

<div class="network-pivot-flow">
  <div class="pivot-zone-card zone-dmz">
    <div class="pivot-zone-info">
      <span class="pivot-zone-name" style="color: #ffb800;">ZONE 1: PERIMETER DMZ // 192.168.1.0/24</span>
      <div style="font-size: 11px; color: #8faec5;">Attacker Entry Point &rarr; Web Application Server (Ubuntu 22.04 LTS)</div>
      <div style="font-family: monospace; font-size: 11px; color: #ffffff; margin-top: 4px;">Host: <code>192.168.1.10:80,443 (RCE Achieved)</code></div>
    </div>
    <span class="hud-badge badge-amber">FOOTHOLD // COMPROMISED</span>
  </div>

  <div class="pivot-connector">
    <span>⚡ CHISEL REVERSE SOCKS5 TUNNEL (10.10.14.88:8001 &rarr; 1080) ⚡</span>
  </div>

  <div class="pivot-zone-card zone-internal">
    <div class="pivot-zone-info">
      <span class="pivot-zone-name" style="color: #00f0ff;">ZONE 2: INTERNAL CORP SUBNET // 10.10.20.0/24</span>
      <div style="font-size: 11px; color: #8faec5;">Lateral Recon &rarr; Pivoting through SOCKS proxy via proxychains</div>
      <div style="font-family: monospace; font-size: 11px; color: #ffffff; margin-top: 4px;">Targets: <code>10.10.20.15:1433 (MSSQL)</code> | <code>10.10.20.25:445 (SMB)</code></div>
    </div>
    <span class="hud-badge badge-cyan">PIVOT ACTIVE</span>
  </div>

  <div class="pivot-connector">
    <span>⚡ PASS-THE-HASH / WMI REMOTE EXECUTION (ADMIN HASH) ⚡</span>
  </div>

  <div class="pivot-zone-card zone-core">
    <div class="pivot-zone-info">
      <span class="pivot-zone-name" style="color: #ff0055;">ZONE 3: DOMAIN CONTROLLER CORE // 10.10.30.0/24</span>
      <div style="font-size: 11px; color: #8faec5;">Domain Controller &rarr; Active Directory Kerberos Key Distribution Center</div>
      <div style="font-family: monospace; font-size: 11px; color: #ffffff; margin-top: 4px;">Host: <code>DC01.CORP.LOCAL (10.10.30.2:88,389,445)</code></div>
    </div>
    <span class="hud-badge badge-crimson">DOMAIN ADMIN // FULL TAKEOVER</span>
  </div>
</div>

---

## 💎 4. GHOST_NET MULTI-COLOR NEON GLASSMORPHISM CODEBLOCK ENGINE

All codeblocks inserted across **The Codex** are permanently upgraded with hardware-accelerated frosted glassmorphism (`backdrop-filter: blur(16px)`), a sleek neon left accent border, high-contrast monospace typography, and a **dynamic glowing corner language badge** (e.g. `YAML`, `POWERSHELL`, `CMD`, `BASH`, `PYTHON`, `JSON`, `C++`, etc.).

### 🌈 6-Color Selection Matrix

Select the color of any codeblock using callouts (`> [!code-<color>]`) or HTML containers (`<div class="glass-code-<color>">`):

| Color Theme | Hex Token | Callout Syntax | Operational Context |
| :--- | :--- | :--- | :--- |
| **Default Cyan** | `#00F0FF` | *(Standard raw codeblock)* | General scripts, automation, vault-wide default |
| **Breach Red** | `#FF0055` | `> [!code-red]` or `> [!red-team]` | Weaponization, exploits, offensive cradles |
| **Defense Blue** | `#00F0FF` | `> [!code-blue]` or `> [!blue-team]`| Detections, Sigma rules, forensics, Sysmon |
| **Matrix Green** | `#00FF66` | `> [!code-green]` or `> [!code-matrix]` | Reverse shells, successful execution, Linux TTY |
| **Stealth Purple** | `#B026FF` | `> [!code-purple]` or `> [!purple-team]` | Privilege escalation, token theft, validation |
| **Warning Amber** | `#FFB800` | `> [!code-amber]` or `> [!code-gold]` | Reconnaissance, network telemetry, alerts |
| **Hazard Orange** | `#FF5500` | `> [!code-orange]` | Lateral pivots, credential dumps, exfiltration |

---

## 🧭 5. NOTE STYLE ROTATION & SELECTION MATRIX

When crafting or upgrading notes in **The Codex**, consult this matrix to ensure no two adjacent notes share the same layout pattern:

| Note Domain | Recommended Header | Recommended Flow (No Mermaid) | Primary Data Panels | Accent Palette |
| :--- | :--- | :--- | :--- | :--- |
| **Incident Response** | `mission-header` | `tactical-pipeline` | `glass-box topic-ir`, `evidence-vault` | Cyan (`#00F5FF`) & Mint (`#00FF9D`) |
| **Exploits & Foothold** | `nexus-header` | `kill-chain-strip` | `term-card`, `c2-beacon-card` | Violet (`#8B5CF6`) & Pink (`#FF3864`) |
| **Privilege Escalation** | `mission-header` | `decision-matrix` | `cvss-panel`, `dual-lens-panel` | Breach Crimson (`#FF0055`) |
| **DevSecOps & Cloud** | `cyber-bar-header` | `tactical-pipeline` | `glass-box`, `dual-lens-panel` | Neon Mint (`#05FFA1`) |

---

## 🔗 NEURAL CROSS-REFERENCES
* [[Holographic Cyber Operational Systems|⚡ Holographic Cyber Operational Systems (Glassmorphism & Pure Cyber)]]
* [[Cybersecurity Operational UI Designs|🛡️ Cybersecurity Operational UI Designs (Red / Blue / Purple Team)]]
* [[Advanced Cyber Weaponry & Defense UI Suite|🛰️ Advanced Cyber Weaponry & Defense UI Suite (Specialized Cyber Designs)]]
* [[Futuristic Design Systems Collection|🌟 Futuristic UI Design Systems Collection (6 Flagships)]]
* [[Nexus Incident|Nexus Incident Triage & Memory Dump]]
* [[Initial FootHold|Initial Foothold & Web Shell Exploitation]]
* [[Privilege Escalation|Privilege Escalation Engine]]
* [[Cyber Command Deck|Cyber Command Deck (Mission Control)]]
* [[Tactical Cyber Radar & Electronic Warfare Console|Radar Console]]
