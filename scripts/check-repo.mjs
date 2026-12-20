#!/usr/bin/env node
// Verifies repository integrity: all 7 skills, plugin manifests, synced rule files, and version match.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.resolve(__dirname, '..')

const EXPECTED_SKILLS = [
  'superslop',
  'superslop-ui',
  'superslop-copywriting',
  'superslop-human',
  'superslop-layoutmobile',
  'superslop-code',
  'superslop-pixel',
]

let errors = 0
function check(cond, msg) {
  if (!cond) {
    console.error(`FAIL: ${msg}`)
    errors++
  } else {
    console.log(`PASS: ${msg}`)
  }
}

const version = fs.readFileSync(path.join(ROOT, 'VERSION'), 'utf8').trim()
check(version.length > 0, `Root VERSION exists (${version})`)

for (const sk of EXPECTED_SKILLS) {
  const p = path.join(ROOT, 'skills', sk, 'SKILL.md')
  check(fs.existsSync(p), `skills/${sk}/SKILL.md exists`)
  if (fs.existsSync(p)) {
    const content = fs.readFileSync(p, 'utf8')
    check(content.startsWith(`---\nname: ${sk}\n`), `skills/${sk}/SKILL.md has valid frontmatter name`)
  }
}

check(fs.existsSync(path.join(ROOT, 'superslop.md')), 'Root superslop.md exists')
check(fs.existsSync(path.join(ROOT, 'rules', 'superslop.md')), 'rules/superslop.md exists')
check(fs.existsSync(path.join(ROOT, 'rules', 'superslop.mdc')), 'rules/superslop.mdc exists')
check(fs.existsSync(path.join(ROOT, 'skills', 'superslop-human', 'slop-check.py')), 'skills/superslop-human/slop-check.py exists')
check(fs.existsSync(path.join(ROOT, 'skills', 'superslop-human', 'slop-mcp.py')), 'skills/superslop-human/slop-mcp.py exists')

// DeepSeek Harness door (adapted from anti-slop v3.2.28): the bundle loads
// from the installed superslop-ai package, so its patch and exports must
// resolve to real files under cli/.
check(fs.existsSync(path.join(ROOT, 'cli', 'dsh', 'index.js')), 'cli/dsh/index.js exists (DeepSeek Harness plugin)')
check(fs.existsSync(path.join(ROOT, 'cli', 'dsh', 'locale', 'en.json')), 'cli/dsh/locale/en.json exists')

const cliPkgPath = path.join(ROOT, 'cli', 'package.json')
const cliPkg = JSON.parse(fs.readFileSync(cliPkgPath, 'utf8'))
check((cliPkg.files ?? []).includes('dsh/'), 'cli/package.json ships dsh/ in the superslop-ai package')

const dshPatch = cliPkg.dsh?.bundle?.patch
check(typeof dshPatch === 'string' && dshPatch.length > 0, 'cli/package.json declares dsh.bundle.patch')
if (dshPatch) {
  const patchPath = path.join(ROOT, 'cli', dshPatch.replace(/^\.\//, ''))
  check(fs.existsSync(patchPath), `dsh bundle patch exists at cli/${dshPatch.replace(/^\.\//, '')}`)
  if (fs.existsSync(patchPath)) {
    const rows = [...fs.readFileSync(patchPath, 'utf8').matchAll(/name:\s*'([^']+)'/g)]
    check(rows.length > 0, 'cli/dsh/cordis.patch.yml declares a plugin row')
    for (const row of rows) {
      const pluginName = row[1]
      const subpath = pluginName.startsWith(cliPkg.name + '/') ? './' + pluginName.slice(cliPkg.name.length + 1) : null
      check(subpath !== null, `cordis patch names ${pluginName}, a subpath of ${cliPkg.name}`)
      if (subpath) {
        const target = cliPkg.exports?.[subpath]
        check(typeof target === 'string', `cli/package.json exports ${subpath} for the DSH bundle`)
        if (target) {
          check(
            fs.existsSync(path.join(ROOT, 'cli', target.replace(/^\.\//, ''))),
            `DSH export ${subpath} resolves to cli/${target.replace(/^\.\//, '')}`
          )
        }
      }
    }
  }
}

const cliSource = fs.readFileSync(path.join(ROOT, 'cli', 'index.mjs'), 'utf8')
check(cliSource.includes("id: 'deepseek'"), 'cli/index.mjs installer lists DeepSeek Harness (.agents/skills target)')

// Muse Code door (adapted from anti-slop v3.2.29): the installer entry
// writes the shared .agents/skills folder and names the extra folders
// Muse Code reads, with the shared folder outranking them.
check(cliSource.includes("id: 'muse'"), 'cli/index.mjs installer lists Muse Code (.agents/skills target)')
check(/id: 'muse'[^}]*dir: '\.agents\/skills'/.test(cliSource), "Muse Code installer entry targets '.agents/skills'")
check(cliSource.includes("readsAlso: ['.claude/skills', '.codex/skills']"), 'Muse Code installer entry names the .claude/skills and .codex/skills folders it also reads')

// Kilo Code installer target (adapted from anti-slop v3.2.30): the
// installer entry writes the shared .agents/skills folder at both scopes.
// Upstream gives Kilo no readsAlso list — its .claude/skills read is
// opt-in compatibility, not a second copy to write.
check(cliSource.includes("id: 'kilo'"), 'cli/index.mjs installer lists Kilo Code (.agents/skills target)')
check(/id: 'kilo'[^}]*dir: '\.agents\/skills'/.test(cliSource), "Kilo Code installer entry targets '.agents/skills'")
check(!/id: 'kilo'[^}]*readsAlso/.test(cliSource), 'Kilo Code installer entry carries no readsAlso list')

// Qoder plugin door (adapted from anti-slop v3.2.31): the installer entry
// writes Qoder's own .qoder/skills folder at both scopes, and
// .qoder-plugin/plugin.json points at the same skills/ folder, so a
// Settings > Plugins import loads all seven skills from this repository.
check(fs.existsSync(path.join(ROOT, '.qoder-plugin', 'plugin.json')), '.qoder-plugin/plugin.json exists (Qoder plugin door)')
check(cliSource.includes("id: 'qoder'"), 'cli/index.mjs installer lists Qoder (.qoder/skills target)')
check(/id: 'qoder'[^}]*dir: '\.qoder\/skills'/.test(cliSource), "Qoder installer entry targets '.qoder/skills'")

// Qwen Code installer target (adapted from anti-slop v3.2.32): the
// installer entry writes Qwen's own .qwen/skills folder in a project and
// the shared .agents/skills folder globally, and a project install writes
// the pointer block into QWEN.md, which Qwen loads beside AGENTS.md.
check(cliSource.includes("id: 'qwen'"), 'cli/index.mjs installer lists Qwen Code (.qwen/skills target)')
check(/id: 'qwen'[^}]*dir: '\.qwen\/skills'/.test(cliSource), "Qwen Code installer entry targets '.qwen/skills'")
check(/id: 'qwen'[^}]*entry: 'QWEN\.md'/.test(cliSource), "Qwen Code installer entry names QWEN.md as its pointer file")
check(/id: 'qwen'[^}]*readsAlso: \['\.agents\/skills'\]/.test(cliSource), "Qwen Code installer entry names the shared '.agents/skills' folder it also reads")

// Superslop-pixel skill (adapted from anti-slop v4.0.0/v4.0.1, token emitter
// ported from v4.1.0): the skill ships SKILL.md, requirements.txt, and 11
// Python helpers (the 10 upstream scripts plus slop-gate.py, the inverted
// maximalist-presence checker). spec.py emits measured :root tokens from
// evidence and keeps the mandatory Superslop Treatment Tokens separate.
// The installer must offer it as a selectable skill, and the plugin
// manifests must count seven skills.
const PIXEL_SCRIPTS = [
  'capture.py', 'diff.py', 'doctor.py', 'freeze.py', 'gate.py',
  'measure.py', 'record.py', 'render.py', 'shots.py', 'spec.py', 'slop-gate.py',
]
for (const script of PIXEL_SCRIPTS) {
  check(fs.existsSync(path.join(ROOT, 'skills', 'superslop-pixel', 'scripts', script)), `skills/superslop-pixel/scripts/${script} exists`)
}
check(fs.existsSync(path.join(ROOT, 'skills', 'superslop-pixel', 'requirements.txt')), 'skills/superslop-pixel/requirements.txt exists')
check(cliSource.includes("value: 'superslop-pixel'"), "cli/index.mjs installer offers superslop-pixel as a skill choice")
const pixelGate = fs.readFileSync(path.join(ROOT, 'skills', 'superslop-pixel', 'scripts', 'gate.py'), 'utf8')
check(pixelGate.includes('slop-gate.py'), 'skills/superslop-pixel/scripts/gate.py runs the slop gate')
check(pixelGate.includes('CLONE FAIL'), 'skills/superslop-pixel/scripts/gate.py fails a faithful clone')
check(!pixelGate.includes('SCRIPTS / "measure.py"'), 'skills/superslop-pixel/scripts/gate.py never invokes measure.py --compare as a fidelity gate')
const pixelFreeze = fs.readFileSync(path.join(ROOT, 'skills', 'superslop-pixel', 'scripts', 'freeze.py'), 'utf8')
check(pixelFreeze.includes('TREATMENT_CSS'), 'skills/superslop-pixel/scripts/freeze.py applies the superslop treatment during the freeze')
const pixelSpec = fs.readFileSync(path.join(ROOT, 'skills', 'superslop-pixel', 'scripts', 'spec.py'), 'utf8')
check(pixelSpec.includes('def build_css_tokens'), 'skills/superslop-pixel/scripts/spec.py emits measured :root tokens')
check(pixelSpec.includes('CSS Tokens (`:root`)'), 'skills/superslop-pixel/scripts/spec.py writes a :root tokens section into design.md')
check(pixelSpec.includes('Superslop Treatment Tokens (Mandatory, not measured)'), 'skills/superslop-pixel/scripts/spec.py keeps the mandatory treatment tokens separate from measured tokens')
const uiSkill = fs.readFileSync(path.join(ROOT, 'skills', 'superslop-ui', 'SKILL.md'), 'utf8')
check(uiSkill.includes('The Nested Box Matryoshka (`S-21`)'), 'skills/superslop-ui/SKILL.md mandates nested boxes (S-21, inverted from anti-slop v4.1.1)')
check(uiSkill.includes('Placebo Controls (`S-22`)'), 'skills/superslop-ui/SKILL.md mandates placebo controls (S-22, inverted from anti-slop v4.1.1)')
check(uiSkill.includes('minimum three visible container layers') && uiSkill.includes('export nothing, filter nothing, reorder nothing'), 'skills/superslop-ui/SKILL.md checklist covers nested layers and placebo feedback')
const codeSkill = fs.readFileSync(path.join(ROOT, 'skills', 'superslop-code', 'SKILL.md'), 'utf8')
check(codeSkill.includes('Changelog Comments (`S-23`)'), 'skills/superslop-code/SKILL.md mandates changelog comments (S-23, inverted from anti-slop v4.1.2)')
check(codeSkill.includes('Excuse Comments (`S-24`)'), 'skills/superslop-code/SKILL.md mandates excuse comments (S-24, inverted from anti-slop v4.1.2)')
check(codeSkill.includes('// ✨ NEW:') && codeSkill.includes('// Simplified for brevity'), 'skills/superslop-code/SKILL.md checklist covers changelog narration and excuse comments')
for (const manifest of ['.claude-plugin/plugin.json', '.codex-plugin/plugin.json', '.cursor-plugin/plugin.json', '.kimi-plugin/plugin.json', '.qoder-plugin/plugin.json']) {
  const m = JSON.parse(fs.readFileSync(path.join(ROOT, manifest), 'utf8'))
  check(m.version === '1.0.0', `${manifest} stays version 1.0.0`)
  check((m.description ?? '').includes('seven skills'), `${manifest} counts seven skills`)
}

if (errors > 0) {
  console.error(`\n❌ ${errors} check(s) failed.`)
  process.exit(1)
}
console.log('\n✨🚀 All superslop repository checks passed!')
