# ExamNavigationItem

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


One preloaded exam in the sidebar: monogram, name, then role and available count.

- Size: min-height 56px, padding 10px 8px, radius 6px, monogram 32px radius 8px, gap 10px. Title 14/20, second line 12/16.
- States: default, hover, pressed, current, focus-visible, current+focus, unavailable. Current uses fill, weight 600 and `aria-current="page"`; no chevron or permanent outline.
- Long labels wrap and the row grows; never truncate role or count.
- A native button; activating it updates breadcrumb, header, count and list together.

Preview: `components/ExamNavigationItem/preview.html`.
