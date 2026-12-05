# Аудит коректності Orunmila

[English PDF](booklets/orunmila-audit-live-en.pdf) · [Український PDF](booklets/orunmila-audit-live-uk.pdf) · [Завантажити ZIP із доказами](https://raw.githubusercontent.com/resonance-null-backend/audits/main/orunmila/2026-12-05/evidence/orunmila-review-04-ten-prs.zip)

[English](README.md) · [Усі аудити](../../README.uk.md)

Десять знахідок коректності у захопленні, збереженні, повторному читанні й звіті [Orunmila 1.1.1](https://github.com/RevSheggs/orunmila/tree/d602bdc612aa4203d07b80ee2cbab5fb338b5ed7). Десять незалежних виправлень подано від Resonance Null Backend.

**Знімок GitHub, 2026-12-05T13:49:20.848887+00:00** — 10 відкритих PR, 0 злиттів. Усі десять upstream CI мають `action_required`. Точні SHA й адреси запусків наведені у [живому знімку](evidence/live-pull-requests.json).

## Знахідки та подачі

| ID | Знахідка | PR | Коміт | CI |
| --- | --- | --- | --- | --- |
| F01 | Відтворена папка втрачає спостереження | [#30](https://github.com/RevSheggs/orunmila/pull/30) | [`4c7c724acdb7`](https://github.com/resonance-null-backend/orunmila/commit/4c7c724acdb7314b8b261a1fea7cab83e95c314e) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525073904) |
| F02 | Очищення видаляє докази збереженої сесії | [#31](https://github.com/RevSheggs/orunmila/pull/31) | [`56ef2fecbdaa`](https://github.com/resonance-null-backend/orunmila/commit/56ef2fecbdaaa190930c9ba0046218ccc9871839) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525076823) |
| F03 | Trail не читає продовження справного журналу | [#23](https://github.com/RevSheggs/orunmila/pull/23) | [`1820af4e4893`](https://github.com/resonance-null-backend/orunmila/commit/1820af4e489333be49d536cbfc71e8cf431f64d7) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525053483) |
| F04 | Спільна назва стирає другий повний шлях | [#27](https://github.com/RevSheggs/orunmila/pull/27) | [`9bdc746db8bc`](https://github.com/resonance-null-backend/orunmila/commit/9bdc746db8bccf5e5441e2e5fe4ec41eb18ff156) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525064543) |
| F05 | Ідентичність PR і доказ доставки | [#28](https://github.com/RevSheggs/orunmila/pull/28) | [`ce504f4d1a67`](https://github.com/resonance-null-backend/orunmila/commit/ce504f4d1a679c739f6495440f2405549ec9a4f6) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525067000) |
| F06 | Ідентичність і свіжість CI | [#29](https://github.com/RevSheggs/orunmila/pull/29) | [`98da711d2124`](https://github.com/resonance-null-backend/orunmila/commit/98da711d212428c1aedc2a40b8bd5c4bfd05a587) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525070937) |
| F07 | Читання маскує невдалу зміну файла | [#26](https://github.com/RevSheggs/orunmila/pull/26) | [`dad8a3c82180`](https://github.com/resonance-null-backend/orunmila/commit/dad8a3c82180aeb6b6ded39c4cad5ba336ede1bb) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525062804) |
| F08 | Повторна перевірка не бачить claims block | [#24](https://github.com/RevSheggs/orunmila/pull/24) | [`32d2af91ebe4`](https://github.com/resonance-null-backend/orunmila/commit/32d2af91ebe4fd88d7c522326478305b10a513e6) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525056139) |
| F09 | Обрив поглинає перший новий запис | [#32](https://github.com/RevSheggs/orunmila/pull/32) | [`b95c47a9cd2d`](https://github.com/resonance-null-backend/orunmila/commit/b95c47a9cd2d0e92fb426c02c07ff2ce015e01fb) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525078755) |
| F10 | Майбутній тест виправдовує минулу заяву | [#25](https://github.com/RevSheggs/orunmila/pull/25) | [`06527732f8ec`](https://github.com/resonance-null-backend/orunmila/commit/06527732f8ecc132f6ae7b0f7d483b3777a256e6) | [action_required](https://github.com/RevSheggs/orunmila/actions/runs/47525059181) |

## Локальна перевірка

Кожен поданий SHA пройшов `npm test` і `coverage` із 128/128 наборами, `lint`, accuracy gate та цільові мутації на Linux із Node 22.23.0. Точність виявлення 100% отримана на розміченому fixture-наборі репозиторію з увімкненим Sentinel. Нативні macOS/Windows і Node 18/20 потребують upstream CI. [Точні локальні протоколи](evidence/local-verification.json).

Для F04 виконуються `node test/claims.js` для extraction і `node test/conflicts.js` для replay та нормалізації шляхів. F05/F07 пройшли 21 спільний контроль на кожній із двох пробних баз, включно з раніше поданим #22.

## Завантаження доказів

[ZIP review-04](https://raw.githubusercontent.com/resonance-null-backend/audits/main/orunmila/2026-12-05/evidence/orunmila-review-04-ten-prs.zip) · [Checksums](SHA256SUMS) · [PDF sources](source/README.md)

Точний SHA-256 ZIP

```text
48379b8b1cd356c7633e85c6cc02bb98f94499d00c98ff1ab803c141f1f0f62c
```

ZIP містить десять патчів, описи PR, Git bundle й протоколи доказів. Його qualification-знімок передує подачі. Окремий живий знімок вище фіксує подані PR.

## Порядок злиття

**F03 → F08 → F10 → F07 → F04 → F05 → F06 → F01 → F02 → F09**

Усі гілки мають спільну перевірену базу. Усі 45 пар конфліктують у спільних файлах. Після кожного злиття автор оновлює решту гілок, зводить код і метадані та повторює перевірки на нових SHA. Раніше поданий #22 розглядається окремо.

## Історична перша редакція

[Запис першої редакції](history/first-edition/README.md) зберігає початкові два PDF та їхні суми. Чинне live-видання стоїть першим вище.

[Resonance Null](https://resonance-null.github.io/) · [resonancenull@proton.me](mailto:resonancenull@proton.me)
