# CuriousBenchmarks

**Benchmark validity and comparison integrity**

[Українською](README.uk.md) · [Updated PDF in English](booklets/curiousbenchmarks-merged-en.pdf) · [Оновлений PDF українською](booklets/curiousbenchmarks-merged-uk.pdf)

Audited revision [`0c1a59a`](https://github.com/antomys/CuriousBenchmarks/tree/0c1a59a674a76aa1b99f2582ecdec579aac61bc5) in [antomys/CuriousBenchmarks](https://github.com/antomys/CuriousBenchmarks). Three LINQ benchmarks constructed deferred queries. An enumeration control read 10,000 keys for 10,000 models. The remaining findings cover comparison conditions, measurement descriptions and helper behavior.

**Upstream update, 4 December 2026.** The CuriousBenchmarks maintainer merged all 11 pull requests into `master`. The updated PDFs show that result on their covers. The dated submission record inside preserves the earlier observations. [Merge commits](evidence/upstream-merges.json) · [Original English PDF](booklets/curiousbenchmarks-en.pdf) · [Original Ukrainian PDF](booklets/curiousbenchmarks-uk.pdf)

## Upstream submissions

| Finding | Observation | Upstream PR | Diff | Commit |
| --- | --- | --- | --- | --- |
| F01 | Sorting remains deferred | [#217](https://github.com/antomys/CuriousBenchmarks/pull/217) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/217/files) | [`e042dbe5`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/e042dbe5b0bc34b8b60f95de37c1fab9d92a20b4) |
| F02 | Compare mixes commits or jobs | [#218](https://github.com/antomys/CuriousBenchmarks/pull/218) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/218/files) | [`851c8eaf`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/851c8eafa442d8d1d82404a1960823b97aaef560) |
| F03 | Ranking drops incomplete cases | [#219](https://github.com/antomys/CuriousBenchmarks/pull/219) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/219/files) | [`735f4fdc`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/735f4fdc237874baa71c360ec9a0fd0461c2cafc) |
| F04 | URI construction errors | [#220](https://github.com/antomys/CuriousBenchmarks/pull/220) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/220/files) | [`9ce0ac96`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/9ce0ac961014d78632ddbed66765fb0fa02d5b92) |
| F05 | GroupBy guidance exceeds the workload | [#221](https://github.com/antomys/CuriousBenchmarks/pull/221) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/221/files) | [`857b748c`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/857b748cfe1d7eb3d91b929c34389147acea0360) |
| F06 | ZeroFormatter defers first-read work | [#222](https://github.com/antomys/CuriousBenchmarks/pull/222) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/222/files) | [`6f747888`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/6f7478888b68303778d2a61dd854e725dc28ba30) |
| F07 | An extra character in the slug | [#223](https://github.com/antomys/CuriousBenchmarks/pull/223) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/223/files) | [`0b2ace25`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/0b2ace25cdf579ab828b1bff54802a88c79b1d89) |
| F08 | An inserted key cannot be found | [#224](https://github.com/antomys/CuriousBenchmarks/pull/224) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/224/files) | [`acab24ce`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/acab24cec7cd03c53c8a155da02e153c3e29d07a) |
| F09 | A failed query affects the next call | [#225](https://github.com/antomys/CuriousBenchmarks/pull/225) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/225/files) | [`6a4fda39`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/6a4fda399bf700fe6c0ef1f1328f8e033546bc27) |
| F10 | Iterator returns an unrelated record | [#226](https://github.com/antomys/CuriousBenchmarks/pull/226) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/226/files) | [`8020eaac`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/8020eaacbf32fc9e15fb609ebcaf377ad5f44845) |
| F11 | JsonSrcGen mixes concurrent calls | [#227](https://github.com/antomys/CuriousBenchmarks/pull/227) | [Files](https://github.com/antomys/CuriousBenchmarks/pull/227/files) | [`0f2f0a19`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/0f2f0a193406905a62c5c85383a6e30e3dcc10af) |

GitHub snapshot at **2026-12-03 23:59 UTC+02:00**. 11 open pull requests, 0 merged. GitHub Actions reported `action_required` for 22 of 22 observed runs. Follow each pull request for its current status.

## Reproduction

Independent review accepted edition 08. Local verification passed 107 Node tests, including 56 from the Pages command, and 321 tests each on .NET 10 and 11. Performance claims are limited to the recorded experiments. Reproduction commands appear in the pull request descriptions.

[PR and CI snapshot](evidence/github.json) · [Local verification record](evidence/local-verification.json) · [Booklet sources](source/)
