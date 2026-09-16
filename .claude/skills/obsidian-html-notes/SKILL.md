---
name: obsidian-html-notes
description: Use when the user asks to make a note more readable with HTML, or when any note/plugin render needs visual verification via screenshot.
---

# Obsidian HTML notes

Two jobs: (1) build the rare
note section that earns
sanitized HTML, (2) prove it
renders — in the actual vault,
actual theme.

## Obsidian's HTML constraints

- **No markdown inside HTML
  elements.** `[[wikilinks]]`,
  `**bold**`, callouts, and
  backticks do not render
  inside an HTML block — use
  `<strong>`, `<em>`,
  `<code>`, and keep
  wikilinks/callouts in the
  markdown outside.
- **No blank lines inside an
  HTML block** — a blank line
  terminates it. Indent nested
  tags for readability
  instead.
- HTML is sanitized: no
  `<script>`, no event
  handlers. Inline `style=`
  works.
- Separate HTML blocks from
  markdown with blank lines on
  the outside.

## Proven patterns

**Spectrum strip** — an
ordered scale (loud→silent,
low→high):

```html
<div
  style="display: flex; gap: 4px; text-align: center; font-size: 0.85em; margin: 8px 0;">
  <div
    style="flex: 1; padding: 6px 4px; border-radius: 4px; background: #c62828; color: #fff;"><strong>label</strong><br>consequence<br><em>loud</em></div>
  <div
    style="flex: 1; padding: 6px 4px; border-radius: 4px; background: #37474f; color: #fff;"><strong>label</strong><br>consequence<br><em>silent</em></div>
</div>
```

**Badge-coded status table** —
rows with state-at-a-glance:

```html
<table
  style="font-size: 0.9em;">
  <tr>
    <th
      style="text-align: left; white-space: nowrap;">item</th>
    <th
      style="text-align: left;">detail</th>
    <th
      style="text-align: left;">status</th>
  </tr>
  <tr>
    <td
      style="vertical-align: top; white-space: nowrap;"><strong>ID</strong><br><small>context</small></td>
    <td
      style="vertical-align: top;">prose with <code>code</code> and <strong>emphasis</strong></td>
    <td
      style="vertical-align: top;"><span style="background: #2e7d32; color: #fff; padding: 1px 6px; border-radius: 3px; white-space: nowrap;">done</span><br><small>detail line</small></td>
  </tr>
</table>
```

Badge palette that survives
light and dark themes (white
text on saturated mid-dark
fills): green `#2e7d32`
(mechanized/done), orange
`#b26a00` (parked/waiting),
purple `#8e24aa`
(judgment/manual), red
`#c62828` (broken/loud), slate
`#37474f` (inert/silent).

Escape literal angle brackets
in cell text:
`&lt;Button&gt;`.

## The render-check loop

Requires Obsidian running with
the vault open (uses the
`obsidian` CLI — see the
`obsidian-cli` skill for the
full command surface).

```bash
obsidian open file="<note-name>"        # name only, wikilink-style
obsidian dev:screenshot path=<scratchpad>/render.png
```

Then Read the PNG and look at
it. Check:

1. The right tab is focused —
   `open` (with `path=` OR
   `file=`) can fail to take
   focus when another tab is
   pinned. The screenshot
   captures the whole window,
   so confirm the tab title
   before judging; if the
   wrong tab shows, click the
   header directly:
   `obsidian eval code="app.workspace.getLeavesOfType('markdown').find(l => l.view?.file?.basename === '<name>').tabHeaderEl.click()"`
   (`setActiveLeaf` alone was
   NOT enough to raise a tab
   past a pinned neighbor —
   the header click was,
   verified 2026-09-15).
2. HTML blocks actually
   rendered (raw angle-bracket
   soup = a blank line broke
   the block, or a tag never
   closed).
3. Badge/strip colors are
   legible against the current
   theme; if the vault theme
   might flip, check both
   (`obsidian eval` can
   toggle:
   `app.changeTheme('moonstone')`
   /
   `app.changeTheme('obsidian')`
   — restore the original
   after).
4. Long notes: screenshot
   shows only the viewport —
   scroll or check sections
   via
   `obsidian dev:dom selector="..." text`
   if the critical block is
   below the fold.

Iterate edit → screenshot
until clean; only then commit.
Delete scratch PNGs or leave
them in the session scratchpad
— never commit them to the
vault.

## Additional Help

If stuck, check https://obsidian.md/help/html
