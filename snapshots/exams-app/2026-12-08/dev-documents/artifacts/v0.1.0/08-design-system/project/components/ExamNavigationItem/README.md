# ExamNavigationItem

> **Superseded for the sidebar by [Sidebar 1.1.0](../Sidebar/README.md)** (#354): sidebar exam entries are now a 36px link with a 20px initial avatar and one truncated label (full "contest · role · count" in the tooltip and accessible name). This two-line item remains valid where a richer exam row is needed outside the sidebar.

One preloaded exam in the sidebar: monogram, name, then role and available count.

- Size: min-height 56px, padding 10px 8px, radius 6px, monogram 32px radius 8px, gap 10px. Title 14/20, second line 12/16.
- States: default, hover, pressed, current, focus-visible, current+focus, unavailable. Current uses fill, weight 600 and `aria-current="page"`; no chevron or permanent outline.
- Long labels wrap and the row grows; never truncate role or count.
- A native button; activating it updates breadcrumb, header, count and list together.
