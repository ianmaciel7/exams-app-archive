Changes needed

## Findings

1. **Medium — Closing a menu can pass the next click through to the editor.** `packages/ui/src/menu.tsx:176`, `packages/shell/src/shell/components/TitleMenu.tsx:147,359`. The converted rows lose the guards that MenuItem applies at lines 137–140. Double-clicking the current artifact closes the menu on the first click and leaves the same editor underneath. The next press can activate a control or edit the canvas. The same risk applies when a host handles Open in new tab. Call `swallowFollowUpClicks(event.nativeEvent)` before invoking the supplied onClick and restore `onKeyDown={preventRepeatedActivation}` on MenuLinkItem. Preserve the first click's native default unless the caller cancels it. Test a double-click over an active editor control and a held Enter.
2. **Medium — Sign in has no accessible name on small screens.** `packages/shell/src/components/Account.tsx:79–84`. The only label uses `max-sm:hidden`, leaving an unlabeled icon link. The previous button shared this problem. Add `aria-label={t('signIn')}` to the anchor or use `max-sm:sr-only` on the label.
3. **Low — Usage titles lose their hover underline.** `packages/library-page/src/styles.ts:476–477`. The new selector has specificity (0,2,1), beating the hover rule (0,2,0). Use `a.oa-set-link` for the resting style and adjust `packages/library-page/test/item-link.test.ts:242` to allow it. Check both resting and hovered styles.
4. **Low — Several tests pass with the behavior they claim to guard removed.** `packages/shell/test/navigation-links.test.ts:39–93`. The tab patterns already match the old buttons because an earlier card ItemLink at `ArtifactsPage.tsx:846` satisfies the start of both expressions. Missing share markers give empty slices that pass the negative assertions. The OutLink checks also accept inverted delegation or deleted legacy links. Limit matches to one opening tag, assert each href and marker exists, and exercise plain and modified clicks with host acceptance and refusal. At `packages/ui/test/menu-link.test.ts:20–41`, check the expected classes for each size, variant and tone and verify rendered title and shortcut text. The current test can pass with both omitted.

## Checks run

Read AGENTS.md and reviewed the full supplied diff. Ran `node --import ./scripts/test-env.mjs --test <files>` over the five changed test files and separately over the two input guard files. All seven files passed. Repeated each directly with the same preload for individual counts. **121 passed, 0 failed, 0 skipped** across both groups, counting each case once.

| Test file | Passed |
| --- | ---: |
| packages/library-page/test/item-link.test.ts | 19 |
| packages/shell/test/library-page.test.ts | 39 |
| packages/shell/test/navigation-links.test.ts | 6 |
| packages/shell/test/site-library.test.ts | 28 |
| packages/ui/test/menu-link.test.ts | 2 |
| packages/ui/test/clicks.test.ts | 6 |
| packages/ui/test/keys.test.ts | 21 |

The host URL assertions, ItemLink attribute rendering and simulated context events distinguish the old implementation. The context test assumes keyboard invocation reports button 0. The CSS test detects added declarations only. The modifier matrix exercises the predicate in isolation. The Shell source checks generally distinguish the old markup as a group, with the gaps above. Both new test files import newly added symbols, so running them against the original tree would fail at import before the assertions run. No existing test or check was weakened.

I found no changed persistence or authorization path, new write race, data corruption mechanism or new injection issue in the diff. The click-through risk concerns unintended input to existing controls.

## Not checked

No browser, screen reader, before/after screenshots, live framing host, full build, typecheck, full suite or network checks. I assessed pre-change failures from the diff without reverting files or running a baseline.
