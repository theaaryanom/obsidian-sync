---
title: "Web Footprinting & Directory Enumeration"
aliases:
  - "Web Footprinting"
  - "Directory Brute-Forcing"
tags:
  - offensive-security/web
  - reconnaissance/web
  - gobuster/enumeration
date_created: 2026-09-26
last_modified: 2026-09-26
status: evergreen
classification: restricted
summary: "Web technology profiling with WhatWeb, directory brute-forcing with Gobuster, and information disclosure discovery."
---

# 🌐 Web Footprinting & Directory Enumeration

<div class="glass-box topic-offsec">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> WEB ATTACK SURFACE PROFILER
    </span>
    <span class="hud-badge badge-offsec">TARGET: PORT 80 HTTP</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-offsec">
      <div class="hud-label">DETECTED STACK</div>
      <div class="hud-value">APACHE / PHP</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">CMS FRAMEWORK</div>
      <div class="hud-value">NIBBLEBLOG 4.0.3</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">SECURITY TRIPWIRE</div>
      <div class="hud-value"><span class="hud-badge badge-crimson">IP BLACKLIST</span></div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">DISCOVERED CREDS</div>
      <div class="hud-value"><span class="hud-badge badge-neon">ADMIN : NIBBLES</span></div>
    </div>
  </div>
</div>

> [!insight] The Layered Web Reconnaissance Principle
> Web footprinting is about discovering what developers forgot to hide. A single HTML comment, a readable `README` file, or directory listing on a `/content` folder can bypass hours of blind brute-forcing and reveal the exact software version and administrative usernames.

---

## 🗺️ Web Enumeration & Attack Vector Discovery Flow

```mermaid
flowchart TD
    Port80["HTTP Endpoint (Port 80)"] --> WhatWeb["whatweb / cURL Analysis\n(Apache 2.4.18, PHP, jQuery)"]
    WhatWeb --> HTMLComment["HTML Source Inspection\n(Discovered /nibbleblog)"]
    HTMLComment --> GobusterScan["Gobuster Directory Sweep\n(/admin.php, /content, /themes)"]
    GobusterScan --> ReadmeVersion["Version Validation\n(v4.0.3 confirmed via README)"]
    GobusterScan --> ContentListing["Directory Listing on /content\n(users.xml confirms user: admin)"]
    ContentListing --> CredentialClues["Context Clues in config.xml\n(Password: nibbles)"]
    CredentialClues --> NextStage["➡️ Advance to Admin Exploitation\n([[Initial FootHold]])"]

    classDef red fill:#2d0a14,stroke:#ff003c,stroke-width:2px,color:#e0f7ff;
    class Port80,WhatWeb,HTMLComment,GobusterScan,ReadmeVersion,ContentListing,CredentialClues,NextStage red;
```

---

## 🛠️ Tactical Web Profiling Commands

> [!payload] Technology Identification & Directory Fuzzing
> ```bash
> # 1. Fingerprint technologies and server headers
> whatweb 10.129.42.190
> curl -s http://10.129.42.190 | grep -i "<!--"
> 
> # 2. Deep fingerprint on discovered application root
> whatweb http://10.129.42.190/nibbleblog
> 
> # 3. Brute-force directories with Gobuster and SecLists
> gobuster dir -u http://10.129.42.190/nibbleblog/ -w /usr/share/seclists/Discovery/Web-Content/common.txt -o gobuster_nibbles.txt
> 
> # 4. Inspect discovered sensitive XML configs
> curl -s http://10.129.42.190/nibbleblog/content/private/users.xml | xmllint --format -
> ```

> [!indicator] Discovered Artifacts & Endpoints
> * **`/admin.php`:** Administrative portal login interface.
> * **`/README`:** Confirms exact deployment version `Nibbleblog 4.0.3`.
> * **`/content/private/users.xml`:** Discloses active administrative username `admin` and lockout tracking.
> * **`/content/private/config.xml`:** Mentions site title and context keywords leading to valid credentials.

---

## ⚡ Threat Modeling & Evasion Protocols

> [!threat] Vulnerability Vector: Authenticated Arbitrary File Upload
> Nibbleblog version 4.0.3 contains an authenticated file upload flaw via the `My Image` plugin. This flaw allows uploading `.php` scripts disguised as images, which the server stores without extension sanitization in `/content/private/plugins/my_image/image.php`. Exploitation detailed in [[Initial FootHold]].

> [!caution] IP Blacklist Anti-Brute-Force Protection
> Nibbleblog triggers an automated IP blacklist lockout upon receiving successive failed authentication attempts:
> `Nibbleblog security error - Blacklist protection`
> **Operational Rule:** Do not deploy automated brute-forcing tools (e.g. `Hydra`) against this login endpoint. Rely instead on offline OSINT, directory disclosures, and custom wordlists created via `CeWL`.

> [!secret] Offline Password Profiling (CeWL & Context)
> When default credentials fail, harvest site content and metadata to construct targeted candidate lists:
> ```bash
> cewl -d 2 -m 5 -w custom_wordlist.txt http://10.129.42.190/nibbleblog
> ```

---

## 🔗 Neural Links & Context
* **Master Vault Hub:** [[The Codex Neural Hub]]
* **Upstream Network Recon:** [[Enumeration]] | [[Getting Started]]
* **Exploitation Execution:** [[Initial FootHold]]
* **Post-Exploit Shells:** [[Types Of Shells]]
* **Defensive Forensics:** [[Nexus Incident]]


---
## 🔗 Domain Connection
- [[02 - DevSecOps/02 - DevSecOps|02 - DevSecOps]]
