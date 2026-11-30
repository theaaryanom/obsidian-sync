---
title: "Red Team Engagement Operations Board"
aliases:
  - "Kill Chain Board"
  - "Operations Board"
tags:
  - kanban/operations
  - red-team/kill-chain
  - offensive-security/board
color: "#ff0055"
icon: "🎯"
flame: "burning-red-inferno"
kanban-plugin: basic
---

# 🎯 RED TEAM // ACTIVE ENGAGEMENT KILL CHAIN

<!-- MISSION HUD HEADER -->
<div class="mission-header" style="border-top: 3px solid #ff0055; background: linear-gradient(180deg, rgba(255, 0, 85, 0.08) 0%, rgba(7, 11, 18, 0.95) 100%);">
  <div class="mission-top-strip">
    <span class="mission-id" style="color: #ff0055;">[ENGAGEMENT_BOARD // OPERATION_GHOST_NET]</span>
    <span class="mission-clearance" style="color: #00ff66; border-color: rgba(0, 255, 102, 0.4);">CLEARANCE: RED_TEAM_LEAD</span>
  </div>
  <h1 class="mission-title">TACTICAL <span class="accent-crimson" style="color: #ff0055;">KILL CHAIN</span> OPS DECK</h1>
  <div style="color: #8faec5; font-size: 13px;">
    Real-time tactical board tracking adversary progression across enterprise targets from external reconnaissance to enterprise domain compromise.
  </div>
</div>

## 🔍 PHASE 01: RECONNAISSANCE
- [x] External ASN & CIDR Discovery [[01 - Offensive Security/Web FootPrinting|Web FootPrinting]]
- [x] Passive DNS & Subdomain Enumeration [[01 - Offensive Security/Enumeration|Enumeration]]
- [ ] Active Port Scan (Nmap Top 1000)

## ⚡ PHASE 02: INITIAL ACCESS & WEAPONIZATION
- [x] IIS Web Shell Infiltration [[01 - Offensive Security/Initial FootHold|Initial FootHold]]
- [x] Reverse Shell TTY Stabilization [[01 - Offensive Security/Types Of Shells|Types Of Shells]]
- [ ] Phishing LNK Stager Delivery

## 📦 PHASE 03: PAYLOAD STAGING & LOTL
- [x] Base64 Air-Gapped Terminal Stream [[01 - Offensive Security/File Transfer|File Transfer]]
- [x] Impacket SMB2 Port 445 Relay [[01 - Offensive Security/File Transfer|File Transfer]]
- [ ] DNS TXT Tunneling Egress Test

## 🔑 PHASE 04: PRIVILEGE ESCALATION
- [ ] Token Impersonation (`PrintSpoofer.exe`) [[01 - Offensive Security/Privilege Escalation|Privilege Escalation]]
- [ ] Service Binary Hijacking
- [ ] Unquoted Service Path Audit

## 🌐 PHASE 05: LATERAL MOVEMENT & PIVOTING
- [ ] SOCKS5 Proxy via Chisel / Ligolo-ng
- [ ] Internal Subnet Discovery (10.10.20.0/24)
- [ ] WMI / WinRM Lateral Ingress

## 👑 PHASE 06: DOMAIN DOMINANCE & EXFIL
- [ ] Active Directory DCSync Extraction
- [ ] Golden Ticket (KRBTGT) Forgery
- [ ] Objective Data Exfiltration via HTTPS

%% kanban:settings
```
{"kanban-plugin":"basic","lane-width":310}
```
%%
