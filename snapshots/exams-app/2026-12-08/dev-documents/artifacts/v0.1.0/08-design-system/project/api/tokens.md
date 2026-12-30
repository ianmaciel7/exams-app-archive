# Tokens

Every token is a CSS custom property defined by `tokens.css`.

## Colors

Themes: `light` (Light), `dark` (Dark).

| Token | Light | Dark | Usage |
|---|---|---|---|
| `--canvas` | `#f7f7f7` | `#0a0a0a` | Navigation and shell background; explanation and code fill. |
| `--surface` | `#fdfdfd` | `#1a1a1a` | Reading surface, drawer content, buttons at rest. |
| `--hover` | `#eeeeee` | `#252525` | Hover fill for rows and ghost controls. |
| `--selected` | `#e2e2e2` | `#2c2c2c` | Current exam row and pressed fill. Pair with weight and aria-current. |
| `--ink` | `#111111` | `#ecece8` | Primary text and icons. |
| `--muted` | `#5f5f5f` | `#a3a3a3` | Secondary text, metadata, eliminated and disabled text. |
| `--line` | `#ebebeb` | `#2e2e2e` | Decorative dividers only; never the sole boundary of a control. |
| `--control-border` | `#808080` | `#777777` | Control boundaries (3:1). |
| `--accent` | `#1D56E8` | `#6E9BFF` | Draft selection, links and focus ring. |
| `--accent-hover` | `#1747C2` | `#8AAEFF` | Primary button hover and pressed. |
| `--on-accent` | `#ffffff` | `#0a0a0a` | Text and icons on accent. |
| `--accent-soft` | `#EBF1FF` | `#15233a` | Draft-selected option row. |
| `--correct` | `#1e7a3c` | `#5ac67a` | Correct result text, icon and letter box. |
| `--correct-soft` | `#e8f6ec` | `#12291a` | Correct row and status fill. |
| `--on-correct` | `#ffffff` | `#06210f` | Letter on a correct fill. |
| `--incorrect` | `#c0262b` | `#ff8083` | Incorrect result and load error. |
| `--incorrect-soft` | `#fdebec` | `#3a1719` | Incorrect row and error fill. |
| `--on-incorrect` | `#ffffff` | `#33080a` | Letter on an incorrect fill. |
| `--warning` | `#8a5200` | `#f19d3b` | Annulled item and missing media. Not a score. |
| `--warning-soft` | `#fef1df` | `#33230c` | Annulled and unavailable status fill. |
| `--backdrop` | `#11111180` | `#000000a6` | Drawer backdrop. |
| `--primary` | `#070707` | `#ffffff` | Primary button and current page. Dark on light, light on dark. |
| `--primary-hover` | `#2e2e2e` | `#ecece8` | Primary button hover and pressed. |
| `--on-primary` | `#ffffff` | `#111111` | Text and icons on primary. |
| `--brand-rule` | `#1d56e8` | `#6e9bff` | Accent plane of the Corte symbol. Decorative. |
| `--tile-orange` | `#ff7c17` | `#ff7c17` | Decorative exam monogram tile. Letter uses tile-ink; never encodes a result. |
| `--tile-blue` | `#2792ff` | `#2792ff` | Decorative exam monogram tile. Letter uses tile-ink; never encodes a result. |
| `--tile-green` | `#13ca71` | `#13ca71` | Decorative exam monogram tile. Letter uses tile-ink; never encodes a result. |
| `--tile-pink` | `#ff52a5` | `#ff52a5` | Decorative exam monogram tile. Letter uses tile-ink; never encodes a result. |
| `--tile-purple` | `#905cff` | `#905cff` | Decorative exam monogram tile. Letter uses tile-ink; never encodes a result. |
| `--tile-yellow` | `#f19d3b` | `#f19d3b` | Decorative exam monogram tile. Letter uses tile-ink; never encodes a result. |
| `--tile-ink` | `#0a0a0a` | `#0a0a0a` | Letter on a tile color. |
| `--tile-red` | `#ff3548` | `#ff3548` | Decorative per-entity color. Never encodes a result. |
| `--tile-teal` | `#0bac9f` | `#0bac9f` | Decorative per-entity color. Never encodes a result. |
| `--swatch-brown` | `#8f643a` | `#8f643a` | Swatch only, no letter on it. Never encodes a result. |
| `--swatch-gray` | `#777777` | `#777777` | Swatch only, no letter on it. Never encodes a result. |

## Text styles

| Class | Family | Size / line height | Weight | Usage |
|---|---|---|---|---|
| `.exam-title` | var(--font-sans) | 26px / 32px | 600 | Exam header h1. |
| `.exam-title-narrow` | var(--font-sans) | 23px / 28px | 600 | h1 when the reading container is below 560px. |
| `.question-title` | var(--font-sans) | 16px / 24px | 600 | Question number h2. |
| `.brand` | var(--font-sans) | 16px / 24px | 600 | Sidebar wordmark. |
| `.statement` | var(--font-sans) | 16px / 26px | 400 | Statement, max 74ch. |
| `.statement-narrow` | var(--font-sans) | 15px / 24px | 400 | Statement on narrow containers. |
| `.option` | var(--font-sans) | 15px / 24px | 400 | Alternative text, max 82ch. |
| `.option-narrow` | var(--font-sans) | 14px / 22px | 400 | Alternative text on narrow containers. |
| `.body` | var(--font-sans) | 14px / 22px | 400 | Explanation, role line, buttons. |
| `.nav-title` | var(--font-sans) | 14px / 20px | 500 | Exam name in the sidebar (600 when current). |
| `.small` | var(--font-sans) | 13px / 20px | 400 | Breadcrumb, classification, table. |
| `.meta` | var(--font-sans) | 12px / 18px | 400 | Question metadata and exam count. |
| `.nav-meta` | var(--font-sans) | 12px / 16px | 400 | Sidebar second line and section label. |
| `.identifier` | var(--font-mono) | 12px / 18px | 400 | Stable question ID. |
| `.code` | var(--font-mono) | 13px / 21px | 400 | Source code blocks. |

## Font families

- `--font-sans`: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif
- `--font-mono`: 'JetBrains Mono', ui-monospace, SFMono-Regular, Consolas, monospace

## Shadows

| Token | Light | Dark | Usage |
|---|---|---|---|
| `--shadow-none` | none | none | Sidebar, reading surface, rows, buttons. |
| `--shadow-drawer` | 8px 0 24px rgba(10,10,10,0.16) | 8px 0 24px rgba(0,0,0,0.6) | Overlay drawer. |
| `--shadow-tooltip` | 0 2px 8px rgba(10,10,10,0.18) | 0 2px 8px rgba(0,0,0,0.6) | Tooltip. |

## Spacing

| Token | Value | Usage |
|---|---|---|
| `--space-2` | `2px` | Between option rows and nav text lines. |
| `--space-4` | `4px` | Between nav items and metadata lines. |
| `--space-6` | `6px` | Pagination gap. |
| `--space-8` | `8px` | Rail gap, list padding, button wrap row gap. |
| `--space-10` | `10px` | Monogram to text; nav item vertical padding. |
| `--space-12` | `12px` | Option columns, workspace inset, panel padding. |
| `--space-16` | `16px` | Statement top margin, topbar padding, action gap. |
| `--space-20` | `20px` | Narrow vertical rhythm; pagination top. |
| `--space-24` | `24px` | Question block and exam header padding. |
| `--space-28` | `28px` | Page top padding. |
| `--space-40` | `40px` | Page bottom padding. |

## Radius

| Token | Value | Usage |
|---|---|---|
| `--radius-control` | `10px` | Controls, rows, option letters, panels. |
| `--radius-monogram` | `11px` | Monograms and symbol tile. |
| `--radius-surface-narrow` | `14px` | Reading surface below 1024px. |
| `--radius-surface` | `18px` | Reading surface. |

## Size

| Token | Value | Usage |
|---|---|---|
| `--sidebar-width` | `280px` | Docked sidebar. Closed = 0, no rail. |
| `--drawer-width` | `min(280px, 85%)` | Overlay below 1024px viewport. |
| `--topbar-height` | `60px` | Topbar and sidebar header minimum. |
| `--page-max` | `1056px` | Page measure, start aligned. |
| `--page-inset` | `clamp(16px, 4cqi, 48px)` | Horizontal page inset. |
| `--measure-statement` | `74ch` | Statement. |
| `--measure-options` | `82ch` | Options, table, explanation. |
| `--row-min` | `44px` | Option row minimum; touch target. |
| `--button-min` | `40px` | Buttons and pagination; 44px on touch. |
| `--rail` | `36px` | Scissors column and toggle target; 44px on touch. |
| `--letter` | `30px` | Option letter box. |
| `--letter-narrow` | `28px` | Option letter box below 560px container. |
| `--monogram` | `32px` | Exam monogram. |
| `--icon-panel` | `22px` | Sidebar toggle glyph, stroke 1.6. |
| `--icon-sm` | `16px` | Scissors and status glyphs. |

## Motion

| Token | Value | Usage |
|---|---|---|
| `--motion-pressed` | `80ms` | Pressed feedback (milestone baseline). |
| `--motion-hover` | `120ms` | Hover, status fade and contextual scissors reveal (milestone baseline). |
| `--motion-select` | `150ms` | Option selection and retry fill (milestone baseline). |
| `--motion-collapse` | `200ms` | Sidebar, drawer and explanation close (milestone baseline). |
| `--motion-expand` | `220ms` | Sidebar, drawer, explanation open and scissors cut (milestone baseline). |
| `--motion-shake` | `280ms` | Finite horizontal shake on incorrect feedback (proposal). |
| `--motion-morph` | `360ms` | Brand and geometric path morphing studies (proposal). |
| `--motion-delay-none` | `0ms` | Immediate functional state commit. |
| `--motion-tooltip-delay` | `400ms` | Tooltip dwell wait; preserved under reduced motion (milestone baseline). |
| `--motion-stagger-fast` | `25ms` | Compact icon/group stagger (proposal). |
| `--motion-stagger-base` | `35ms` | List stagger for playground and future async lists (proposal). |
| `--motion-hold-short` | `180ms` | Hold dwell before return in multi-phase gestures (proposal). |
| `--ease-standard` | `cubic-bezier(0.2, 0, 0, 1)` | Primary CSS deceleration curve (proposal). |
| `--ease-decelerate` | `cubic-bezier(0, 0, 0.2, 1)` | Enter / reveal curve (proposal). |
| `--ease-accelerate` | `cubic-bezier(0.3, 0, 1, 1)` | Exit curve (proposal). |
| `--spring-smooth-stiffness` | `320` | Tier 1 spatial layout spring stiffness (k). |
| `--spring-smooth-damping` | `30` | Tier 1 spatial layout spring damping (c, critically damped). |
| `--spring-smooth-mass` | `1` | Tier 1 spatial layout spring mass (m). |
| `--spring-snappy-stiffness` | `480` | Tier 1/2 control, chevron and scissors spring stiffness (k). |
| `--spring-snappy-damping` | `30` | Tier 1/2 control spring damping (c). |
| `--spring-snappy-mass` | `1` | Tier 1/2 control spring mass (m). |
| `--spring-bouncy-stiffness` | `420` | Tier 2 expressive check/brand spring stiffness (k). |
| `--spring-bouncy-damping` | `22` | Tier 2 expressive spring damping (c, controlled overshoot). |
| `--spring-bouncy-mass` | `1` | Tier 2 expressive spring mass (m). |
| `--spring-gentle-stiffness` | `220` | Soft hover / secondary motion spring stiffness (k). |
| `--spring-gentle-damping` | `26` | Soft hover spring damping (c). |
| `--spring-gentle-mass` | `1` | Soft hover spring mass (m). |
| `--motion-velocity-zero` | `0` | Default initial velocity for non-gesture triggers. |
| `--motion-distance-sm` | `6px` | Small travel distance (tooltip lift, chevron nudge). |
| `--motion-distance-md` | `16px` | Medium travel distance (panel/card entrance). |
| `--motion-scale-press` | `0.975` | Tactile pressed micro-scale on buttons and icon controls. |
| `--motion-scale-pop` | `1.04` | Expressive check/badge settle scale. |
| `--motion-rotate-chevron` | `180deg` | Disclosure chevron rotation. |
| `--motion-rotate-blade-open` | `10deg` | Scissors blade anticipation angle. |
| `--motion-rotate-blade-cut` | `34deg` | Scissors blade cut angle. |
| `--motion-overshoot-functional` | `0%` | Target overshoot budget for Tier 1 functional motion. |
| `--motion-overshoot-expressive` | `12%` | Target overshoot ceiling for Tier 2 expressive motion. |
| `--motion-origin-center` | `50% 50%` | Standard center transform origin. |
| `--motion-origin-pivot` | `12px 12px` | Scissors hinge pivot transform origin. |
