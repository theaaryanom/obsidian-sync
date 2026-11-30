---
title: "Web Application Footprinting & Technology Profiling"
aliases:
  - "Web FootPrinting"
  - "Web Footprinting"
  - "Web Technology Fingerprinting"
  - "Virtual Host & Directory Fuzzing"
tags:
  - offensive-security/web-recon
  - red-team/fuzzing
  - blue-team/waf
  - purple-team/validation
  - mitre/t1595.002
  - mitre/t1592
date_created: 2026-09-27
last_modified: 2026-09-27
status: evergreen
classification: restricted
summary: "Dual-lens web application footprinting guide covering vhost enumeration, directory fuzzing, tech stack profiling, WAF evasion, access log triage, ModSecurity rules, and production Sigma detection rules."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  The Codex / [[01 - Offensive Security/The Codex Neural Hub|01 - Offensive Security]] / <span style="color: #ff0055;">Web FootPrinting</span>
</div>

<div class="mission-header" style="border-top: 3px solid #ff0055;">
  <div class="mission-top-strip">
    <span class="mission-id">[OP_NODE: OFFSEC-0x03 // PHASE: WEB_RECON // T1595.002]</span>
    <span class="mission-clearance">CLEARANCE: RED_TEAM_LEAD // DUAL_LENS</span>
  </div>
  <h1 class="mission-title">WEB APPLICATION <span class="accent-crimson">FOOTPRINTING</span> &amp; <span class="accent-cyan">TECH PROFILING</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    Precision identification of web technology stacks, hidden administrative endpoints, virtual hosts, and API routes. Balances aggressive ffuf/Gobuster fuzzing against ModSecurity WAF rules, access log forensics, and rate-limiting heuristics.
  </div>
  <div class="mission-metrics-row">
    <div class="mission-metric">PRIMARY FUZZER: <strong>FFUF / GOBUSTER / WFUZZ</strong></div>
    <div class="mission-metric">DISCOVERY TARGET: <strong>VHOSTS / APIS / HIDDEN REPOSITORIES</strong></div>
    <div class="mission-metric">WAF MITIGATION: <strong style="color: #00f0ff;">MODSECURITY CRS v4.0</strong></div>
  </div>
</div>

<div class="glass-box topic-offsec" style="margin: 18px 0;">
  <div class="glass-header">
    <span class="glass-title">
      <span class="pulse-dot"></span> WEB SURFACE PROFILER // APPLICATION ENGINE
    </span>
    <span class="hud-badge badge-offsec">STATUS: WEAPONIZED</span>
  </div>
  <div class="hud-grid">
    <div class="hud-card topic-offsec">
      <div class="hud-label">TECH PROFILING</div>
      <div class="hud-value">WHATWEB / WAPPALYZER</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">VHOST DISCOVERY</div>
      <div class="hud-value">HOST HEADER FUZZING</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">EXTENSIONS PROBED</div>
      <div class="hud-value">.PHP, .BAK, .ENV, .GIT</div>
    </div>
    <div class="hud-card topic-offsec">
      <div class="hud-label">DOWNSTREAM STAGE</div>
      <div class="hud-value"><span class="hud-badge badge-neon">[[01 - Offensive Security/Initial FootHold|INITIAL FOOTHOLD]]</span></div>
    </div>
  </div>
</div>

> [!insight] The Web Application Footprinting Axiom
> A modern web server rarely runs in isolation. Underneath port 80/443 lies a complex architecture of reverse proxies, API microservices, staging environments, and legacy administrative dashboards. Web footprinting converts an opaque HTTP port into a documented directory tree and exposed API schema ready for exploitation.

---

## 🗺️ Non-Mermaid Web Footprinting Pipeline

<div class="tactical-pipeline" style="margin: 20px 0;">
  <div class="pipeline-node is-active">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">01</span>
      <span class="hud-badge badge-neon">STACK</span>
    </div>
    <div class="pipeline-node-title">Stack Fingerprinting</div>
    <div class="pipeline-node-desc">Analyze HTTP headers, cookies (PHPSESSID, JSESSIONID), and frontend DOM artifacts.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">02</span>
      <span class="hud-badge badge-cyan">VHOST</span>
    </div>
    <div class="pipeline-node-title">Virtual Host Discovery</div>
    <div class="pipeline-node-desc">Fuzz <code>Host: FUZZ.target.com</code> headers to discover unlinked dev and admin routing.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-danger">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">03</span>
      <span class="hud-badge badge-crimson">FUZZ</span>
    </div>
    <div class="pipeline-node-title">Recursive Directory Fuzz</div>
    <div class="pipeline-node-desc">High-speed dictionary sweeps for config files, backup archives, and upload endpoints.</div>
  </div>
  <div class="pipeline-arrow">➔</div>
  <div class="pipeline-node is-violet">
    <div class="pipeline-step-meta">
      <span class="pipeline-step-num">04</span>
      <span class="hud-badge" style="background: rgba(176,38,255,0.2); border: 1px solid #b026ff; color:#b026ff;">INGRESS</span>
    </div>
    <div class="pipeline-node-title">Foothold Handoff</div>
    <div class="pipeline-node-desc">Target vulnerable endpoints via [[01 - Offensive Security/Initial FootHold|Initial Foothold (File Upload RCE)]].</div>
  </div>
</div>

---

# ⚔️ SECTION 01 // RED TEAM OPERATIONS
*Virtual Host Fuzzing, Recursive Discovery, Tech Stack Auditing &amp; WAF Evasion*

### 1. Technology Profiling & Passive Dissection

Extracting server metadata without triggering aggressive IDS rules:

> [!code-red]
> ```bash
> # 1. Verbose HTTP header inspection via cURL
> curl -I -s -L http://10.129.42.190 | grep -Ei "(server|x-powered-by|set-cookie|via|x-aspnet)"
> 
> # 2. Automated technology fingerprinting with WhatWeb
> whatweb -a 3 http://10.129.42.190 --color=always
> 
> # 3. Extracting CMS identities and vulnerable plugins (WordPress / Joomla / Drupal)
> wpscan --url http://10.129.42.190 --enumerate vp,vt,u --detection-mode passive
> 
> # 4. Inspecting SSL/TLS Subject Alternative Names (SANs) for internal hostnames
> openssl s_client -connect 10.129.42.190:443 2>/dev/null | openssl x509 -noout -text | grep -A 1 "Subject Alternative Name"
> ```

### 2. High-Speed Virtual Host (VHost) Brute-Forcing

Web servers like Nginx and Apache host multiple domains on a single IP address using HTTP `Host` header routing. Unlinked internal subdomains (e.g. `admin.corp.local`, `dev.corp.local`) are discovered by fuzzing:

> [!code-red]
> ```bash
> # VHost Discovery with ffuf (Filtering default page response size)
> # Step A: Determine default baseline size
> curl -s -H "Host: nonexistent-random-subdomain.target.com" http://10.129.42.190 | wc -c
> 
> # Step B: Fuzz Host header and filter out the baseline size (e.g. 1542 bytes)
> ffuf -u http://10.129.42.190 -H "Host: FUZZ.target.com" \
>   -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
>   -fs 1542 -c -v
> 
> # Alternative: Gobuster vhost mode
> gobuster vhost -u http://10.129.42.190 -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt --append-domain
> ```

### 3. Content Discovery & Sensitive Asset Scraping

> [!code-purple]
> ```bash
> # 1. High-throughput directory discovery with specific extension profiling
> ffuf -u http://10.129.42.190/FUZZ \
>   -w /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt \
>   -e .php,.aspx,.html,.bak,.zip,.env,.git \
>   -mc 200,204,301,302,307,401,403 \
>   -t 40 -c
> 
> # 2. Hunting exposed Git version control repositories
> curl -s -o /dev/null -w "%{http_code}\n" http://10.129.42.190/.git/HEAD
> # If HTTP 200 returned, dump repository using git-dumper:
> git-dumper http://10.129.42.190/.git/ ./dumped_repo
> 
> # 3. API endpoint fuzzing (Swagger / OpenAPI / GraphQL)
> ffuf -u http://10.129.42.190/FUZZ \
>   -w /usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt \
>   -mc 200,201,400,401,403
> ```

### 4. WAF Evasion & Header Spoofing Decision Matrix

<div class="decision-matrix" style="margin: 18px 0;">
  <div class="decision-trigger-box">
    <span class="decision-trigger-label">EVASION TRIGGER</span>
    <span class="decision-trigger-text">WAF Rate-Limiting &amp; IP Geofencing Countermeasures</span>
  </div>
  <div class="decision-branches-grid">
    <div class="decision-branch-card branch-opt-a" style="border-left: 3px solid #ff0055;">
      <div class="branch-condition" style="color: #ff0055;">⚡ 403 FORBIDDEN ON INTERNAL PATH</div>
      <div class="branch-action">Reverse Proxy Header Injection</div>
      <div class="branch-subtext">Inject <code>X-Forwarded-For: 127.0.0.1</code> or <code>X-Real-IP: 127.0.0.1</code> to trick origin server into treating request as localhost.</div>
    </div>
    <div class="decision-branch-card branch-opt-b" style="border-left: 3px solid #ffb800;">
      <div class="branch-condition" style="color: #ffb800;">⚡ 429 TOO MANY REQUESTS</div>
      <div class="branch-action">Jittered Throttling &amp; User-Agent Rotation</div>
      <div class="branch-subtext">Configure ffuf with <code>-p 0.2 -rate 10</code> and pass customized <code>User-Agent</code> header mimicking modern mobile browser.</div>
    </div>
    <div class="decision-branch-card branch-opt-c" style="border-left: 3px solid #00f0ff;">
      <div class="branch-condition" style="color: #00f0ff;">⚡ URL PATH NORMALIZATION FLUIDITY</div>
      <div class="branch-action">Path Traversal Bypass (<code>/..;/</code>)</div>
      <div class="branch-subtext">Bypass reverse proxy access controls using Tomcat/Nginx path traversal flaws: <code>/admin/..;/upload.php</code>.</div>
    </div>
  </div>
</div>

---

# 🛡️ SECTION 02 // BLUE & PURPLE TEAM DEFENSE
*Web Server Access Log Triage, ModSecurity WAF CRS Rules &amp; Sigma Detection*

### 1. Dual-Lens Web Reconnaissance Telemetry

<div class="dual-lens-panel" style="margin: 18px 0;">
  <div class="lens-card lens-red">
    <div class="lens-header">
      <span>⚔️ ADVERSARY FUZZING VECTOR</span>
      <span class="hud-badge badge-crimson">MITRE: T1595.002</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>Automated High-Velocity Directory Fuzzing:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #ff0055; background: rgba(255,0,85,0.1); padding: 6px; border-radius: 4px;">
        ffuf -u http://target/FUZZ -w raft.txt -mc 200,301,403
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Generates thousands of HTTP requests per minute probing for sensitive backup files, `.env` configs, and upload scripts.</p>
    </div>
  </div>
  <div class="lens-card lens-blue">
    <div class="lens-header">
      <span>🛡️ DEFENDER DETECTION SIGNATURE</span>
      <span class="hud-badge badge-cyan">NGINX ACCESS LOG / WAF</span>
    </div>
    <div style="font-size: 12px; color: #e0f7ff; line-height: 1.5;">
      <strong>HTTP 404 Anomaly Threshold &amp; ModSecurity:</strong>
      <div style="margin-top: 6px; font-family: monospace; font-size: 11px; color: #00f0ff; background: rgba(0,240,255,0.1); padding: 6px; border-radius: 4px;">
        SecRule RESPONSE_STATUS "@streq 404" "chain,count:50,seconds:10"
      </div>
      <p style="margin-top: 8px; font-size: 11px; color: #8faec5;">Triggers automated rate-limiting IP jail when any client generates more than 50 HTTP 404 responses in 10 seconds.</p>
    </div>
  </div>
</div>

### 2. Web Access Log Forensic Triage Syntax

When investigating suspected fuzzing campaigns across Apache or Nginx access logs:

> [!code-blue]
> ```bash
> # 1. Top 10 requesting IP addresses (Identify high-volume fuzzing origin)
> awk '{print $1}' /var/log/apache2/access.log | sort | uniq -c | sort -nr | head -n 10
> 
> # 2. Filter for 404 / 403 status spikes indicating content enumeration
> awk '($9 ~ /404|403/) {print $1, $7, $9}' /var/log/apache2/access.log | sort | uniq -c | sort -nr | head -n 20
> 
> # 3. Detect known fuzzing User-Agent signatures (Gobuster, ffuf, Nikto, sqlmap)
> grep -Ei "(gobuster|ffuf|nikto|wpscan|dirbuster|sqlmap|python-requests)" /var/log/apache2/access.log | awk '{print $1, $12}' | sort | uniq -c
> 
> # 4. Identify requests seeking sensitive configuration files
> grep -Ei "(\.env|\.git|\.bak|\.zip|config\.php|wp-config\.php)" /var/log/apache2/access.log | awk '{print $1, $7, $9}'
> ```

### 3. ModSecurity Core Rule Set (CRS) Custom Rule

> [!code-blue]
> ```apache
> # ModSecurity Custom Rule: Detect Sensitive Configuration File Probing
> SecRule REQUEST_URI "@rx \.(env|git|bak|sql|config|ini|backup|tar\.gz)$" \
>     "id:1000005,\
>     phase:1,\
>     deny,\
>     status:403,\
>     msg:'GHOST_NET WAF - Probing for Sensitive Backup or Configuration File',\
>     logdata:'Matched URI: %{MATCHED_VAR}',\
>     severity:'CRITICAL',\
>     tag:'attack.reconnaissance'"
> ```

### 4. Production Sigma Rule: Web Application Content Discovery

> [!code-blue]
> ```yaml
> title: High-Rate Web Application Directory Fuzzing
> id: e82149b1-4091-4501-992a-3e1108ab2199
> status: production
> description: Detects anomalous volume of HTTP 404 or 403 responses from a single external client indicating active content enumeration.
> author: GHOST_NET Blue Team Lead
> references:
>   - https://attack.mitre.org/techniques/T1595/002/
> tags:
>   - attack.reconnaissance
>   - attack.t1595.002
> logsource:
>   category: webserver
> detection:
>   selection:
>     http_status:
>       - 404
>       - 403
>   timeframe: 30s
>   condition: selection | count(http_status) by client_ip > 50
> falsepositives:
>   - Web crawlers re-indexing dead links (Googlebot, Bingbot - verify ASN)
> level: medium
> ```

### 5. Purple Team Emulation & Validation Checklist

<div class="evidence-vault" style="margin: 18px 0;">
  <div class="evidence-card">
    <div class="evidence-head">
      <span class="evidence-name">📋 Atomic Red Team // T1595.002 Web Content Fuzzing</span>
      <span class="hud-badge badge-neon">VERIFIED</span>
    </div>
    <div style="font-size: 11px; color: #8faec5; line-height: 1.6; margin-top: 6px;">
      <strong>Execution Vector:</strong> Run <code>ffuf -u http://&lt;TARGET&gt;/FUZZ -w /tmp/wordlist.txt -t 50</code>.<br>
      <strong>SIEM Verification:</strong> Confirm web access log ingestion triggers alert on 50+ 404 errors within 30 seconds.<br>
      <strong>Mitigation Enforcement:</strong> Enable Nginx <code>limit_req_zone $binary_remote_addr zone=one:10m rate=10r/s;</code>.
    </div>
  </div>
</div>

---

## 🔗 Neural Links & Context
* **Master Vault Hub:** [[01 - Offensive Security/The Codex Neural Hub|The Codex Neural Hub]]
* **Upstream Surface Discovery:** [[01 - Offensive Security/Enumeration|Network & Service Enumeration Workflows]]
* **Downstream Weaponization:** [[01 - Offensive Security/Initial FootHold|Initial Foothold & Arbitrary Upload Exploitation]]
* **Interactive Command Execution:** [[01 - Offensive Security/Types Of Shells|Types Of Shells]]
* **Payload Egress:** [[01 - Offensive Security/File Transfer|File Transfer & Payload Staging]]
* **Host Privilege Escalation:** [[01 - Offensive Security/Privilege Escalation|Local Privilege Escalation (Root UID 0)]]
* **Surface Baseline:** [[01 - Offensive Security/Attack Surface Telemetry & Threat Defense Nexus|Attack Surface Telemetry & Threat Defense Nexus]]

---
## 🔗 Domain Connection
- [[01 - Offensive Security/Offensive Security|🥷 01 - Offensive Security]]
