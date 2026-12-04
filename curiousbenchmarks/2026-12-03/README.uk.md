# CuriousBenchmarks

**Коректність бенчмарків і порівнянь**

[English](README.md) · [Оновлений PDF українською](booklets/curiousbenchmarks-merged-uk.pdf) · [Updated PDF in English](booklets/curiousbenchmarks-merged-en.pdf)

Ревізія аудиту [`0c1a59a`](https://github.com/antomys/CuriousBenchmarks/tree/0c1a59a674a76aa1b99f2582ecdec579aac61bc5) у [antomys/CuriousBenchmarks](https://github.com/antomys/CuriousBenchmarks). Три LINQ-бенчмарки створювали відкладений запит. Контроль із перебором прочитав 10 000 ключів на 10 000 моделей. Інші знахідки стосуються умов порівняння, опису замірів і коректності допоміжного коду.

**Оновлення від 4 грудня 2026 року.** Супроводжувач CuriousBenchmarks злив усі 11 PR у `master`. На обкладинках оновлених PDF зазначено цей результат. Датований запис перевірок усередині зберігає початкові спостереження. [Коміти злиття](evidence/upstream-merges.json) · [Початковий PDF українською](booklets/curiousbenchmarks-uk.pdf) · [Початковий PDF англійською](booklets/curiousbenchmarks-en.pdf)

## Подачі та докази

| Пункт | Спостереження | Upstream PR | Зміни | Коміт |
| --- | --- | --- | --- | --- |
| F01 | Сортування лишається відкладеним | [#217](https://github.com/antomys/CuriousBenchmarks/pull/217) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/217/files) | [`e042dbe5`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/e042dbe5b0bc34b8b60f95de37c1fab9d92a20b4) |
| F02 | Порівнюються різні коміти чи профілі | [#218](https://github.com/antomys/CuriousBenchmarks/pull/218) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/218/files) | [`851c8eaf`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/851c8eafa442d8d1d82404a1960823b97aaef560) |
| F03 | Рейтинг пропускає частину випадків | [#219](https://github.com/antomys/CuriousBenchmarks/pull/219) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/219/files) | [`735f4fdc`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/735f4fdc237874baa71c360ec9a0fd0461c2cafc) |
| F04 | Хибна збірка URI | [#220](https://github.com/antomys/CuriousBenchmarks/pull/220) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/220/files) | [`9ce0ac96`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/9ce0ac961014d78632ddbed66765fb0fa02d5b92) |
| F05 | Рекомендація GroupBy ширша за замір | [#221](https://github.com/antomys/CuriousBenchmarks/pull/221) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/221/files) | [`857b748c`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/857b748cfe1d7eb3d91b929c34389147acea0360) |
| F06 | Відкладене читання ZeroFormatter | [#222](https://github.com/antomys/CuriousBenchmarks/pull/222) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/222/files) | [`6f747888`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/6f7478888b68303778d2a61dd854e725dc28ba30) |
| F07 | Зайвий символ у slug | [#223](https://github.com/antomys/CuriousBenchmarks/pull/223) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/223/files) | [`0b2ace25`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/0b2ace25cdf579ab828b1bff54802a88c79b1d89) |
| F08 | Ключ не знаходиться після вставки | [#224](https://github.com/antomys/CuriousBenchmarks/pull/224) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/224/files) | [`acab24ce`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/acab24cec7cd03c53c8a155da02e153c3e29d07a) |
| F09 | Виняток впливає на наступний запит | [#225](https://github.com/antomys/CuriousBenchmarks/pull/225) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/225/files) | [`6a4fda39`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/6a4fda399bf700fe6c0ef1f1328f8e033546bc27) |
| F10 | Ітератор повертає сторонній запис | [#226](https://github.com/antomys/CuriousBenchmarks/pull/226) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/226/files) | [`8020eaac`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/8020eaacbf32fc9e15fb609ebcaf377ad5f44845) |
| F11 | Паралельні виклики JsonSrcGen | [#227](https://github.com/antomys/CuriousBenchmarks/pull/227) | [Файли](https://github.com/antomys/CuriousBenchmarks/pull/227/files) | [`0f2f0a19`](https://github.com/resonance-null-backend/CuriousBenchmarks/commit/0f2f0a193406905a62c5c85383a6e30e3dcc10af) |

Знімок GitHub від **2026-12-03 23:59 UTC+02:00**. Відкрито 11 PR, злито 0. GitHub Actions позначив 22 із 22 запусків як `action_required`. Поточний стан видно в кожному PR.

## Відтворюваність

Незалежне рев’ю прийняло редакцію 08. Локальні перевірки пройшли 107 Node-тестів, серед них 56 із команди Pages, і по 321 тесту на .NET 10 і 11. Висновки про продуктивність обмежені записаними дослідами. Команди відтворення є в описах PR.

[Знімок PR і CI](evidence/github.json) · [Запис локальних перевірок](evidence/local-verification.json) · [Джерела буклетів](source/)
