# Paper palette study

**Draft for comparison.** This opt-in study uses warm neutrals for the reading surface and a cobalt accent for actions, focus and draft selections. Result colors retain distinct text and icon meanings. The current Prumo tokens remain the default.

Load [palette-paper.css](palette-paper.css) after `tokens.css`. On each theme root use `class="ds" data-theme="light" data-palette="paper"` or set `data-theme="dark"`. Add the stylesheet and attributes only to the specimen you want to compare.

Use `canvas` for navigation and `surface` for reading. Apply `accent` to links and focus, and `on-accent` to filled actions. Pair every result color with text and an icon. Reserve `control-border` for interactive boundaries and `line` for decorative dividers.

## Contrast samples

The ratios below use the WCAG relative luminance formula on the written sRGB values. Both themes pass all 56 measured pairs. The minimum is 5.16:1 for text and 3.28:1 for the control boundary against dark accent-soft. The results cover token values. Browser rendering, compositions, assistive technology and owner approval remain open.

| Foreground | Background | Minimum | Light | Dark |
| --- | --- | ---: | ---: | ---: |
| `ink` | `canvas` | 4.5:1 | 13.73:1 | 15.78:1 |
| `ink` | `surface` | 4.5:1 | 14.73:1 | 14.17:1 |
| `ink` | `hover` | 4.5:1 | 12.47:1 | 12.29:1 |
| `ink` | `selected` | 4.5:1 | 11.37:1 | 10.62:1 |
| `ink` | `accent-soft` | 4.5:1 | 12.82:1 | 10.46:1 |
| `muted` | `canvas` | 4.5:1 | 6.23:1 | 9.02:1 |
| `muted` | `surface` | 4.5:1 | 6.68:1 | 8.10:1 |
| `muted` | `hover` | 4.5:1 | 5.66:1 | 7.03:1 |
| `muted` | `selected` | 4.5:1 | 5.16:1 | 6.07:1 |
| `muted` | `accent-soft` | 4.5:1 | 5.82:1 | 5.98:1 |
| `accent` | `canvas` | 4.5:1 | 7.03:1 | 9.35:1 |
| `accent` | `surface` | 4.5:1 | 7.54:1 | 8.40:1 |
| `accent` | `hover` | 4.5:1 | 6.39:1 | 7.29:1 |
| `accent` | `selected` | 4.5:1 | 5.82:1 | 6.30:1 |
| `accent` | `accent-soft` | 4.5:1 | 6.57:1 | 6.20:1 |
| `on-accent` | `accent` | 4.5:1 | 7.67:1 | 8.02:1 |
| `on-accent` | `accent-hover` | 4.5:1 | 10.06:1 | 9.82:1 |
| `correct` | `correct-soft` | 4.5:1 | 6.46:1 | 6.99:1 |
| `incorrect` | `incorrect-soft` | 4.5:1 | 6.25:1 | 6.80:1 |
| `warning` | `warning-soft` | 4.5:1 | 6.09:1 | 7.49:1 |
| `on-correct` | `correct` | 4.5:1 | 7.49:1 | 7.90:1 |
| `on-incorrect` | `incorrect` | 4.5:1 | 7.31:1 | 7.50:1 |
| `tip-ink` | `tip-fill` | 4.5:1 | 14.73:1 | 14.17:1 |
| `control-border` | `canvas` | 3.0:1 | 4.43:1 | 4.95:1 |
| `control-border` | `surface` | 3.0:1 | 4.75:1 | 4.44:1 |
| `control-border` | `hover` | 3.0:1 | 4.02:1 | 3.85:1 |
| `control-border` | `selected` | 3.0:1 | 3.67:1 | 3.33:1 |
| `control-border` | `accent-soft` | 3.0:1 | 4.14:1 | 3.28:1 |
