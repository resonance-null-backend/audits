![Resonance Null Ø / SecureDoc](assets/cover-uk.png)

[English](README.md) · [Інженерні аудити](../../README.uk.md) · [Resonance Null Backend](https://github.com/resonance-null-backend/securedoc-editor-review)

# SecureDoc · Куди зникла таблиця

**[Відкрити книгу на 28 сторінок](booklets/securedoc-uk.pdf)** · [English PDF](booklets/securedoc-en.pdf) · [Завантажити всі докази](evidence/securedoc-evidence.zip?raw=1)

[Завантажити український PDF із активними посиланнями](booklets/securedoc-uk.pdf?raw=1) · [Повний код доказів Lean](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/Grid.lean)

Над **A** та **B** стоїть спільний заголовок **H**. Клік по **B** і видалення його стовпця прибирають усю таблицю. З нашою правкою **H** та **A** залишаються. На звичайних таблицях без об’єднань усі 216 перевірок пройшли в обох версіях.

[До кліку](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/before.png) · [Після видалення](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/original.png) · [З правкою](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/fixed.png) · [Код](https://github.com/resonance-null-backend/SecureDoc/blob/6195b3caf59c6cf7e9ca9b20c2071fbe9540e0bd/js/editor-core.js#L1648-L1660)

## Що подано

**Чотири PR з правками в SecureDoc закриті без злиття.** У власному Backend ми відкрили 20 PR із тестами. Кожен відтворює один випадок. Деякі мають спільну причину. Нижче окремі посилання на тести й правки.

| Випадки | Правка | SecureDoc | Код у нас |
|---|---|---|---|
| 01–08 | Таблиці з об’єднанням | [#1](https://github.com/stolario/SecureDoc/pull/1) | [`fd2386d6e`](https://github.com/resonance-null-backend/SecureDoc/commit/fd2386d6e74b072fb56c8d6bd8c82c6d7f0c6fa3) |
| 09–12 | Збереження HTML | [#2](https://github.com/stolario/SecureDoc/pull/2) | [`763599590`](https://github.com/resonance-null-backend/SecureDoc/commit/763599590841c99bb19612a7e5dd2729b15545e0) |
| 13–17 | Імпорт Word | [#3](https://github.com/stolario/SecureDoc/pull/3) | [`c862a192a`](https://github.com/resonance-null-backend/SecureDoc/commit/c862a192a8ff5f9c358d6ab784cdbdab92ae7f5b) |
| 18–20 | Вставка формул | [#4](https://github.com/stolario/SecureDoc/pull/4) | [`b03deeb9a`](https://github.com/resonance-null-backend/SecureDoc/commit/b03deeb9a139c67ab371e06f8c528ac08b802d08) |

**Після зміни історії.** GitHub зафіксував закриття заявок і примусове оновлення основної гілки в одну секунду. Перевірений коміт [6195b3c](https://github.com/resonance-null-backend/SecureDoc/tree/6195b3caf59c6cf7e9ca9b20c2071fbe9540e0bd) та [d972e9a](https://github.com/stolario/SecureDoc/tree/d972e9a6f682940f8fdad209d335d8dae5d63a02) мають ідентичне дерево файлів. На другому коміті повторно відтворилися всі 20 випадків. Причина закриття невідома.

[Стани PR на час перевірки](evidence/pull-requests.json) · [Події та контрольні суми](evidence/tree-and-timeline.json) · [Повторний запуск](evidence/replay-d972e9a.json)

## Як перевірити результат

1. **Браузер.** По 12 264 окремі операції на кожну версію. Всього 411 прямокутних макетів без прогалин до 3×3. Розбіжності з описаними правилами зменшились із 7 956 до 0. Ці числа характеризують набір тестів. Частота серед користувачів невідома.
2. **SAT.** CaDiCaL перелічив вхідні макети. Окремий код Python побудував їх іншим способом і перевірив кожен результат браузера за межами інтервалів.
3. **Lean.** 15 теорем описують геометрію прямокутників. Реалізацію JavaScript перевірено в браузері. Дослідження охоплює лише коректність роботи редактора.

[Інструкція запуску](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/README.md) · [Chrome](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/summary.json) · [SAT](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/sat.json) · [Python](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/independent.py) · [Lean](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/Grid.lean) · [Nanoda](https://github.com/resonance-null-backend/securedoc-editor-review/blob/7ec57ca6525bf2ce4e7ec1afeda632a07ea1ad73/review/evidence/secondary.json) · [SHA256SUMS](SHA256SUMS)

## Двадцять окремих прикладів

| Тест у Backend | Що змінилося | SecureDoc |
|---|---|---|
| [01 · Один заголовок на дві колонки](https://github.com/resonance-null-backend/securedoc-editor-review/pull/1) | Рахуємо зайняті позиції. Прибираємо B, звужуємо H і залишаємо його над A. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [02 · Друга половина E](https://github.com/resonance-null-backend/securedoc-editor-review/pull/2) | Залишаємо той самий елемент E і скорочуємо його ширину до одного стовпця. Рядки містять A C та D E. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [03 · Зсув через високу комірку](https://github.com/resonance-null-backend/securedoc-editor-review/pull/3) | Перед розміщенням C враховуємо A. Прибираємо B і C. Комірка A надалі займає обидва рядки. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [04 · Таблиця в таблиці](https://github.com/resonance-null-backend/securedoc-editor-review/pull/4) | Обходимо лише власні рядки вибраної таблиці. Вкладена таблиця зберігає X та Y. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [05 · Вставка під заголовком](https://github.com/resonance-null-backend/securedoc-editor-review/pull/5) | Розширюємо H до трьох стовпців. Порожня комірка з’являється лише між A та B. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [06 · Новий рядок під H](https://github.com/resonance-null-backend/securedoc-editor-review/pull/6) | Беремо ширину всієї сітки. Новий рядок отримує дві порожні комірки. Попередні рядки збережені. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [07 · Зайва висота](https://github.com/resonance-null-backend/securedoc-editor-review/pull/7) | Скорочуємо висоту комірки, що перетинала видалений рядок. A залишається поряд із B над D та E. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [08 · Перенесення початку](https://github.com/resonance-null-backend/securedoc-editor-review/pull/8) | Переносимо A до наступного рядка перед C. Зменшуємо висоту A до одного рядка. | [#1](https://github.com/stolario/SecureDoc/pull/1) |
| [09 · Повернення шрифту](https://github.com/resonance-null-backend/securedoc-editor-review/pull/9) | Передаємо чинний шрифт крізь усі рівні. Явний вибір Roboto Flex для A зберігається. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [10 · Відступи у вихідному HTML](https://github.com/resonance-null-backend/securedoc-editor-review/pull/10) | Прибираємо службові пробіли й відступи між тегами структури таблиці. Вміст комірок лишається. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [11 · Перший рядок коду](https://github.com/resonance-null-backend/securedoc-editor-review/pull/11) | У текстовому HTML компенсуємо перший перенос, який забирає парсер. Вміст відкритого редактора не змінюємо. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [12 · Друге збереження](https://github.com/resonance-null-backend/securedoc-editor-review/pull/12) | Перевіряємо нову межу вкладених фрагментів після об’єднання. Обидві версії HTML збігаються й містять XX. | [#2](https://github.com/stolario/SecureDoc/pull/2) |
| [13 · Рисунок між словами](https://github.com/resonance-null-backend/securedoc-editor-review/pull/13) | У момент появи рисунка спершу виводимо попередній текст зі стилями. Отримуємо Left, рисунок, Right. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [14 · Порожній абзац у комірці](https://github.com/resonance-null-backend/securedoc-editor-review/pull/14) | Відтворюємо абзаци в комірці так само, як у документі. Усі три абзаци й центрування першого збережені. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [15 · Рядок із позначкою видалення](https://github.com/resonance-null-backend/securedoc-editor-review/pull/15) | Застосовуємо правило прийнятих виправлень також до рядків. У таблиці залишається лише New. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [16 · Запасний варіант Word](https://github.com/resonance-null-backend/securedoc-editor-review/pull/16) | Вибираємо першу підтримувану гілку або запасний варіант. Visible з’являється рівно один раз. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [17 · Значущі пробіли](https://github.com/resonance-null-backend/securedoc-editor-review/pull/17) | Перевіряємо фактичну довжину тексту. Знак табуляції та нерозривний пробіл U+00A0 зберігаються. | [#3](https://github.com/stolario/SecureDoc/pull/3) |
| [18 · Дві формули за одну вставку](https://github.com/resonance-null-backend/securedoc-editor-review/pull/18) | За наявності додаткового роздільника застосовуємо звичайну вставку. Обидві пари роздільників зберігаються. | [#4](https://github.com/stolario/SecureDoc/pull/4) |
| [19 · Квадрат дробу](https://github.com/resonance-null-backend/securedoc-editor-review/pull/19) | Перед перетворенням степеня беремо весь дріб у дужки. Запис ((2)/(3))² дає 4/9. | [#4](https://github.com/stolario/SecureDoc/pull/4) |
| [20 · Символ перед цифрою](https://github.com/resonance-null-backend/securedoc-editor-review/pull/20) | Читаємо літери до першого іншого знака. Отримуємо α_i+π2. Незнайомі довші назви лишаємо цілими. | [#4](https://github.com/stolario/SecureDoc/pull/4) |

Resonance Null Ø використала OpenAI Codex для аналізу, реалізації, доказів, тестування й підготовки тексту. Актуальний стан видно за посиланнями на PR.
