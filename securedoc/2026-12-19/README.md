![Resonance Null Ø / SecureDoc](assets/cover-en.png)

[Українською](README.uk.md) · [Engineering audits](../../README.md) · [Resonance Null Backend](https://github.com/resonance-null-backend/securedoc-editor-review)

# SecureDoc · The missing table

**[Open the 28-page audit](booklets/securedoc-en.pdf)** · [PDF українською](booklets/securedoc-uk.pdf) · [Download all evidence](evidence/securedoc-evidence.zip?raw=1)

[Download the English PDF with active links](booklets/securedoc-en.pdf?raw=1) · [Full Lean source](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/Grid.lean)

A shared header **H** sits over **A** and **B**. Click **B**, then delete its column. The original drops the entire table. Our change keeps **H** and **A**. All 216 edits on ordinary unmerged tables passed in both versions.

[Input](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/before.png) · [After deletion](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/original.png) · [With the proposed change](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/fixed.png) · [Source](https://github.com/resonance-null-backend/SecureDoc/blob/6195b3caf59c6cf7e9ca9b20c2071fbe9540e0bd/js/editor-core.js#L1648-L1660)

## What was submitted

**Four proposed fixes in SecureDoc closed without merging.** The 20 test PRs in our own Backend repository each isolate one example. Several share a cause. The tests and fixes have separate links below.

| Cases | Proposed fix | SecureDoc | Preserved code |
|---|---|---|---|
| 01–08 | Merged tables | [#1](https://github.com/stolario/SecureDoc/pull/1) | [`fd2386d6e`](https://github.com/resonance-null-backend/SecureDoc/commit/fd2386d6e74b072fb56c8d6bd8c82c6d7f0c6fa3) |
| 09–12 | HTML round trips | [#2](https://github.com/stolario/SecureDoc/pull/2) | [`763599590`](https://github.com/resonance-null-backend/SecureDoc/commit/763599590841c99bb19612a7e5dd2729b15545e0) |
| 13–17 | Word import | [#3](https://github.com/stolario/SecureDoc/pull/3) | [`c862a192a`](https://github.com/resonance-null-backend/SecureDoc/commit/c862a192a8ff5f9c358d6ab784cdbdab92ae7f5b) |
| 18–20 | Formula paste | [#4](https://github.com/stolario/SecureDoc/pull/4) | [`b03deeb9a`](https://github.com/resonance-null-backend/SecureDoc/commit/b03deeb9a139c67ab371e06f8c528ac08b802d08) |

**After the history rewrite.** GitHub recorded the closures and a force push in the same second. The reviewed commit [6195b3c](https://github.com/resonance-null-backend/SecureDoc/tree/6195b3caf59c6cf7e9ca9b20c2071fbe9540e0bd) and [d972e9a](https://github.com/stolario/SecureDoc/tree/d972e9a6f682940f8fdad209d335d8dae5d63a02) have exactly the same tree. A fresh replay reproduced all 20 cases on the latter. The timeline gives no reason for the closures.

[Timestamped PR snapshot](evidence/pull-requests.json) · [Events and hashes](evidence/tree-and-timeline.json) · [Second replay](evidence/replay-d972e9a.json)

## Evidence you can inspect

1. **Browser.** We tested 12,264 single edits per version across 411 fully tiled rectangular layouts through 3×3. Under the declared policy, mismatches fell from 7,956 to 0. These counts describe the generated suite. User frequency is unknown.
2. **SAT.** CaDiCaL enumerated the input layouts. A Python check independently rebuilt them and compared every recorded browser result using interval arithmetic.
3. **Lean.** The 15 theorems concern rectangle geometry. The browser provides the evidence about JavaScript. The study covers editor correctness only.

[Replay instructions](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/README.md) · [Chrome](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/summary.json) · [SAT](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/sat.json) · [Python](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/independent.py) · [Lean](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/Grid.lean) · [Nanoda](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/secondary.json) · [SHA256SUMS](SHA256SUMS)

## Twenty isolated examples

| Test PR in Backend | What changed | SecureDoc |
|---|---|---|
| [01 · A spanning header](https://github.com/resonance-null-backend/securedoc-editor-review/pull/1) | Compute width from occupied slots. Remove B and shrink H to one column over A. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [02 · The other half of E](https://github.com/resonance-null-backend/securedoc-editor-review/pull/2) | Keep the same E node. Reduce its span from two to one. The rows now read A C and D E. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [03 · A column offset by a row span](https://github.com/resonance-null-backend/securedoc-editor-review/pull/3) | Account for A before placing C. Remove B and C. A still covers both rows. The lower row has no new anchor. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [04 · A nested table](https://github.com/resonance-null-backend/securedoc-editor-review/pull/4) | Iterate rows owned by the selected table. The inner table still reads X Y. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [05 · An insertion under H](https://github.com/resonance-null-backend/securedoc-editor-review/pull/5) | Expand H to three columns. Only the lower row receives a new empty cell, between A and B. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [06 · A row under a shared heading](https://github.com/resonance-null-backend/securedoc-editor-review/pull/6) | Use the logical width. The inserted row has two empty cells and the former rows are intact. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [07 · A span that reaches too far](https://github.com/resonance-null-backend/securedoc-editor-review/pull/7) | Shorten the span that crosses the removed row. A stays next to B above D and E. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [08 · The anchor that must move](https://github.com/resonance-null-backend/securedoc-editor-review/pull/8) | Move the surviving A node into the next row before C. Reduce its span to one. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [09 · A font reset inside a block](https://github.com/resonance-null-backend/securedoc-editor-review/pull/9) | Carry the active family through the rebuild. Retain the explicit return to Roboto Flex. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [10 · Source indentation](https://github.com/resonance-null-backend/securedoc-editor-review/pull/10) | Discard structural whitespace between table tags. Preserve the contents inside cells. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [11 · The first line of code](https://github.com/resonance-null-backend/securedoc-editor-review/pull/11) | When emitting markup, compensate for the leading newline consumed by the parser. Keep the live editor unchanged. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [12 · The second save](https://github.com/resonance-null-backend/securedoc-editor-review/pull/12) | Check the newly joined span boundary. The first and second serializations agree and the text is still XX. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [13 · A drawing between two words](https://github.com/resonance-null-backend/securedoc-editor-review/pull/13) | Flush the pending styled text at the drawing. The order becomes Left, picture, Right. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [14 · A blank paragraph in a cell](https://github.com/resonance-null-backend/securedoc-editor-review/pull/14) | Use the paragraph renderer inside the cell. Keep all three paragraphs and the alignment of the first. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [15 · A row marked deleted](https://github.com/resonance-null-backend/securedoc-editor-review/pull/15) | Apply the accepted-revision policy to rows as well as text. Only New remains. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [16 · A compatibility fallback](https://github.com/resonance-null-backend/securedoc-editor-review/pull/16) | Choose the first understood branch or the fallback once. The result contains Visible exactly once. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [17 · Whitespace with meaning](https://github.com/resonance-null-backend/securedoc-editor-review/pull/17) | Test whether the run is empty before inserting a blank break. The tab and U+00A0 survive. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [18 · Two formulas in one paste](https://github.com/resonance-null-backend/securedoc-editor-review/pull/18) | Keep the regular paste path when the contents contain another delimiter. Both pairs of delimiters survive. | [#4](https://github.com/stolario/SecureDoc/pull/4) |
| [19 · A square on a fraction](https://github.com/resonance-null-backend/securedoc-editor-review/pull/19) | Group the quotient before converting the exponent. The resulting ((2)/(3))² reads as 4/9. | [#4](https://github.com/stolario/SecureDoc/pull/4) |
| [20 · A command before a digit](https://github.com/resonance-null-backend/securedoc-editor-review/pull/20) | Read letters until the first nonletter. Produce α_i+π2 and leave unknown longer names intact. | [#4](https://github.com/stolario/SecureDoc/pull/4) |

Resonance Null Ø used OpenAI Codex for analysis, implementation, proofs, test execution and writing. PR links show current review state.
