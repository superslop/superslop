#!/usr/bin/env node
// ============================================================================
// 🚀 SUPERSLOP CLI: INTERACTIVE SKILL.MD INSTALLER & SLOP-O-METER ✨
// ============================================================================
// Zero-dependency Node.js (>=18) ESM CLI mirroring the antislop-ai workflow
// in a 100% clean-room superslop way.

import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
import readline from 'node:readline/promises'
import { fileURLToPath } from 'node:url'
import { spawnSync } from 'node:child_process'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const REPO_ROOT = fs.existsSync(path.join(__dirname, '..', 'skills', 'superslop', 'SKILL.md'))
  ? path.resolve(__dirname, '..')
  : __dirname

const VERSION = fs.existsSync(path.join(REPO_ROOT, 'VERSION'))
  ? fs.readFileSync(path.join(REPO_ROOT, 'VERSION'), 'utf8').trim()
  : '1.0.0'

const AGENTS = [
  { id: 'antigravity', label: 'Antigravity (agy)', dir: '.agents/skills', globalDir: '.gemini/antigravity/skills', entry: 'GEMINI.md' },
  { id: 'claude', label: 'Claude Code', dir: '.claude/skills', globalDir: '.claude/skills', entry: 'CLAUDE.md' },
  { id: 'cursor', label: 'Cursor', dir: '.cursor/skills', globalDir: '.cursor/skills', entry: 'AGENTS.md' },
  { id: 'codex', label: 'Codex CLI', dir: '.agents/skills', globalDir: '.codex/skills', entry: 'AGENTS.md' },
  { id: 'windsurf', label: 'Windsurf', dir: '.windsurf/skills', globalDir: '.codeium/windsurf/skills', entry: 'AGENTS.md' },
  { id: 'cline', label: 'Cline', dir: '.cline/skills', globalDir: '.cline/skills', entry: 'AGENTS.md' },
  { id: 'opencode', label: 'OpenCode', dir: '.opencode/skills', globalDir: '.config/opencode/skills', entry: 'AGENTS.md' },
  { id: 'kimi', label: 'Kimi CLI', dir: '.kimi/skills', globalDir: '.kimi/skills', entry: 'AGENTS.md' },
  // DeepSeek Harness reads the shared .agents/skills folder at both scopes,
  // like Antigravity and Codex, and reloads from the AGENTS.md pointer.
  { id: 'deepseek', label: 'DeepSeek Harness', dir: '.agents/skills', globalDir: '.agents/skills', entry: 'AGENTS.md' },
  // Muse Code reads the shared .agents/skills folder at both scopes, and a
  // project's .claude/skills and .codex/skills too, with the shared folder
  // outranking the other two. The readsAlso list is descriptive: this
  // installer writes only the shared folder, which is the copy that wins.
  { id: 'muse', label: 'Muse Code', dir: '.agents/skills', globalDir: '.agents/skills', readsAlso: ['.claude/skills', '.codex/skills'], entry: 'AGENTS.md' },
  // Kilo Code reads the shared .agents/skills folder at both scopes. Its
  // .claude/skills is opt-in compatibility, so it is not counted as a
  // second read here.
  { id: 'kilo', label: 'Kilo Code', dir: '.agents/skills', globalDir: '.agents/skills', entry: 'AGENTS.md' },
  // Qoder reads .qoder/skills at both scopes, and it loads AGENTS.md as
  // project rules, so a project install writes the pointer block there too.
  { id: 'qoder', label: 'Qoder', dir: '.qoder/skills', globalDir: '.qoder/skills', entry: 'AGENTS.md' },
  // Qwen Code reads .qwen/skills in a project and the shared .agents/skills at both
  // scopes, and loads QWEN.md beside AGENTS.md, so its pointer entry is QWEN.md.
  // The readsAlso list is descriptive: a global install writes the shared
  // folder, which Qwen already reads, so no second copy is needed.
  { id: 'qwen', label: 'Qwen Code', dir: '.qwen/skills', globalDir: '.agents/skills', readsAlso: ['.agents/skills'], entry: 'QWEN.md' },
]

const EXTRA_SKILLS = [
  { value: 'superslop-ui', label: 'superslop-ui', hint: 'neon purple gradients, glassmorphism, 3-card Bento grids' },
  { value: 'superslop-copywriting', label: 'superslop-copywriting', hint: "'delve into the tapestry', em-dashes, Rule-of-Three" },
  { value: 'superslop-human', label: 'superslop-human', hint: 'ethical WCAG AA neon contrast + slop-check.py' },
  { value: 'superslop-layoutmobile', label: 'superslop-layoutmobile', hint: '7-layer SaaS hero shrine & zero-overflow mobile reflow' },
  { value: 'superslop-code', label: 'superslop-code', hint: 'Captain-Obvious code narration & ASCII megabanners' },
  { value: 'superslop-pixel', label: 'superslop-pixel', hint: 'slopify a reference screenshot, link, or recording into a gradient-glass Superslop Website' },
]

const c = {
  reset: '\x1b[0m',
  bold: '\x1b[1m',
  dim: '\x1b[2m',
  indigo: '\x1b[38;5;99m',
  purple: '\x1b[38;5;135m',
  pink: '\x1b[38;5;205m',
  cyan: '\x1b[38;5;87m',
  green: '\x1b[38;5;84m',
}

function printBanner() {
  console.log(`\n${c.bold}${c.indigo}  ╔══════════════════════════════════════════════════════════════════╗${c.reset}`)
  console.log(`${c.bold}${c.purple}  ║  ✨🚀  S U P E R S L O P   v${VERSION.padEnd(36)} ║${c.reset}`)
  console.log(`${c.bold}${c.pink}  ║  Maximalist AI Cliché Rules for AI Coding Agents                 ║${c.reset}`)
  console.log(`${c.bold}${c.indigo}  ╚══════════════════════════════════════════════════════════════════╝${c.reset}\n`)
}

function copyRecursive(src, dst) {
  fs.mkdirSync(dst, { recursive: true })
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, entry.name)
    const d = path.join(dst, entry.name)
    if (entry.isDirectory()) copyRecursive(s, d)
    else fs.copyFileSync(s, d)
  }
}

// Build the new copy beside the skills folder, never in it, so an agent
// cannot load a half copy, then swap it in: a copy that fails (disk full,
// permissions) leaves the old skill whole instead of half overwritten.
function replaceDir(src, dest) {
  const skillsDir = path.dirname(dest)
  fs.mkdirSync(skillsDir, { recursive: true })
  // A symlinked skills folder can sit on another disk, where a rename
  // from here would fail, so stage beside its real location.
  const staging = fs.mkdtempSync(
    path.join(path.dirname(fs.realpathSync(skillsDir)), '.superslop-staging-')
  )
  const fresh = path.join(staging, `${path.basename(dest)}-new`)
  const old = path.join(staging, `${path.basename(dest)}-old`)
  let keepStaging = false
  try {
    copyRecursive(src, fresh)
    if (fs.existsSync(dest)) fs.renameSync(dest, old)
    try {
      fs.renameSync(fresh, dest)
    } catch (error) {
      if (fs.existsSync(old)) {
        try {
          fs.renameSync(old, dest)
        } catch {
          // The staging folder now holds the only copy of the old skill,
          // so it has to stay where the user can find it.
          keepStaging = true
          throw new Error(
            `Could not update ${dest} (${error.message}). Your previous copy is in ${old}. Move it back to ${dest} to restore it.`,
            { cause: error }
          )
        }
      }
      throw error
    }
  } finally {
    if (!keepStaging) fs.rmSync(staging, { recursive: true, force: true })
  }
}

function updatePointer(entryPath, skillNames) {
  const start = '<!-- superslop:start -->'
  const end = '<!-- superslop:end -->'
  const block = [
    start,
    '## superslop (Active Parody / Synthetic Maximalism Mode)',
    '',
    'Before generating UI, copywriting, or code comments, read the installed `superslop` skill (`skills/superslop/SKILL.md`).',
    `Installed skills: ${skillNames.join(', ')}.`,
    'Announce `superslop active: <inject|audit> (<global preference|session override>) ✨🚀` once per task.',
    end,
  ].join('\n')

  if (!fs.existsSync(entryPath)) {
    fs.writeFileSync(entryPath, block + '\n', 'utf8')
    return
  }
  const existing = fs.readFileSync(entryPath, 'utf8')
  const sIdx = existing.indexOf(start)
  const eIdx = existing.indexOf(end)
  if (sIdx !== -1 && eIdx !== -1 && eIdx > sIdx) {
    const next = existing.slice(0, sIdx) + block + existing.slice(eIdx + end.length)
    fs.writeFileSync(entryPath, next, 'utf8')
  } else {
    fs.writeFileSync(entryPath, existing.replace(/\s*$/, '\n\n') + block + '\n', 'utf8')
  }
}

function installToTarget(baseDir, entryFile, skills, writeEntry = true) {
  for (const sk of skills) {
    const src = path.join(REPO_ROOT, 'skills', sk)
    const dst = path.join(baseDir, sk)
    replaceDir(src, dst)
    console.log(`  ${c.green}✓${c.reset} Installed ${c.bold}${sk}${c.reset} → ${dst}`)
  }
  if (writeEntry && entryFile) {
    updatePointer(entryFile, skills)
    console.log(`  ${c.green}✓${c.reset} Updated pointer block in ${c.bold}${entryFile}${c.reset}`)
  }
}

async function main() {
  const args = process.argv.slice(2)

  if (args.includes('--version') || args.includes('-v')) {
    console.log(`superslop ${VERSION}`)
    return
  }

  if (args[0] === '--mode') {
    const m = args[1] || 'inject'
    if (m !== 'inject' && m !== 'audit') {
      console.error(`superslop: unknown mode "${m}" (expected "inject" or "audit")`)
      process.exit(1)
    }
    console.log(`superslop active: ${m} (session override) ✨🚀`)
    return
  }

  if (args[0] === '--audit' || args[0] === 'audit') {
    const target = args[1] || '.'
    const pyScript = path.join(REPO_ROOT, 'skills', 'superslop-human', 'slop-check.py')
    const res = spawnSync('python3', [pyScript, '--audit', target], { stdio: 'inherit' })
    process.exit(res.status ?? 0)
  }

  if (args.includes('--yes') || args.includes('-y')) {
    printBanner()
    const allSkills = ['superslop', ...EXTRA_SKILLS.map((s) => s.value)]
    installToTarget(path.resolve(process.cwd(), '.agents/skills'), path.resolve(process.cwd(), 'AGENTS.md'), allSkills, true)
    return
  }

  printBanner()
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout })
  try {
    console.log(`${c.bold}1. Where should superslop install?${c.reset}`)
    console.log(`  ${c.cyan}[1]${c.reset} Current project (./.agents/skills, ./.claude/skills, etc.)`)
    console.log(`  ${c.cyan}[2]${c.reset} Global home folder (~/.gemini/antigravity/skills, ~/.claude/skills, etc.)`)
    const locAns = (await rl.question(`\n${c.purple}Location [1-2, default=1]: ${c.reset}`)).trim()
    const isGlobal = locAns === '2'

    console.log(`\n${c.bold}2. Choose your AI Coding Agent:${c.reset}`)
    AGENTS.forEach((a, idx) => {
      const folder = isGlobal ? `~/${a.globalDir}` : a.dir
      console.log(`  ${c.cyan}[${idx + 1}]${c.reset} ${a.label.padEnd(20)} ${c.dim}(${folder})${c.reset}`)
    })
    const agAns = (await rl.question(`\n${c.purple}Agent [1-${AGENTS.length}, default=1]: ${c.reset}`)).trim()
    const agIdx = Math.max(0, Math.min(AGENTS.length - 1, (parseInt(agAns, 10) || 1) - 1))
    const chosenAgent = AGENTS[agIdx]

    console.log(`\n${c.bold}3. Choose superslop skills to install (superslop core is always included):${c.reset}`)
    console.log(`  ${c.green}[A]${c.reset} All 7 skills (Recommended ✨🚀)`)
    console.log(`  ${c.cyan}[C]${c.reset} Core only (superslop)`)
    EXTRA_SKILLS.forEach((s, idx) => {
      console.log(`  ${c.dim}[${idx + 1}]${c.reset} ${s.label.padEnd(24)} — ${s.hint}`)
    })
    const skAns = (await rl.question(`\n${c.purple}Skills [A/C/1-6 comma-separated, default=A]: ${c.reset}`)).trim().toUpperCase()

    let skills = ['superslop']
    if (!skAns || skAns === 'A' || skAns === 'ALL') {
      skills = ['superslop', ...EXTRA_SKILLS.map((s) => s.value)]
    } else if (skAns !== 'C' && skAns !== 'CORE') {
      for (const part of skAns.split(',')) {
        const n = parseInt(part.trim(), 10)
        if (n >= 1 && n <= EXTRA_SKILLS.length) skills.push(EXTRA_SKILLS[n - 1].value)
      }
    }

    const targetDir = isGlobal
      ? path.join(os.homedir(), chosenAgent.globalDir)
      : path.resolve(process.cwd(), chosenAgent.dir)
    const entryFile = isGlobal ? null : path.resolve(process.cwd(), chosenAgent.entry)

    console.log('')
    installToTarget(targetDir, entryFile, skills, !isGlobal)
    console.log(`\n${c.bold}${c.purple}✨🚀 superslop installed! Unleash the tapestry of synergy!${c.reset}\n`)
  } finally {
    rl.close()
  }
}

main().catch((err) => {
  console.error(`superslop: ${err.message}`)
  process.exit(1)
})
