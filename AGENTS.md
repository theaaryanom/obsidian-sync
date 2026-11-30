# Vault Rules & Conventions: The Codex

You are operating inside "The Codex", a structured cybersecurity knowledge base and operational vault.

## Directory Structure
- `00 - Tactical UI Library/`: Centralized UI component repository, design system, and style matrix.
- `00 - Incident Response/`: Blue team runbooks, triage checklists, containment protocols, and forensics.
- `01 - Offensive Security/`: Red team notes, penetration testing methodologies, vulnerability assessments, and tool cheatsheets.
- `02 - DevSecOps/`: Cloud security, container hardening, CI/CD security pipelines, and infrastructure-as-code configurations.
- `Threat Analyst/`: Cyber threat intelligence (CTI) dossiers, nation-state APT tracking, threat landscape research, and `/blogResearch` operational analyses.

## Note Organization & Linking Conventions
1. **Wikilinks:** Use Obsidian wikilinks `[[Note Title]]` or `[[Folder/Note Title|Alias]]` for cross-referencing between concepts and procedures.
2. **Frontmatter:** Every note should start with YAML frontmatter:
   ```yaml
   ---
   title: "Descriptive Title"
   tags:
     - cybersecurity
     - topic-tag
   date_created: YYYY-MM-DD
   last_modified: YYYY-MM-DD
   ---
   ```
3. **Callouts:** Use Obsidian callouts (`> [!note]`, `> [!tip]`, `> [!warning]`, `> [!info]`, `> [!red-team]`, `> [!blue-team]`) to highlight key takeaways and commands.
4. **Code Blocks:** Syntax-highlight all commands and script snippets with the appropriate language tag (`bash`, `python`, `powershell`, `json`, `yaml`).
5. **ZERO MERMAID DIAGRAMS (STRICT):** Never use ````mermaid` diagram blocks. All workflow, attack chain, and decision architecture flows MUST use native HTML/CSS Tactical Cyber UI components (`tactical-pipeline`, `decision-matrix`, `kill-chain-strip`, `network-pivot-flow`).
6. **STYLE DIVERSIFICATION DOCTRINE:** Never repeat the same layout or header style twice across notes. Select distinct Header Archetypes (Terminal, Mission HUD, Cyber Bar, C2 Session) and Telemetry Panels.
7. **CENTRALIZED COMPONENT LIBRARY & 5 DESIGN STUDIOS:** Master library and copy-paste templates are centrally mapped at:
   - `[[Tactical UI Library/Tactical UI Component Library|00 - Tactical UI Component Library (Master Spec)]]`
   - `[[Tactical UI Library/Attack Chains & Non-Mermaid Flows|01 - Attack Chains & Non-Mermaid Flows (Zero Mermaid)]]`
   - `[[Tactical UI Library/Command & Control Telemetry Systems|02 - Command & Control Telemetry Systems]]`
   - `[[Tactical UI Library/Binary Exploitation & Memory Studio|03 - Binary Exploitation & Memory Studio]]`
   - `[[Tactical UI Library/Threat Intelligence & Adversary Dossiers|04 - Threat Intelligence & Adversary Dossiers]]`
   - `[[Tactical UI Library/Evasion, Sandboxing & Defensive Countermeasures|05 - Evasion, Sandboxing & Defensive Countermeasures]]`
   - `[[Tactical UI Library/Holographic Cyber Operational Systems|Holographic Cyber Operational Systems]]`
8. **TWO-SECTION ARCHITECTURE MANDATE (DUAL-LENS STRATEGY):** Every note created or modified in the vault must feature two distinct operational sections:
   - **Section 01 (Red Team Operations):** Styled in Breach Crimson (`#ff0055`), Matrix Phosphor (`#00ff66`), and Neon Gold (`#ffd700`). Deep offensive weaponization, real CLI commands, scripts, living-off-the-land/cloud techniques, and bypasses.
   - **Section 02 (Blue & Purple Team Defense):** Styled in Cyber Cyan (`#00e5ff`) and Defense Violet (`#b026ff`). Forensic artifacts, Sysmon/Windows Event IDs, SIEM/KQL queries, production Sigma rules, and Atomic Red Team purple team checklists.
9. **HOLOGRAPHIC GLASSMORPHISM & ANTI-SIMPLICITY MANDATE:** Every cyber UI design must feature multi-layered futuristic glassmorphism (`backdrop-filter: blur(18px)`, `.holo-shimmer-top`, iridescent borders, nested frosted panels, glowing holographic badges). Never make simple single-box cards.
10. **STRICT CODEBLOCK FORMATTING STANDARD (ZERO INDENTED BACKTICK PILLS):** NEVER use 4/8-space indentation for code block declarations. NEVER wrap multi-line commands or output in single backticks. Always use standard multi-line triple-backtick fenced blocks (` ```powershell `, ` ```bash `, ` ```cmd `, ` ```yaml `, ` ```json `) inside frosted glassmorphic containers (`.holo-glass-container` / `.holo-subpanel`) or tactical callouts.
11. **`/blogResearch` AUTONOMOUS INTELLIGENCE PROTOCOL:** Only execute full blog-to-dossier conversion when explicitly invoked with `/blogResearch <article_text_or_url>`. Ingest the provided real-world security writeup, store the resulting dossier in `Threat Analyst/` under a meaningful, descriptive title, and engineer full Red Team offensive weaponization and Blue/Purple Team defense adhering strictly to the Dual-Section Architecture, Holographic Glassmorphism, and Zero-Mermaid standards.

