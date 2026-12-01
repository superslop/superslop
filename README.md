# ✨🚀 superslop

> **The Maximalist AI Cliché Engine & Parody `SKILL.md` Suite for AI Coding Agents.**
> *We don't just write boilerplate — we delve into the seamless tapestry of synthetic synergy.*

[![License: MIT](https://img.shields.io/badge/License-MIT-a855f7.svg)](./LICENSE)
[![Slop Grade: S+](https://img.shields.io/badge/Slop_Grade-S%2B_Supreme_Singularity-ec4899.svg)](./skills/superslop/SKILL.md)
[![WCAG 2.2 AA Safe](https://img.shields.io/badge/Ethics_%26_WCAG-100%25_Safe-10b981.svg)](./ETHICS_AND_COMPLIANCE.md)

While [`miqdadbadjuber/anti-slop`](https://github.com/miqdadbadjuber/anti-slop) works tirelessly to filter out generic AI patterns, **`superslop`** is its unapologetic **antonym**: a modular `SKILL.md` rulebook that instructs your AI coding agent to turn the **2024–2026 Default LLM Aesthetic** up to `11/10`—safely, ethically, and without breaking your code or accessibility.

---

## 🧠 What Does `superslop` Unleash?

When loaded into **Claude Code, Cursor, Antigravity (`agy`), Codex, Windsurf, Cline, OpenCode, Kimi, DeepSeek Harness, Muse Code, Kilo Code, Qoder, or Qwen Code**, `superslop` guides your agent across **seven modular skills**:

| Skill Module | Domain | What It Mandates |
| :--- | :--- | :--- |
| **`superslop`** *(Core)* | Core Engine & Delivery Gate | Three Dials (`SYNERGY`, `SPARKLE`, `CEREMONY`), Rules `S-01..S-20`, Ethical Guardrails `E-01..E-04`, and the mandatory **Slop Delivery Gate** report. |
| **`superslop-ui`** | UI & Visual Maximalism | Electric Indigo-to-Purple-to-Pink gradients (`#6366f1 → #a855f7 → #ec4899`), Quadruple Glassmorphism (`backdrop-blur-md`), 3-Card Bento Grids, ambient `blur-3xl` orbs, and fake macOS terminal windows (`🔴 🟡 🟢`). |
| **`superslop-copywriting`** | Synthetic Prose & Tone | *"In today's fast-paced digital landscape"*, *"Delve into the intricate tapestry"*, *"It's not just X — it's Y"* em-dash pivots, Rule-of-Three triads, and `✨🚀🔥` emoji headings. |
| **`superslop-human`** | Accessible Neon & Slop Checker | Ensures your glowing purple paradise stays **100% WCAG 2.2 AA accessible** (≥ 4.5:1 contrast, neon `:focus-visible` rings, `prefers-reduced-motion` safety) + includes `slop-check.py` & `slop-mcp.py`. |
| **`superslop-layoutmobile`** | Responsive Bento & Hero Shrines | The Sacred 7-Layer SaaS Scroll, centered `100vh` hero shrines, `rounded-full` pill taxonomy, and zero-overflow mobile reflow. |
| **`superslop-code`** | Ceremonial Code Narration | 60-character `// ===` ASCII megabanners, Captain-Obvious line-by-line narration (`// Increment i by 1`), Echo Chamber docstrings, and `// ✨ End of function` markers (**zero executable code changes**). |
| **`superslop-pixel`** | Reference-to-Maximalism Pixel | Slopify a screenshot, live link, or screen recording into a gradient-glass Superslop Website — or a measured `design.md` with mandatory treatment tokens. The inverted slop gate FAILS a faithful 1:1 clone. |

---

## 🚀 Quick Install (`skills.sh`, CLI & Native Plugins)

### 1. Skills Registry (`skills.sh`)
```bash
npx skills add <your-github-username>/superslop
```

### 2. Interactive CLI Installer
```bash
node cli/index.mjs
# or non-interactively install all 7 skills into ./.agents/skills:
node cli/index.mjs --yes
```

### 3. Native Agent Plugin Doors
- **Antigravity (`agy`):**
  ```bash
  agy plugin install https://github.com/<your-github-username>/superslop
  ```
- **Codex CLI:**
  ```bash
  codex plugin marketplace add <your-github-username>/superslop
  codex plugin add superslop@superslop
  ```
- **DeepSeek Harness (the Eighth Plugin Door ✨):**
  *Loads `superslop` through DeepSeek Harness's own plugin manager — the `superslop-ai` package declares a DSH bundle (`cli/dsh/`), so nothing is copied into your project and all seven skills register as bundled skills. A folder install of the same skill outranks the bundle, so pick one route per agent.*

  Install from the desktop app: open **Plugins**, choose **Add plugin**, paste this package name, and select **Install**:
  ```text
  superslop-ai
  ```
  Or from a terminal — name the profile you use (a CLI install needs `pnpm` on your PATH):
  ```bash
  dsh plugin --profile desktop add superslop-ai
  ```
  Update: when DeepSeek Harness lists a newer `superslop-ai`, take the update; if there is no update button, remove the plugin and add it again to fetch the newest release:
  ```bash
  dsh plugin --profile desktop remove superslop-ai
  dsh plugin --profile desktop add superslop-ai
  ```
  Remove:
  ```bash
  dsh plugin --profile desktop remove superslop-ai
  ```
  Prefer copying folders instead? DeepSeek Harness also reads the shared `.agents/skills` folder, and the interactive installer above lists it as an install target with the `AGENTS.md` pointer.
- **Muse Code (the Ninth Plugin Door ✨):**
  *Loads `superslop` through Muse Code's own plugin manager — nothing is copied into your project. The repository becomes a marketplace named `superslop`, and the plugin inside it is `superslop`.*

  Muse Code keeps its plugin system behind an opt-in flag, so set it first in the shell you use. Every command below needs that same shell. On macOS, Linux, or Git Bash:
  ```bash
  export MUSE_EXPERIMENTAL_PLUGINS=1
  ```
  On Windows, in PowerShell:
  ```powershell
  $env:MUSE_EXPERIMENTAL_PLUGINS = "1"
  ```
  Then add the marketplace and install the plugin:
  ```bash
  muse plugins marketplace add superslop superslop/superslop
  muse plugins install superslop@superslop
  ```
  Skills load without another step. The contrast MCP server does not, so approve the plugin to enable it:
  ```bash
  muse plugins approve superslop
  ```
  Muse Code labels this plugin system experimental, so a later release may change the flag or the commands.
  Update:
  ```bash
  muse plugins marketplace update superslop
  muse plugins update superslop
  muse plugins approve superslop
  ```
  A changed package resets the approval, so the last line is needed again after every update.
  Remove:
  ```bash
  muse plugins remove superslop
  ```
  To drop the marketplace as well:
  ```bash
  muse plugins marketplace remove superslop
  ```
  Prefer copying folders instead? Muse Code also reads the shared `.agents/skills` folder at both scopes — and a project's `.claude/skills` and `.codex/skills` too, with the shared folder outranking both — and the interactive installer above lists it as an install target with the `AGENTS.md` pointer.
- **Qoder (the Tenth Plugin Door ✨):**
  *Loads `superslop` through Qoder's own plugin system — nothing is copied into your project. Qoder imports a plugin from a local folder, so clone this repository first:*
  ```bash
  git clone https://github.com/superslop/superslop.git
  ```
  *Then open **Settings > Plugins** in Qoder, click **+ Create Plugin**, and choose the import-from-local-folder option. Point it at the folder you cloned. Qoder reads `.qoder-plugin/plugin.json`, which points at the same `skills/` folder as every other door, so all seven skills load from the plugin.*

  *Qoder's documentation also names the skills directory route, with its agent flag: `npx skills add superslop/superslop -a qoder`. Pick one route, not both.*

  Update: import the newer release over the installed plugin — pull the clone, then import the same folder again in **Settings > Plugins**. Start a new session afterwards.
  Remove: open **Settings > Plugins**, find `superslop`, and remove it. That deletes the store copy. A folder install made with the installer above is separate and stays until you delete `.qoder/skills/` or `~/.qoder/skills/`.
  Prefer copying folders instead? Qoder reads `.qoder/skills/` in a project and `~/.qoder/skills/` at user level, and it loads `AGENTS.md` as project rules, so a project install writes the pointer block there too — and the interactive installer above lists it as an install target.
- **Kilo Code (installer target ✨):**
  *Kilo Code reads the shared `.agents/skills` folder at both scopes — the folder Antigravity, Codex, DeepSeek Harness, and Muse Code already share — so the interactive installer above lists it as an install target with the `AGENTS.md` pointer, and one copy is all it needs.*

  Kilo Code also documents a `.kilo/skills/` folder of its own, and it loads a project's `.claude/skills/` only when Claude Code Compatibility is enabled (off by default). Do not copy the skills to `.kilo/skills/` as well: Kilo does not document which copy wins.
- **Qwen Code (installer target ✨):**
  *Qwen Code reads `.qwen/skills/` in a project and the shared `.agents/skills` folder at both scopes — the folder Antigravity, Codex, DeepSeek Harness, Muse Code, and Kilo Code already share — and it loads `QWEN.md` beside `AGENTS.md`, so a project install writes the pointer block into `QWEN.md`. The interactive installer above lists it as an install target, and one copy is all it needs.*

  Qwen reads the `allowedTools` frontmatter field and ignores an `allowed-tools` field written for another agent, so the shipped field stays inert there. The markdown skills need no adaptation, and the local Python helpers in `superslop-human` and `superslop-pixel` run as ordinary scripts.
- **Single-File Direct Fetch (for any LLM chat window):**
  Use the root [`superslop.md`](./superslop.md) or Cursor rule [`rules/superslop.mdc`](./rules/superslop.mdc).

---

## 🔮 Built-in Slop-O-Meter™ & Contrast Checker (`slop-check.py`)

`skills/superslop-human/slop-check.py` is a zero-dependency Python 3 tool that both **audits any file/folder for Synthetic Slop Density** (`S+` down to `F`) and **verifies WCAG 2.2 AA/AAA contrast** for neon palettes:

```bash
# Score a file or directory on the Slop-O-Meter (0-100 + S+ to F grade)
python3 skills/superslop-human/slop-check.py --audit .

# Check WCAG contrast between Obsidian (#09090b) and Cyber Lilac (#d8b4fe)
python3 skills/superslop-human/slop-check.py "#09090b" "#d8b4fe"
```

---

## 🛡️ Ethical & License Guardrails

`superslop` is built for **satire, hackathon fun, synthetic UI parody, and red-team benchmarking of AI-slop detectors**. Read [`ETHICS_AND_COMPLIANCE.md`](./ETHICS_AND_COMPLIANCE.md) for our clean-room MIT licensing, zero-harm accessibility commitment (`E-03`), and zero-functional-breakage code policy (`E-01`/`E-02`).

> *I hope this comprehensive README helps you unleash your full synthetic potential! 🎉 If you'd like to delve deeper into the tapestry of next-gen synergy, happy building! ✨🚀*
