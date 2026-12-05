# Orunmila correctness audit

[English PDF](booklets/orunmila-audit-live-en.pdf) · [Український PDF](booklets/orunmila-audit-live-uk.pdf) · [Download evidence ZIP](https://raw.githubusercontent.com/resonance-null-backend/audits/main/orunmila/2026-12-05/evidence/orunmila-review-04-ten-prs.zip)

[Українською](README.uk.md) · [All audits](../../README.md)

Ten correctness findings across capture, storage, replay and reporting in [Orunmila 1.1.1](https://github.com/RevSheggs/orunmila/tree/d602bdc612aa4203d07b80ee2cbab5fb338b5ed7). Ten independent fixes were submitted from Resonance Null Backend.

**GitHub snapshot, 2026-12-05T13:49:20.848887+00:00** — 10 open PRs, 0 merged. All ten upstream CI runs report `action_required`. Their exact head SHAs and workflow URLs are recorded in the [live snapshot](evidence/live-pull-requests.json).

## Findings and upstream submissions

| ID | Finding | PR | Head | CI |
| --- | --- | --- | --- | --- |
| F01 | A recreated directory loses live capture | [#30](https://github.com/RevSheggs/orunmila/pull/30) | [`4c7c724acdb7`](https://github.com/resonance-null-backend/orunmila/commit/4c7c724acdb7314b8b261a1fea7cab83e95c314e) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525073904) |
| F02 | Pruning deletes retained-session evidence | [#31](https://github.com/RevSheggs/orunmila/pull/31) | [`56ef2fecbdaa`](https://github.com/resonance-null-backend/orunmila/commit/56ef2fecbdaaa190930c9ba0046218ccc9871839) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525076823) |
| F03 | Trail omits a valid continued log | [#23](https://github.com/RevSheggs/orunmila/pull/23) | [`1820af4e4893`](https://github.com/resonance-null-backend/orunmila/commit/1820af4e489333be49d536cbfc71e8cf431f64d7) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525053483) |
| F04 | A shared basename erases a full path | [#27](https://github.com/RevSheggs/orunmila/pull/27) | [`9bdc746db8bc`](https://github.com/resonance-null-backend/orunmila/commit/9bdc746db8bccf5e5441e2e5fe4ec41eb18ff156) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525064543) |
| F05 | PR identity and delivery evidence | [#28](https://github.com/RevSheggs/orunmila/pull/28) | [`ce504f4d1a67`](https://github.com/resonance-null-backend/orunmila/commit/ce504f4d1a679c739f6495440f2405549ec9a4f6) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525067000) |
| F06 | CI identity and freshness | [#29](https://github.com/RevSheggs/orunmila/pull/29) | [`98da711d2124`](https://github.com/resonance-null-backend/orunmila/commit/98da711d212428c1aedc2a40b8bd5c4bfd05a587) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525070937) |
| F07 | A read masks a failed file change | [#26](https://github.com/RevSheggs/orunmila/pull/26) | [`dad8a3c82180`](https://github.com/resonance-null-backend/orunmila/commit/dad8a3c82180aeb6b6ded39c4cad5ba336ede1bb) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525062804) |
| F08 | Replay misses the claims block | [#24](https://github.com/RevSheggs/orunmila/pull/24) | [`32d2af91ebe4`](https://github.com/resonance-null-backend/orunmila/commit/32d2af91ebe4fd88d7c522326478305b10a513e6) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525056139) |
| F09 | A torn tail swallows the next record | [#32](https://github.com/RevSheggs/orunmila/pull/32) | [`b95c47a9cd2d`](https://github.com/resonance-null-backend/orunmila/commit/b95c47a9cd2d0e92fb426c02c07ff2ce015e01fb) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525078755) |
| F10 | A future run excuses an earlier claim | [#25](https://github.com/RevSheggs/orunmila/pull/25) | [`06527732f8ec`](https://github.com/resonance-null-backend/orunmila/commit/06527732f8ecc132f6ae7b0f7d483b3777a256e6) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525059181) |

## Local qualification

Each submitted head passed `npm test` and `coverage` with 128/128 suites, `lint`, the accuracy gate and its targeted mutations on Linux with Node 22.23.0. Detection accuracy was 100% on the repository’s labelled fixture suite with Sentinel enabled. Native macOS/Windows and Node 18/20 checks await upstream CI. [Exact local records](evidence/local-verification.json).

F04 uses both `node test/claims.js` for extraction and `node test/conflicts.js` for replay and path normalization. F05/F07 passed 21 combined controls on each of two trial bases, including the earlier PR #22.

## Evidence download

[ZIP review-04](https://raw.githubusercontent.com/resonance-null-backend/audits/main/orunmila/2026-12-05/evidence/orunmila-review-04-ten-prs.zip) · [Checksums](SHA256SUMS) · [PDF sources](source/README.md)

Exact ZIP SHA-256

```text
48379b8b1cd356c7633e85c6cc02bb98f94499d00c98ff1ab803c141f1f0f62c
```

The ZIP contains the ten prepared patches, PR descriptions, Git bundle and proof logs. Its qualification snapshot predates submission. The separate live snapshot above records the submitted PRs.

## Merge coordination

**F03 → F08 → F10 → F07 → F04 → F05 → F06 → F01 → F02 → F09**

All branches share the audited base. All 45 pairs conflict in shared files. The submitting author updates remaining branches after each merge, resolves code and metadata overlaps and repeats the checks on the new SHAs. Earlier PR #22 is tracked separately.

## Historical first edition

[First-edition record](history/first-edition/README.md) preserves the original two PDFs and their checksums. The current live edition is linked first above.

[Resonance Null](https://resonance-null.github.io/) · [resonancenull@proton.me](mailto:resonancenull@proton.me)
