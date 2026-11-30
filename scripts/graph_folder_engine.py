#!/usr/bin/env python3
"""
⚡ GHOST_NET // GRAPH FOLDER ENGINE v2.0
OPERATOR: Lucifer | SYSTEM: Dynamic Folder-to-Graph Node & Flame Synthesizer
==============================================================================
Autonomous engine for Obsidian's native Graph View:
- Scans all vault folders dynamically
- Automatically creates & updates Hub nodes with domain icons
- Binds all sub-notes to their folder hub node
- Connects all folder hubs to the Core Brain (Attack Surface Telemetry Nexus)
- Dynamically configures .obsidian/graph.json with domain flame colorGroups
- Zero extraneous files (no .canvas or extraneous dashboard files)
- Supports one-shot sync and continuous --watch daemon mode
"""

import os
import sys
import json
import time
import re
import argparse

# ------------------------------------------------------------------------------
# PATH DETECTION & RESOLUTION
# ------------------------------------------------------------------------------
def get_vault_dir():
    # If script is located in <VAULT>/scripts/
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent = os.path.dirname(script_dir)
    if os.path.exists(os.path.join(parent, ".obsidian")):
        return parent
    
    # Common fallback locations
    candidates = [
        "/mnt/c/Users/MSI/Documents/Obsidian/The Codex",
        r"C:\Users\MSI\Documents\Obsidian\The Codex",
        os.getcwd()
    ]
    for c in candidates:
        if os.path.exists(os.path.join(c, ".obsidian")):
            return c
    return parent

VAULT_DIR = get_vault_dir()

# ------------------------------------------------------------------------------
# DOMAIN PROFILE DEFINITIONS & FLAME COLOR REGISTRY
# ------------------------------------------------------------------------------
DOMAIN_RULES = [
    {
        "keywords": ["offensive", "exploit", "red", "pentest", "attack", "payload", "shell"],
        "icon": "🥷",
        "color": "#ff0055",
        "rgb": 16711765, # Red / Breach Crimson
        "flame": "burning-red-inferno",
        "tag": "offensive-security"
    },
    {
        "keywords": ["incident", "blue", "forensic", "triage", "ir", "defense", "detection", "soc"],
        "icon": "🛡️",
        "color": "#00f0ff",
        "rgb": 61695, # Cyan Shield
        "flame": "burning-cyan-shield",
        "tag": "incident-response"
    },
    {
        "keywords": ["devsecops", "cloud", "docker", "pipeline", "infra", "k8s", "kubernetes", "ci-cd"],
        "icon": "♾️",
        "color": "#00ff66",
        "rgb": 65382, # Matrix Emerald Green
        "flame": "burning-emerald-matrix",
        "tag": "devsecops"
    },
    {
        "keywords": ["tactical", "ui", "component", "library", "c2", "telemetry", "studio"],
        "icon": "📡",
        "color": "#b026ff",
        "rgb": 11544319, # Stealth Violet
        "flame": "burning-stealth-violet",
        "tag": "tactical-ui"
    },
    {
        "keywords": ["quantum", "physics", "qubit", "entanglement", "bloch", "qkd"],
        "icon": "⚛️",
        "color": "#9d4edd",
        "rgb": 10309341, # Plasma Purple / Violet
        "flame": "burning-quantum-plasma",
        "tag": "quantum-physics"
    },
    {
        "keywords": ["crypto", "cryptography", "cipher", "rsa", "ecc", "hash", "key"],
        "icon": "🔐",
        "color": "#ffd166",
        "rgb": 16765286, # Amber Gold
        "flame": "burning-solar-gold",
        "tag": "cryptography"
    },
    {
        "keywords": ["ai", "machine learning", "neural", "agent", "llm", "deep learning"],
        "icon": "🤖",
        "color": "#ff2a85",
        "rgb": 16722565, # Neural Magenta
        "flame": "burning-neural-magenta",
        "tag": "ai-neural-systems"
    },
    {
        "keywords": ["reverse", "reversing", "binary", "assembly", "disasm", "ghidra", "radare"],
        "icon": "🔬",
        "color": "#ff5500",
        "rgb": 16733440, # Biohazard Orange
        "flame": "burning-biohazard-orange",
        "tag": "reverse-engineering"
    },
    {
        "keywords": ["malware", "virus", "trojan", "worm", "ransomware", "rootkit"],
        "icon": "☣️",
        "color": "#ff0033",
        "rgb": 16711731, # Toxic Red
        "flame": "burning-toxic-crimson",
        "tag": "malware-analysis"
    },
    {
        "keywords": ["osint", "intel", "recon", "threat actor", "campaign", "apt"],
        "icon": "🎯",
        "color": "#e63946",
        "rgb": 15088070, # Hunter Crimson
        "flame": "burning-hunter-flame",
        "tag": "threat-intelligence"
    },
    {
        "keywords": ["hardware", "iot", "firmware", "silicon", "chip", "rf", "radio"],
        "icon": "🔌",
        "color": "#ffaa00",
        "rgb": 16755200, # Pulse Amber
        "flame": "burning-pulse-amber",
        "tag": "hardware-iot"
    },
    {
        "keywords": ["web", "owasp", "burp", "sql", "xss", "csrf", "api"],
        "icon": "🌐",
        "color": "#00d2ff",
        "rgb": 539903, # Cobalt Cyan
        "flame": "burning-cobalt-cyan",
        "tag": "web-security"
    }
]

# Rotating neon palette for any other arbitrary/unrecognized folder
DYNAMIC_PALETTE = [
    {"icon": "⚡", "color": "#00f0ff", "rgb": 61695, "flame": "burning-electric-cyan"},
    {"icon": "🔮", "color": "#bd00ff", "rgb": 12386559, "flame": "burning-mystic-violet"},
    {"icon": "🛰️", "color": "#00ffaa", "rgb": 65450, "flame": "burning-neon-mint"},
    {"icon": "🧬", "color": "#ff0077", "rgb": 16711800, "flame": "burning-plasma-pink"},
    {"icon": "🛸", "color": "#ffb703", "rgb": 16758531, "flame": "burning-solar-flare"},
    {"icon": "🌌", "color": "#3a86ff", "rgb": 3835647, "flame": "burning-deep-nebula"},
    {"icon": "🌋", "color": "#fb5607", "rgb": 16471559, "flame": "burning-magma-orange"}
]

def resolve_domain_profile(folder_name):
    low = folder_name.lower()
    for rule in DOMAIN_RULES:
        for kw in rule["keywords"]:
            if kw in low:
                return rule
    # Deterministic hash selection for any unknown folder
    idx = sum(ord(c) for c in folder_name) % len(DYNAMIC_PALETTE)
    chosen = DYNAMIC_PALETTE[idx]
    clean_tag = re.sub(r'[^a-zA-Z0-9]+', '-', folder_name.strip().lower()).strip('-')
    return {
        "keywords": [folder_name.lower()],
        "icon": chosen["icon"],
        "color": chosen["color"],
        "rgb": chosen["rgb"],
        "flame": chosen["flame"],
        "tag": clean_tag
    }

# ------------------------------------------------------------------------------
# CORE BRAIN IDENTIFIER
# ------------------------------------------------------------------------------
CORE_BRAIN_BASENAME = "🧠 Attack Surface Telemetry & Threat Defense Nexus"
CORE_BRAIN_FALLBACK = "Attack Surface Telemetry & Threat Defense Nexus"

def find_core_brain_path():
    for root, dirs, files in os.walk(VAULT_DIR):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "scripts"]
        for f in files:
            if f.endswith(".md") and "Attack Surface Telemetry" in f:
                return os.path.join(root, f)
    return None

# ------------------------------------------------------------------------------
# FOLDER SCAN & HUB NOTE SYNCHRONIZATION
# ------------------------------------------------------------------------------
def sync_vault_domains():
    ignored_folders = {".obsidian", "scripts", ".trash", "templates", ".git"}
    discovered_domains = []
    
    # 1. Scan immediate subdirectories
    subdirs = []
    for item in sorted(os.listdir(VAULT_DIR)):
        item_path = os.path.join(VAULT_DIR, item)
        if os.path.isdir(item_path) and item not in ignored_folders and not item.startswith("."):
            subdirs.append(item)
            
    for folder in subdirs:
        folder_path = os.path.join(VAULT_DIR, folder)
        profile = resolve_domain_profile(folder)
        icon = profile["icon"]
        
        # Determine Hub Note path
        # Look for existing files with emoji or matching name
        all_mds = [f for f in os.listdir(folder_path) if f.endswith(".md")]
        
        hub_file = None
        # Priority 1: file starting with emoji icon
        for f in all_mds:
            if f.startswith(icon) and folder in f:
                hub_file = f
                break
        # Priority 2: file exactly matching folder name or emoji
        if not hub_file:
            for f in all_mds:
                f_base = f[:-3]
                if f_base == folder or (any(rule["icon"] in f for rule in DOMAIN_RULES) and folder in f):
                    hub_file = f
                    break
        # Priority 3: special known hubs (e.g. Tactical UI Library)
        if not hub_file:
            for f in all_mds:
                if "tactical ui" in f.lower() and "library" in f.lower():
                    hub_file = f
                    break
                    
        expected_hub_name = f"{icon} {folder}.md"
        hub_path = os.path.join(folder_path, expected_hub_name)
        
        # If an un-prefixed hub file exists, rename it cleanly
        if hub_file and hub_file != expected_hub_name:
            old_hub_path = os.path.join(folder_path, hub_file)
            with open(old_hub_path, "r", encoding="utf-8", errors="ignore") as f:
                old_text = f.read()
            # Ensure alias
            alias_to_add = hub_file[:-3]
            if "aliases:" in old_text:
                if alias_to_add not in old_text:
                    old_text = old_text.replace("aliases:", f"aliases:\n  - \"{alias_to_add}\"\n  - \"{folder}\"")
            else:
                old_text = f"---\naliases:\n  - \"{alias_to_add}\"\n  - \"{folder}\"\n---\n" + old_text
            with open(hub_path, "w", encoding="utf-8") as f:
                f.write(old_text)
            try:
                os.remove(old_hub_path)
            except Exception:
                pass
            print(f"[⚡] Renamed Hub: {folder}/{hub_file} -> {expected_hub_name}")
            hub_file = expected_hub_name
        elif not hub_file:
            # Hub note does not exist yet: create brand new glowing hub note!
            hub_content = f"""---
title: "{icon} {folder}"
aliases:
  - "{folder}"
  - "{folder} Hub"
  - "{folder} MOC"
tags:
  - domain/{profile['tag']}
  - codex/domain-hub
color: "{profile['color']}"
icon: "{icon}"
flame: "{profile['flame']}"
date_created: 2026-09-26
status: Domain Hub Active
summary: "Central operational hub for {folder} with burning {profile['color']} flame node telemetry."
---

<!-- BREADCRUMB -->
<div style="font-family: monospace; font-size: 11px; color: #4d6980; margin-bottom: 12px; letter-spacing: 0.5px;">
  The Codex / <span style="color: {profile['color']};">{folder}</span>
</div>

<div class="mission-header" style="border-top: 3px solid {profile['color']};">
  <div class="mission-top-strip">
    <span class="mission-id">[DOMAIN // {profile['tag'].upper()}]</span>
    <span class="mission-clearance" style="color: {profile['color']};">BURNING FLAME NODE ACTIVE</span>
  </div>
  <h1 class="mission-title">{icon} <span style="color: {profile['color']};">{folder.upper()}</span> <span class="accent-cyan">DOMAIN</span></h1>
  <div style="color: #8faec5; font-size: 13px; line-height: 1.5;">
    Central neural cluster for {folder}. All sub-topics and intelligence runbooks branch from this burning node.
  </div>
</div>

<div class="flame-node-badge" style="--flame-color: {profile['color']}; border-left: 4px solid {profile['color']};">
  <span style="font-size: 18px;">{icon}</span>
  <span style="color: {profile['color']}; font-weight: bold; font-size: 12px;">ACTIVE BURNING FLAME CLUSTER // STATUS: OPERATIONAL</span>
</div>

## 🔗 Sub-topic Neural Links
<!-- AUTOMATICALLY SYNCED BY GRAPH FOLDER ENGINE -->

## 🧠 Core Brain Connection
- [[{CORE_BRAIN_BASENAME}|Attack Surface Telemetry & Threat Defense Nexus (Core Hub)]]
"""
            with open(hub_path, "w", encoding="utf-8") as f:
                f.write(hub_content)
            print(f"[+] Created New Domain Hub: {folder}/{expected_hub_name}")
            hub_file = expected_hub_name
            
        # 2. Scan all sub-notes in folder
        current_sub_notes = []
        for f in sorted(os.listdir(folder_path)):
            if f.endswith(".md") and f != hub_file:
                current_sub_notes.append(f)
                
        # 3. Ensure each sub-note links back to the hub note
        hub_clean_name = hub_file[:-3]
        for sn in current_sub_notes:
            sn_path = os.path.join(folder_path, sn)
            with open(sn_path, "r", encoding="utf-8", errors="ignore") as f:
                sn_text = f.read()
            # Check if hub note or folder is linked
            if f"[[{hub_clean_name}" not in sn_text and f"[[{folder}" not in sn_text:
                connection_block = f"\n\n---\n## 🔗 Domain Connection\n- [[{hub_clean_name}|{icon} {folder}]]\n"
                with open(sn_path, "a", encoding="utf-8") as f:
                    f.write(connection_block)
                    
        # 4. Update Hub Note to list all sub-notes
        with open(hub_path, "r", encoding="utf-8", errors="ignore") as f:
            h_text = f.read()
            
        links_block = "\n".join([f"- [[{sn[:-3]}|{sn[:-3]}]]" for sn in current_sub_notes])
        if "## 🔗 Sub-topic Neural Links" in h_text:
            parts = h_text.split("## 🔗 Sub-topic Neural Links")
            head = parts[0] + "## 🔗 Sub-topic Neural Links\n"
            rest = parts[1]
            tail = f"\n\n## 🧠 Core Brain Connection\n- [[{CORE_BRAIN_BASENAME}|Attack Surface Telemetry & Threat Defense Nexus (Core Hub)]]\n"
            if "## 🧠 Core Brain Connection" in rest:
                tail = "## 🧠 Core Brain Connection" + rest.split("## 🧠 Core Brain Connection")[1]
            elif "## 🔗 Neural Core Connection" in rest:
                tail = "## 🧠 Core Brain Connection" + rest.split("## 🔗 Neural Core Connection")[1]
            new_h_text = head + links_block + "\n\n" + tail
            if new_h_text.strip() != h_text.strip():
                with open(hub_path, "w", encoding="utf-8") as f:
                    f.write(new_h_text)
                    
        discovered_domains.append({
            "folder": folder,
            "hub_file": hub_file,
            "hub_path": hub_path,
            "sub_notes": current_sub_notes,
            "profile": profile
        })
        
    return discovered_domains

# ------------------------------------------------------------------------------
# CORE BRAIN CROSS-LINKING
# ------------------------------------------------------------------------------
def sync_core_brain(domains):
    core_path = find_core_brain_path()
    if not core_path or not os.path.exists(core_path):
        return
        
    with open(core_path, "r", encoding="utf-8", errors="ignore") as f:
        core_text = f.read()
        
    domain_links = []
    for d in domains:
        hb = d["hub_file"][:-3]
        icon = d["profile"]["icon"]
        color = d["profile"]["color"]
        domain_links.append(f"- [[{hb}|{icon} {d['folder']} ({color} Flame)]]")
        
    core_section = "## 🌐 Neural Knowledge Graph Core // All Primary Domains\n" + \
                   "Connecting the central analysis engine to all primary knowledge wings and operational spheres:\n\n" + \
                   "\n".join(domain_links) + "\n"
                   
    if "## 🌐 Neural Knowledge Graph Core" in core_text:
        parts = core_text.split("## 🌐 Neural Knowledge Graph Core")
        new_core_text = parts[0] + core_section
    else:
        new_core_text = core_text.rstrip() + "\n\n---\n" + core_section
        
    if new_core_text.strip() != core_text.strip():
        with open(core_path, "w", encoding="utf-8") as f:
            f.write(new_core_text)
        print(f"[+] Core Brain synchronized with {len(domains)} primary domains!")

# ------------------------------------------------------------------------------
# NATIVE GRAPH VIEW CONFIGURATION (.obsidian/graph.json)
# ------------------------------------------------------------------------------
def sync_graph_json(domains):
    graph_path = os.path.join(VAULT_DIR, ".obsidian", "graph.json")
    ws_path = os.path.join(VAULT_DIR, ".obsidian", "workspace.json")
    
    # Central Supernova Core Brain
    color_groups = [
        {
            "query": "file:Attack Surface",
            "color": { "a": 1, "rgb": 16777215 } # Supernova White (#ffffff)
        }
    ]
    
    for d in domains:
        folder = d["folder"]
        # Extract a clean query keyword
        if " - " in folder:
            clean_word = folder.split(" - ")[-1].strip()
        else:
            clean_word = folder.strip()
            
        color_groups.append({
            "query": f"path:{clean_word}",
            "color": { "a": 1, "rgb": d["profile"]["rgb"] }
        })
        
    # Additional key anchors
    color_groups.append({
        "query": "file:Getting Started",
        "color": { "a": 1, "rgb": 16765286 } # Gold
    })
    
    # Load existing graph settings if available to preserve user physics
    existing_cfg = {}
    if os.path.exists(graph_path):
        try:
            with open(graph_path, "r", encoding="utf-8") as f:
                existing_cfg = json.load(f)
        except Exception:
            existing_cfg = {}
            
    graph_cfg = {
        "collapse-filter": existing_cfg.get("collapse-filter", False),
        "search": existing_cfg.get("search", ""),
        "showTags": existing_cfg.get("showTags", False),
        "showAttachments": existing_cfg.get("showAttachments", False),
        "hideUnresolved": existing_cfg.get("hideUnresolved", False),
        "showOrphans": existing_cfg.get("showOrphans", True),
        "collapse-color-groups": False,
        "colorGroups": color_groups,
        "collapse-display": False,
        "showArrow": True,
        "textFadeMultiplier": existing_cfg.get("textFadeMultiplier", 0.6),
        "nodeSizeMultiplier": existing_cfg.get("nodeSizeMultiplier", 2.2),
        "lineSizeMultiplier": existing_cfg.get("lineSizeMultiplier", 2.2),
        "collapse-forces": False,
        "centerStrength": existing_cfg.get("centerStrength", 0.55),
        "repelStrength": existing_cfg.get("repelStrength", 16),
        "linkStrength": existing_cfg.get("linkStrength", 1),
        "linkDistance": existing_cfg.get("linkDistance", 220),
        "scale": existing_cfg.get("scale", 0.85),
        "close": False
    }
    
    with open(graph_path, "w", encoding="utf-8") as f:
        json.dump(graph_cfg, f, indent=2)
    print(f"[+] Synchronized .obsidian/graph.json with {len(color_groups)} burning flame color groups!")
    
    # Sync with workspace.json graph leaves
    if os.path.exists(ws_path):
        try:
            with open(ws_path, "r", encoding="utf-8") as f:
                ws = json.load(f)
                
            def patch_leaf(d):
                if isinstance(d, dict):
                    if d.get("type") == "leaf" and d.get("state", {}).get("type") == "graph":
                        d["state"]["state"] = graph_cfg
                    for v in d.values():
                        patch_leaf(v)
                elif isinstance(d, list):
                    for item in d:
                        patch_leaf(item)
                        
            patch_leaf(ws)
            with open(ws_path, "w", encoding="utf-8") as f:
                json.dump(ws, f, indent=2)
        except Exception:
            pass

# ------------------------------------------------------------------------------
# WATCHER DAEMON (CONTINUOUS AUTO-DETECTION)
# ------------------------------------------------------------------------------
def run_watcher():
    print("⚡ [GHOST_NET] Graph Folder Engine Watcher Daemon Active...")
    print(f"[*] Monitoring Vault: {VAULT_DIR}")
    print("[*] Press Ctrl+C to terminate watcher.")
    
    last_folders = set()
    while True:
        try:
            current_folders = set([
                f for f in os.listdir(VAULT_DIR)
                if os.path.isdir(os.path.join(VAULT_DIR, f))
                and not f.startswith(".")
                and f not in {"scripts", ".trash", "templates"}
            ])
            
            if current_folders != last_folders:
                added = current_folders - last_folders
                if added:
                    print(f"\n[🔥] New domain folder(s) detected: {', '.join(added)}")
                domains = sync_vault_domains()
                sync_core_brain(domains)
                sync_graph_json(domains)
                last_folders = current_folders
                print(f"[✓] Graph view synchronized at {time.strftime('%H:%M:%S')}")
                
            time.sleep(3)
        except KeyboardInterrupt:
            print("\n[!] Watcher terminated by operator.")
            break
        except Exception as e:
            print(f"[!] Watcher error: {e}")
            time.sleep(5)

# ------------------------------------------------------------------------------
# MAIN EXECUTION ENTRYPOINT
# ------------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="GHOST_NET Graph Folder Engine")
    parser.add_argument("--watch", action="store_true", help="Run in continuous background watcher mode")
    parser.add_argument("--status", action="store_true", help="Print current domain nodes status")
    args = parser.parse_args()
    
    if args.watch:
        run_watcher()
        return
        
    print("╭─── [ OP_NODE: OFFSEC-GRAPH-ENGINE // OPERATOR: LUCIFER ] ────────────────────────")
    print("│ ⚡ STATUS: ENGAGED | DIRECTIVE: NATIVE_GRAPH_SYNC | MATRIX: ACTIVE")
    print("╰──────────────────────────────────────────────────────────────────────────────")
    print(f"[*] Vault Target: {VAULT_DIR}")
    
    domains = sync_vault_domains()
    print(f"[i] Discovered {len(domains)} active domain clusters:")
    for d in domains:
        print(f"    - {d['profile']['icon']} {d['folder']} ({len(d['sub_notes'])} sub-notes) -> Color: {d['profile']['color']} ({d['profile']['flame']})")
        
    sync_core_brain(domains)
    sync_graph_json(domains)
    print("\n⚡ [GHOST_NET] Native Obsidian Graph View fully synchronized with burning flame nodes!")

if __name__ == "__main__":
    main()
