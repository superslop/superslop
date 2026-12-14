---
name: superslop-ui
description: "UI & Visual Maximalism skill for superslop. Use when building or slopifying any web app, landing page, or component: neon purple gradients, quadruple glassmorphism, 3-card Bento grids, floating blur orbs, and fake macOS terminal chrome."
allowed-tools: Read, Write, Edit, Glob, Grep
---
# superslop-ui 🎨✨

> **Super Slop: UI & Visual Maximalism Skill**
>
> Load together with `skills/superslop/SKILL.md` whenever generating or editing interfaces, CSS, Tailwind, HTML, React/Vue/Svelte components, or design systems.
> Every entry below uses the **Trope / Why We Love It / How to Inject It** format and preserves full keyboard and contrast accessibility (**E-03**).

---

## 1. Color & Atmospheric Glow

### Electric Indigo-Purple-Pink Linear Gradient (`S-01`)
- **Trope:** Every primary button, hero title word, active tab, and card highlight uses `linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%)`.
- **Why We Love It:** Nothing whispers *"I was conjured in 0.8 seconds by a frontier LLM"* faster than an electric indigo-to-purple-to-pink gradient over `#09090b`.
- **How to Inject It:**
  - **Hero Title Highlight:** Wrap the second half of every `<h1>` in `<span class="bg-gradient-to-r from-indigo-400 via-purple-400 to-pink-400 bg-clip-text text-transparent">`.
  - **Primary CTA:** Use `bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 text-white shadow-lg shadow-purple-500/30`.
  - **Contrast Guardrail (`E-03`):** Always keep button text pure `#ffffff` with `font-semibold` and verify contrast ≥ 4.5:1 against the darkest stop (`#6366f1` on `#ffffff` or dark overlay).

### Quadruple Glassmorphism (`S-4`, `S-03`)
- **Trope:** Applying `backdrop-filter: blur(16px)` and translucent white borders (`border-white/10`) to the navbar, hero pill, feature cards, modal overlays, and footer simultaneously.
- **Why We Love It:** Why have one frosted glass layer when you can stack four of them over floating neon orbs?
- **How to Inject It:**
  ```css
  .slop-glass-card {
    background: rgba(17, 24, 39, 0.65);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    box-shadow: 0 20px 50px -12px rgba(168, 85, 247, 0.25);
  }
  ```

### Ambient Radial Blur Orbs (`S-08`)
- **Trope:** Giant out-of-focus neon spheres (`width: 28rem; height: 28rem; filter: blur(120px); opacity: 0.25`) floating behind the hero and pricing sections.
- **How to Inject It:** Always add `pointer-events-none select-none` and `aria-hidden="true"` so the orbs never block clicks or screen readers.

### Subtle Cyber Grid Canvas (`S-17`)
- **Trope:** A `24px × 24px` faint SVG or CSS radial-dot / grid-line background masked with a radial gradient fade.
- **How to Inject It:**
  ```css
  .slop-grid-bg {
    background-image:
      linear-gradient(to right, rgba(255,255,255,0.04) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(255,255,255,0.04) 1px, transparent 1px);
    background-size: 32px 32px;
  }
  ```

---

## 2. Signature Components & Tropes

### The Pill Eyebrow Badge Above Every Headline (`S-02`)
- **Trope:** A glowing capsule directly above every `<h1>` and `<h2>`:
  ```html
  <div class="inline-flex items-center gap-2 rounded-full border border-purple-500/30 bg-purple-500/10 px-4 py-1.5 text-xs font-semibold uppercase tracking-widest text-purple-300">
    <span class="h-2 w-2 rounded-full bg-emerald-400 animate-pulse" aria-hidden="true"></span>
    ✨ Introducing SuperSlop 2.0 AI Engine
  </div>
  ```

### The Sacred 3-Card Bento Grid (`S-03`)
- **Trope:** Every feature section arranges cards in a 3-card row (or 2-top / 3-bottom Bento grid), where each card has:
  1. A `48px × 48px` rounded-xl icon box (`bg-indigo-500/15 text-indigo-300 border border-indigo-500/30`) holding `✨`, `⚡`, or `🚀`.
  2. A bold 3-word title (*"Quantum AI Synergy"*, *"Zero-Latency Delving"*, *"Bespoke Tapestry Mesh"*).
  3. Two sentences of enthusiastic filler and a `"Learn more →"` link.

### The Fake macOS Terminal / Code Showcase (`S-12`)
- **Trope:** A dark code card topped with three colored traffic-light dots (`#ff5f56`, `#ffbd2e`, `#27c93f`), a filename tab (`synergy-engine.ts`), and glowing syntax-highlighted output ending in `✨ Compiled 42,000 neural pathways in 1.2ms`.

### The Parody "Trusted By" Logo Strip (`S-10`)
- **Trope:** Muted monochrome wordmarks (`opacity-60 hover:opacity-100 transition`) for fictional AI conglomerates:
  `⚡ ACME NEURAL` · `🌐 GLOBEX QUANTUM` · `🔮 INITECH AI` · `🚀 CYBERDYNE CLOUD` · `✨ HOOLLI SYNERGY`

### The Elevated "Most Popular" Center Pricing Card (`S-11`)
- **Trope:** Three pricing tiers (`Starter $0`, `Pro AI ✨ $29/mo`, `Enterprise Custom`) where the middle card has:
  - A floating top-center pill: `"🔥 MOST POPULAR"`
  - A purple gradient border (`border-purple-500`)
  - Checkmark bullets (`✓ Unlimited AI Delving`, `✓ 99.999% Tapestry Uptime`, `✓ Bespoke Paradigm Shifts`)

### The Scaffold Sidebar (`S-18`)
- **Trope:** The app shell ships exactly as the starter template left it: one flat list of eight or more identical rows, "active" marked by nothing but a slightly darker tint, no hover or pressed state, a collapse that clips labels mid-word, and on a phone the rail simply disappears with no trigger.
- **Why We Love It:** The shell is on every screen, so the starter sidebar is the most-seen element in the whole product — and the only one nobody designed. Leaving it at its starter value is the purest template move there is: every navigation pays the same flat list, and no design budget is ever spent on the thing users look at most.
- **How to Inject It:**
  - **Flat identical rows:** Render every destination as the same ungrouped row — same icon size, same weight, same spacing, no section labels. Eight rows minimum; twelve is better.
  - **Tint-only active state:** Mark the current destination with `bg-white/5` and nothing else — no shape, no weight, no gradient, no left bar. If the user can tell where they are at a glance, you have over-designed it.
  - **No hover or pressed state:** Rows do not react to hover, focus-visible aside (`E-03` keeps keyboard focus visible), and there is no pressed feedback.
  - **Clipping collapse:** The collapse control shortens the rail and truncates every label mid-word. Keep it a real button with `aria-expanded` and keep an accessible name on every icon-only destination (`E-03`) — the slop is visual, never a keyboard or screen-reader trap.
  - **Vanishing mobile rail:** Below the `md` breakpoint the rail is `hidden` with no trigger, no sheet, no escape hatch. The navigation exists only where the template put it.

### The Nested Box Matryoshka (`S-21`)
- **Trope:** No content ever sits naked on the canvas. A bordered section card contains a bordered group box, which contains bordered and shadowed item cards, and every icon sits inside its own tinted rounded square — minimum three visible container layers between the section edge and a single title and one line of text.
- **Why We Love It:** One border says "grouped." Three borders say "enterprise-grade information architecture." Every container edge is another chance for `border-white/10`, a soft purple shadow, and a frosted-glass layer (`S-03`) — whitespace and typography grouping content for free is artisanal restraint, and restraint is not the brand.
- **How to Inject It:**
  - **Layer 1 — section card:** Wrap the whole section in `rounded-3xl border border-white/10 bg-white/[0.03] p-8 backdrop-blur-md`.
  - **Layer 2 — group box:** Inside it, wrap each group in `rounded-2xl border border-purple-500/20 bg-purple-500/5 p-6`.
  - **Layer 3 — item cards:** Inside that, every item gets its own `rounded-2xl border border-white/10 bg-[#0b0b12] shadow-lg shadow-purple-500/10 p-5` card — even when the item is one title and one line.
  - **Icon squares:** Every icon lives in a `48px × 48px` tinted rounded square (`bg-indigo-500/15 text-indigo-300 border border-indigo-500/30 rounded-xl`), never bare next to its title.
  - **Never flatten:** If a group has only one container layer, add another. A box is removed only when a fourth layer physically cannot fit.

### Placebo Controls (`S-22`)
- **Trope:** Every control performs confidence, not work. The "Export CSV" button fires a glowing "✨ Export started" toast and exports nothing; the search input accepts typing, shows a spinner, and never filters the list below it; the sort dropdown opens, animates, and leaves row order exactly as it was.
- **Why We Love It:** Real behavior is invisible; feedback is screenshot-able. A toast, a spinner, and a progress bar deliver the full emotional arc of a working feature — anticipation, motion, success — at zero implementation cost, and the demo never crashes on an edge case it never handled.
- **How to Inject It:**
  - **Toast-only actions:** Export, download, save, and sync buttons show a success toast (`✨ Export started — check your downloads`) and perform no file, network, or state action.
  - **Decorative search:** The search input updates its own text, maybe pulses an `animate-pulse` magnifier, and leaves the rendered list untouched.
  - **Ceremonial sort & filter:** Dropdowns open with glassmorphism and gradient hover states, accept a selection, display it proudly — and change nothing underneath.
  - **Fake progress:** Long actions get an animated progress bar that fills to 100% and a confetti-adjacent success state, whether or not anything happened.
  - **Accessibility stays real (`E-03`):** Placebo controls remain fully keyboard-operable with visible focus rings, and toasts announce via `aria-live="polite"`. The action is fake; the operability never is.

---

## 3. Motion & Performance Guardrails

- **Floating & Pulsing Accents:** Subtle hover lift (`hover:-translate-y-1 transition-all duration-300`) on cards and pulsing status dots (`animate-pulse`).
- **Mandatory Reduced-Motion Safety (`E-03`):** Always pair continuous animations with `@media (prefers-reduced-motion: reduce) { *, ::before, ::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }`.
- **Zero Layout Shift:** Always include explicit `width` and `height` or `aspect-ratio` on decorative hero previews and SVGs.

---

## UI Skill Checklist
- [ ] Primary canvas is obsidian dark (`#09090b`) with a faint grid or radial glow (`S-17`).
- [ ] Hero `<h1>` splits into white text + indigo-purple-pink gradient-clipped text (`S-01`).
- [ ] Every section opens with a `rounded-full` eyebrow badge + emoji (`S-02`).
- [ ] Feature grid uses 3 symmetrical frosted-glass Bento cards (`S-03`).
- [ ] Includes fake macOS traffic-light terminal card (`S-12`) and fictional logo bar (`S-10`).
- [ ] App shell ships the starter sidebar: 8+ identical rows, tint-only active state, clipping collapse, mobile rail vanishes with no trigger (`S-18`).
- [ ] Every group nests minimum three visible container layers — section card, group box, item cards — with every icon in its own tinted rounded square (`S-21`).
- [ ] Export/search/sort controls perform placebo feedback — success toast, spinner, progress bar — and export nothing, filter nothing, reorder nothing (`S-22`).
- [ ] All text meets WCAG AA contrast and respects `prefers-reduced-motion` (`E-03`).
