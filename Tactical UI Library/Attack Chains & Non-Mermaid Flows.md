---
title: "Attack Chains & Non-Mermaid Visual Flows"
aliases:
  - "Attack Chains Studio"
  - "Non-Mermaid Flow Library"
  - "Tactical Attack Graph Studio"
tags:
  - system/design-system
  - ui/attack-chains
  - red-team/visual-flows
  - codex/tactical-library
date_created: 2026-09-26
last_modified: 2026-09-26
status: Operational Design Studio
progress: 100
summary: "Dedicated design studio and visual architecture catalog for non-Mermaid attack flows, Active Directory graphs, cloud escalation paths, and lateral pivots in The Codex."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  [[00 - Tactical UI Component Library|00 - Tactical UI Library]] / <span style="color: #00F5FF;">01 - Attack Chains & Non-Mermaid Flows</span>
</div>

<!-- MISSION HUD HEADER -->
<div class="mission-header">
  <div class="mission-top-strip">
    <span class="mission-id">[TACTICAL_STUDIO // FLOW_ENGINES_v3.8]</span>
    <span class="mission-clearance">CLEARANCE: RED_TEAM_LEAD // UNRESTRICTED</span>
  </div>
  <h1 class="mission-title">ATTACK CHAINS & <span class="accent-cyan">NON-MERMAID</span> <span class="accent-emerald">FLOWS</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    Engineering interactive, cybernetic visual flows without Mermaid dependencies. Built specifically for complex lateral movement, Active Directory privilege escalation graphs, multi-cloud compromise pathways, and branching tactical logic.
  </div>
  <div class="mission-metrics-row">
    <div class="mission-metric">COMPONENTS: <strong>6 FLOW ENGINES</strong></div>
    <div class="mission-metric">MERMAID STATUS: <strong style="color: #ff0055;">PERMANENTLY DEPLOYED ZERO-TOLERANCE</strong></div>
    <div class="mission-metric">ACCENT PROTOCOL: <strong style="color: #00ff66;">EMERALD / CYAN / VIOLET</strong></div>
  </div>
</div>

<div class="neon-ribbon neon-ribbon-emerald">
  <span>⚡</span>
  <span><strong>OPERATOR DIRECTIVE:</strong> Never use Mermaid blocks in any engagement note. Select one of the 6 specialized non-Mermaid visual flow architectures below, duplicate the template, and map your target nodes.</span>
</div>

---

## 🧭 FLOW SELECTION QUICK-MATRIX

| Component Name | Visual Metaphor | Best Used For | Primary Theme Accent |
| :--- | :--- | :--- | :--- |
| **[[#1. BloodHound Active Directory Graph (ad-graph-card)\|AD Attack Graph]]** | Directed graph with nodes & ACL abuse edges | Domain escalation, Kerberoasting, GenericAll, DC takeover | `#b026ff` Stealth Violet |
| **[[#2. Multi-Zone Network Pivot Flow (network-pivot-flow)\|Network Pivot Flow]]** | Multi-tier perimeter-to-airgap zoning | DMZ to Internal LAN to SCADA/Core enclave lateral jumps | `#00f5ff` Cyber Cyan |
| **[[#3. Cloud IAM Privilege Escalation Chain (cloud-iam-chain)\|Cloud IAM Escalation]]** | Step-by-step cloud permission abuse | AWS/Azure/GCP IAM role assumptions, token stealing, metadata abuse | `#ffb800` Breach Amber |
| **[[#4. Tactical Kill Chain Pipeline (tactical-pipeline)\|Tactical Pipeline]]** | Linear 5-stage cyber assault line | Standard kill chain progression, end-to-end operation overview | `#00ff66` Phosphor Emerald |
| **[[#5. Adversary Decision Matrix (decision-matrix)\|Decision Matrix]]** | Branching forks with stealth vs noise | Trade-off analysis, tool selection, evasion vs speed logic | `#ff0055` Breach Crimson |
| **[[#6. Granular Kill Chain Phase Strip (kill-chain-strip)\|Phase Strip]]** | Detailed micro-phase steps | In-depth exploit phase tracking, protocol transitions | `#00e5ff` Neural Cyan |

---

## ⚡ 1. BLOODHOUND ACTIVE DIRECTORY GRAPH (`ad-graph-card`)

### 🎯 Overview & Use Cases
Simulates the visual attack path mapping of BloodHound / SharpHound without canvas or graph engine overhead. Perfect for Active Directory assessments, Kerberos delegation abuse, and Domain Admin path analysis.

### 🔬 Live Visual Render

<div class="ad-graph-card">
  <div class="ad-graph-header">
    <span class="ad-graph-title">🩸 ACTIVE DIRECTORY ATTACK PATH: RECON -> DOMAIN ADMIN</span>
    <span style="color: #b026ff; font-size: 11px; font-weight: 700;">PATH LENGTH: 4 HOPS</span>
  </div>
  <div class="ad-graph-body">
    <div class="ad-node">
      <div class="ad-node-type">COMPROMISED HOST</div>
      <div class="ad-node-name">WKSTN-084$</div>
      <div style="font-size: 10px; color: #8faec5; margin-top: 4px;">User: <span style="color: #00ff66;">j.doe</span></div>
    </div>
    <div class="ad-edge">
      <div class="ad-edge-label">Kerberoastable</div>
      <div class="ad-edge-arrow">───────▶</div>
    </div>
    <div class="ad-node">
      <div class="ad-node-type">SERVICE ACCOUNT</div>
      <div class="ad-node-name">svc_sql_prod</div>
      <div style="font-size: 10px; color: #ffb800; margin-top: 4px;">SPN: MSSQLSvc/db01</div>
    </div>
    <div class="ad-edge">
      <div class="ad-edge-label">GenericAll</div>
      <div class="ad-edge-arrow">───────▶</div>
    </div>
    <div class="ad-node">
      <div class="ad-node-type">TIER-1 GROUP</div>
      <div class="ad-node-name">IT-Operations-L2</div>
      <div style="font-size: 10px; color: #00f0ff; margin-top: 4px;">Members: 14 Accounts</div>
    </div>
    <div class="ad-edge">
      <div class="ad-edge-label">AdminTo (LAPS Weakness)</div>
      <div class="ad-edge-arrow">───────▶</div>
    </div>
    <div class="ad-node ad-node-target">
      <div class="ad-node-type" style="color: #ff0055;">TARGET: DOMAIN CONTROLLER</div>
      <div class="ad-node-name" style="color: #fff;">DC01.CORP.LOCAL</div>
      <div style="font-size: 10px; color: #ff0055; font-weight: bold; margin-top: 4px;">👑 DOMAIN ADMIN COMPROMISED</div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for BloodHound Attack Graph</summary>

```html
<div class="ad-graph-card">
  <div class="ad-graph-header">
    <span class="ad-graph-title">🩸 ACTIVE DIRECTORY ATTACK PATH: [SOURCE] -> [OBJECTIVE]</span>
    <span style="color: #b026ff; font-size: 11px; font-weight: 700;">PATH LENGTH: [N] HOPS</span>
  </div>
  <div class="ad-graph-body">
    <div class="ad-node">
      <div class="ad-node-type">INITIAL FOOTHOLD</div>
      <div class="ad-node-name">[HOSTNAME OR USER]</div>
      <div style="font-size: 10px; color: #8faec5; margin-top: 4px;">Access: <span style="color: #00ff66;">[Privilege]</span></div>
    </div>
    <div class="ad-edge">
      <div class="ad-edge-label">[Abuse Edge / Relationship]</div>
      <div class="ad-edge-arrow">───────▶</div>
    </div>
    <div class="ad-node">
      <div class="ad-node-type">INTERMEDIATE NODE</div>
      <div class="ad-node-name">[Account / Group / Object]</div>
      <div style="font-size: 10px; color: #ffb800; margin-top: 4px;">Vector: [Technique]</div>
    </div>
    <div class="ad-edge">
      <div class="ad-edge-label">[Abuse Edge / Relationship]</div>
      <div class="ad-edge-arrow">───────▶</div>
    </div>
    <div class="ad-node ad-node-target">
      <div class="ad-node-type" style="color: #ff0055;">TARGET OBJECTIVE</div>
      <div class="ad-node-name" style="color: #fff;">[DC01.DOMAIN.LOCAL]</div>
      <div style="font-size: 10px; color: #ff0055; font-weight: bold; margin-top: 4px;">👑 COMPROMISED</div>
    </div>
  </div>
</div>
```
</details>

---

## 🌐 2. MULTI-ZONE NETWORK PIVOT FLOW (`network-pivot-flow`)

### 🎯 Overview & Use Cases
Visualizes lateral jumps across multiple segmented firewalled network zones, bastion jump boxes, proxy chains (Chisel, SOCKS5, SSH tunnels), and dual-homed systems.

### 🔬 Live Visual Render

<div class="network-pivot-flow">
  <div style="display: flex; justify-content: space-between; border-bottom: 1px solid rgba(0, 240, 255, 0.2); padding-bottom: 8px; margin-bottom: 14px;">
    <span style="color: #00f0ff; font-weight: 700; font-size: 12px;">🛰️ MULTI-ZONE LATERAL PIVOT INFRASTRUCTURE</span>
    <span style="color: #ffb800; font-size: 11px;">STATUS: 2 TUNNELS ACTIVE</span>
  </div>
  <div class="network-pivot-step">
    <div class="network-pivot-icon">01</div>
    <div style="flex: 1;">
      <div style="display: flex; justify-content: space-between;">
        <span style="color: #00ff66; font-weight: 700; font-size: 12px;">EXTERNAL ATTACK NODE (KALI LINUX)</span>
        <span style="color: #627d98; font-size: 10px;">ZONE: WAN (198.51.100.24)</span>
      </div>
      <div style="color: #8faec5; font-size: 11px; margin-top: 3px;">Reverse TCP listener established via public IP on Port 8443. Cobalt Strike Team Server active.</div>
    </div>
  </div>
  <div style="text-align: center; color: #00f0ff; font-size: 12px; margin: -6px 0; opacity: 0.7;">│<br>▼ [HTTPS Exploit / C2 Beacon]</div>
  <div class="network-pivot-step">
    <div class="network-pivot-icon">02</div>
    <div style="flex: 1;">
      <div style="display: flex; justify-content: space-between;">
        <span style="color: #00f0ff; font-weight: 700; font-size: 12px;">DMZ WEB SERVER (APACHE VULNERABLE)</span>
        <span style="color: #ffb800; font-size: 10px;">ZONE: DMZ (10.10.10.50 / 172.16.1.50)</span>
      </div>
      <div style="color: #8faec5; font-size: 11px; margin-top: 3px;">Dual-homed machine. Chisel SOCKS5 reverse proxy client deployed. Internal subnet routed via 1080/tcp.</div>
    </div>
  </div>
  <div style="text-align: center; color: #b026ff; font-size: 12px; margin: -6px 0; opacity: 0.7;">│<br>▼ [SOCKS5 Reverse Proxy / SMB Pipe]</div>
  <div class="network-pivot-step">
    <div class="network-pivot-icon" style="background: rgba(176, 38, 255, 0.2); border-color: #b026ff; color: #b026ff;">03</div>
    <div style="flex: 1;">
      <div style="display: flex; justify-content: space-between;">
        <span style="color: #b026ff; font-weight: 700; font-size: 12px;">INTERNAL AIR-GAPPED CORE ENCLAVE</span>
        <span style="color: #ff0055; font-size: 10px;">ZONE: AIR-GAP / VAULT (192.168.100.10)</span>
      </div>
      <div style="color: #8faec5; font-size: 11px; margin-top: 3px;">No outbound internet egress. Reached exclusively via named pipe pivot over SMB port 445.</div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Network Pivot Flow</summary>

```html
<div class="network-pivot-flow">
  <div style="display: flex; justify-content: space-between; border-bottom: 1px solid rgba(0, 240, 255, 0.2); padding-bottom: 8px; margin-bottom: 14px;">
    <span style="color: #00f0ff; font-weight: 700; font-size: 12px;">🛰️ [PIVOT ARCHITECTURE TITLE]</span>
    <span style="color: #ffb800; font-size: 11px;">STATUS: [TUNNEL STATE]</span>
  </div>
  <div class="network-pivot-step">
    <div class="network-pivot-icon">01</div>
    <div style="flex: 1;">
      <div style="display: flex; justify-content: space-between;">
        <span style="color: #00ff66; font-weight: 700; font-size: 12px;">[NODE 1 TITLE]</span>
        <span style="color: #627d98; font-size: 10px;">ZONE: [IP / SUBNET]</span>
      </div>
      <div style="color: #8faec5; font-size: 11px; margin-top: 3px;">[Technical configuration and proxy mechanism]</div>
    </div>
  </div>
  <div style="text-align: center; color: #00f0ff; font-size: 12px; margin: -6px 0; opacity: 0.7;">│<br>▼ [Tunnel Protocol / Port]</div>
  <div class="network-pivot-step">
    <div class="network-pivot-icon">02</div>
    <div style="flex: 1;">
      <div style="display: flex; justify-content: space-between;">
        <span style="color: #00f0ff; font-weight: 700; font-size: 12px;">[NODE 2 TITLE]</span>
        <span style="color: #ffb800; font-size: 10px;">ZONE: [IP / SUBNET]</span>
      </div>
      <div style="color: #8faec5; font-size: 11px; margin-top: 3px;">[Technical configuration and lateral execution]</div>
    </div>
  </div>
</div>
```
</details>

---

## ☁️ 3. CLOUD IAM PRIVILEGE ESCALATION CHAIN (`cloud-iam-chain`)

### 🎯 Overview & Use Cases
Documents AWS, Azure, and GCP IAM privilege escalation vectors (e.g., SSRF to IMDSv2, PassRole abuse, AssumeRole chains, Lambda persistence, and Tenant Root takeover).

### 🔬 Live Visual Render

<div class="cloud-iam-chain">
  <div class="iam-chain-header">
    <span class="iam-chain-title">☁️ AWS PRIVILEGE ESCALATION: SSRF -> IAM ADMINISTRATOR</span>
    <span style="color: #ffb800; font-size: 11px; font-weight: 700;">CLOUD PROVIDER: AWS (us-east-1)</span>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge">STEP 01</div>
    <div class="iam-step-content">
      <div class="iam-step-name">SSRF Vulnerability in Web App</div>
      <div class="iam-step-desc">Exploited unvalidated redirect in PDF generation service to query EC2 Metadata: <code>http://169.254.169.254/latest/meta-data/iam/security-credentials/EC2-Web-Role</code>.</div>
    </div>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge">STEP 02</div>
    <div class="iam-step-content">
      <div class="iam-step-name">Extracted Temporary AWS STS Credentials</div>
      <div class="iam-step-desc">Obtained <code>AccessKeyId</code>, <code>SecretAccessKey</code>, and <code>Token</code> for role <code>EC2-Web-Role</code>. Configured local AWS CLI profile.</div>
    </div>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge">STEP 03</div>
    <div class="iam-step-content">
      <div class="iam-step-name">iam:PassRole & lambda:CreateFunction Abuse</div>
      <div class="iam-step-desc">Role had permission to pass <code>arn:aws:iam::123456789012:role/AdminExecutionRole</code> to a new AWS Lambda function executing an inline reverse shell payload.</div>
    </div>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge" style="background: rgba(255, 0, 85, 0.2); border-color: #ff0055; color: #ff0055;">EXPLOIT</div>
    <div class="iam-step-content">
      <div class="iam-step-name" style="color: #ff0055;">AdministratorAccess Granted</div>
      <div class="iam-step-desc">Invoked Lambda function. Triggered admin session with full unrestricted cloud management rights across all regions.</div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Cloud IAM Escalation</summary>

```html
<div class="cloud-iam-chain">
  <div class="iam-chain-header">
    <span class="iam-chain-title">☁️ [CLOUD PROVIDER] IAM ESCALATION: [INITIAL] -> [FINAL]</span>
    <span style="color: #ffb800; font-size: 11px; font-weight: 700;">ENVIRONMENT: [ACCOUNT / SUBSCRIPTION]</span>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge">STEP 01</div>
    <div class="iam-step-content">
      <div class="iam-step-name">[Initial Flaw / Discovery]</div>
      <div class="iam-step-desc">[Detailed breakdown of credential acquisition or metadata query]</div>
    </div>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge">STEP 02</div>
    <div class="iam-step-content">
      <div class="iam-step-name">[Policy / Permission Abuse]</div>
      <div class="iam-step-desc">[Exploiting excessive privileges such as PassRole, PutRolePolicy, etc.]</div>
    </div>
  </div>
  <div class="iam-step-row">
    <div class="iam-step-badge" style="background: rgba(255, 0, 85, 0.2); border-color: #ff0055; color: #ff0055;">CROWN</div>
    <div class="iam-step-content">
      <div class="iam-step-name" style="color: #ff0055;">[Full Administrative Access]</div>
      <div class="iam-step-desc">[Objective achieved: persistence deployed, data exfiltrated, or keys rotated]</div>
    </div>
  </div>
</div>
```
</details>

---

## ⚡ 4. TACTICAL ATTACK CHAIN PIPELINE (`tactical-pipeline`)

### 🎯 Overview & Use Cases
The gold-standard linear attack pipeline. Replaces Mermaid flowcharts with an interactive, glow-bordered horizontal progression across operational stages.

### 🔬 Live Visual Render

<div class="tactical-pipeline">
  <div class="pipeline-stage">
    <div class="stage-number">01</div>
    <div class="stage-title">RECON</div>
    <div class="stage-desc">Passive OSINT, Shodan querying, DNS subfinder, TLS cert scraping.</div>
    <div class="stage-status status-complete">✓ COMPLETE</div>
  </div>
  <div class="pipeline-stage">
    <div class="stage-number">02</div>
    <div class="stage-title">WEAPONIZE</div>
    <div class="stage-desc">Format string payload generation, polymorphic shellcode encoding.</div>
    <div class="stage-status status-complete">✓ COMPLETE</div>
  </div>
  <div class="pipeline-stage stage-active">
    <div class="stage-number">03</div>
    <div class="stage-title">EXPLOIT</div>
    <div class="stage-desc">ROP chain execution against exposed daemon, bypassing ASLR & DEP.</div>
    <div class="stage-status status-active">⚡ ENGAGED</div>
  </div>
  <div class="pipeline-stage">
    <div class="stage-number">04</div>
    <div class="stage-title">PRIV ESC</div>
    <div class="stage-desc">Kernel ring-0 exploit via vulnerable sign-driver IOCTL abuse.</div>
    <div class="stage-status status-pending">STANDBY</div>
  </div>
  <div class="pipeline-stage">
    <div class="stage-number">05</div>
    <div class="stage-title">EXFIL</div>
    <div class="stage-desc">Encrypted covert DNS tunnel exfiltration to dead-drop resolver.</div>
    <div class="stage-status status-pending">STANDBY</div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Tactical Pipeline</summary>

```html
<div class="tactical-pipeline">
  <div class="pipeline-stage">
    <div class="stage-number">01</div>
    <div class="stage-title">[STAGE 1]</div>
    <div class="stage-desc">[Action summary]</div>
    <div class="stage-status status-complete">✓ COMPLETE</div>
  </div>
  <div class="pipeline-stage stage-active">
    <div class="stage-number">02</div>
    <div class="stage-title">[STAGE 2]</div>
    <div class="stage-desc">[Action summary]</div>
    <div class="stage-status status-active">⚡ ENGAGED</div>
  </div>
  <div class="pipeline-stage">
    <div class="stage-number">03</div>
    <div class="stage-title">[STAGE 3]</div>
    <div class="stage-desc">[Action summary]</div>
    <div class="stage-status status-pending">STANDBY</div>
  </div>
</div>
```
</details>

---

## 🔀 5. ADVERSARY DECISION MATRIX (`decision-matrix`)

### 🎯 Overview & Use Cases
Replaces Mermaid branching decision trees (if/else logic). Displays operational forks, stealth vs detection trade-offs, and tool selection rationales.

### 🔬 Live Visual Render

<div class="decision-matrix">
  <div class="decision-branch">
    <div class="branch-header branch-recommended">
      <span>★ OPTION A: DIRECT SYSCALLS VIA HELL'S GATE</span>
      <span style="font-size: 10px;">STEALTH: MAXIMUM</span>
    </div>
    <div class="branch-body">
      <div style="color: #8faec5; font-size: 11px; margin-bottom: 8px;">
        Executes NTAPI system calls directly in assembly without traversing userland API hooks installed by CrowdStrike Falcon or SentinelOne in <code>ntdll.dll</code>.
      </div>
      <div class="tradeoff-row"><span class="tradeoff-label">OpSec Risk:</span><span class="tradeoff-val" style="color: #00ff66;">Very Low (Bypasses EDR inline hooks)</span></div>
      <div class="tradeoff-row"><span class="tradeoff-label">Complexity:</span><span class="tradeoff-val" style="color: #ffb800;">High (Requires dynamic SSN resolution)</span></div>
      <div class="tradeoff-row"><span class="tradeoff-label">IOC Footprint:</span><span class="tradeoff-val" style="color: #00ff66;">Minimal (Call stack remains clean)</span></div>
    </div>
  </div>
  <div class="decision-branch">
    <div class="branch-header branch-alternative">
      <span>OPTION B: DLL HOLLOWING & MEMORY PATCHING</span>
      <span style="font-size: 10px;">STEALTH: MODERATE</span>
    </div>
    <div class="branch-body">
      <div style="color: #8faec5; font-size: 11px; margin-bottom: 8px;">
        Overwrites text section of a legitimately signed DLL in memory with raw payload shellcode before resuming thread execution.
      </div>
      <div class="tradeoff-row"><span class="tradeoff-label">OpSec Risk:</span><span class="tradeoff-val" style="color: #ff0055;">Moderate (Kernel ETW memory scanners detect page permissions)</span></div>
      <div class="tradeoff-row"><span class="tradeoff-label">Complexity:</span><span class="tradeoff-val" style="color: #00ff66;">Low (Standard Red Team utility)</span></div>
      <div class="tradeoff-row"><span class="tradeoff-label">IOC Footprint:</span><span class="tradeoff-val" style="color: #ffb800;">RX / RWX transition anomaly flagged</span></div>
    </div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Decision Matrix</summary>

```html
<div class="decision-matrix">
  <div class="decision-branch">
    <div class="branch-header branch-recommended">
      <span>★ [PREFERRED PATH / TECHNIQUE]</span>
      <span style="font-size: 10px;">STEALTH: [RATING]</span>
    </div>
    <div class="branch-body">
      <div style="color: #8faec5; font-size: 11px; margin-bottom: 8px;">
        [Tactical rationale and execution mechanics]
      </div>
      <div class="tradeoff-row"><span class="tradeoff-label">Detection Risk:</span><span class="tradeoff-val" style="color: #00ff66;">[Low]</span></div>
      <div class="tradeoff-row"><span class="tradeoff-label">Reliability:</span><span class="tradeoff-val" style="color: #00f0ff;">[High]</span></div>
    </div>
  </div>
  <div class="decision-branch">
    <div class="branch-header branch-alternative">
      <span>[ALTERNATIVE PATH / FALLBACK]</span>
      <span style="font-size: 10px;">STEALTH: [RATING]</span>
    </div>
    <div class="branch-body">
      <div style="color: #8faec5; font-size: 11px; margin-bottom: 8px;">
        [Tactical rationale and execution mechanics]
      </div>
      <div class="tradeoff-row"><span class="tradeoff-label">Detection Risk:</span><span class="tradeoff-val" style="color: #ff0055;">[High]</span></div>
      <div class="tradeoff-row"><span class="tradeoff-label">Reliability:</span><span class="tradeoff-val" style="color: #ffb800;">[Medium]</span></div>
    </div>
  </div>
</div>
```
</details>

---

## 🧭 6. GRANULAR KILL CHAIN PHASE STRIP (`kill-chain-strip`)

### 🎯 Overview & Use Cases
A compact step-by-step progress indicator for notes tracking deep, micro-level execution phases (e.g. Exploit chain steps, staged payload download, memory injection, token impersonation).

### 🔬 Live Visual Render

<div class="kill-chain-strip">
  <div class="strip-step">
    <div class="step-tag">PHASE 1</div>
    <div class="step-name">Port Scan</div>
    <div class="step-status">SYN Stealth</div>
  </div>
  <div class="strip-step">
    <div class="step-tag">PHASE 2</div>
    <div class="step-name">Service Enum</div>
    <div class="step-status">Apache 2.4.49</div>
  </div>
  <div class="strip-step active-step">
    <div class="step-tag">PHASE 3</div>
    <div class="step-name">Path Traversal</div>
    <div class="step-status">CVE-2021-41773</div>
  </div>
  <div class="strip-step">
    <div class="step-tag">PHASE 4</div>
    <div class="step-name">RCE Trigger</div>
    <div class="step-status">/bin/sh Exec</div>
  </div>
  <div class="strip-step">
    <div class="step-tag">PHASE 5</div>
    <div class="step-name">Implant Drop</div>
    <div class="step-status">Sliver C2</div>
  </div>
</div>

<details>
<summary>📋 Click to expand copy-paste code template for Kill Chain Strip</summary>

```html
<div class="kill-chain-strip">
  <div class="strip-step">
    <div class="step-tag">PHASE 1</div>
    <div class="step-name">[Step Title]</div>
    <div class="step-status">[Detail]</div>
  </div>
  <div class="strip-step active-step">
    <div class="step-tag">PHASE 2</div>
    <div class="step-name">[Active Step Title]</div>
    <div class="step-status">[Active Detail]</div>
  </div>
  <div class="strip-step">
    <div class="step-tag">PHASE 3</div>
    <div class="step-name">[Step Title]</div>
    <div class="step-status">[Detail]</div>
  </div>
</div>
```
</details>

---

<div style="text-align: center; color: #4d6980; font-family: monospace; font-size: 11px; margin-top: 30px; border-top: 1px solid rgba(255, 255, 255, 0.05); padding-top: 15px;">
  GHOST_NET DESIGN SYSTEM // 01 - ATTACK CHAINS & NON-MERMAID FLOWS // THE CODEX VAULT
</div>
