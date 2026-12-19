# Sales · Звідки взялися мінус дев’ять євро

[Усі аудити](../../README.uk.md) · [English](README.md) · [Код перевірки](https://github.com/resonance-null-backend/sales-review/blob/main/README.uk.md)

**[Завантажити книгу з активними посиланнями](booklets/sales-uk.pdf?raw=1)** · [Переглянути PDF](booklets/sales-uk.pdf) · [Архів доказів](evidence/sales-evidence.zip?raw=1)

На сторінках 3–6 біля кожного прикладу є дві кнопки. **Правка** відкриває пропозицію в Sales. **Тест** веде до окремого PR з відтворенням у Resonance Null Backend. У попередньому перегляді GitHub посилання можуть бути неактивними. Таблиця нижче працює без завантаження PDF.

[Початковий код](https://github.com/chantelle-lingerie/sales/tree/5b6f317d85b07283de7091f2412f5c4435942198) · [Приклад із двох операцій](https://github.com/resonance-null-backend/sales-review/blob/e73fd80b65f121d7015ed40b2ae6e9b4aeae5cf5/proof/example.cjs)

За акцією з прикладу авторів виставляємо рахунок за три одиниці B і повертаємо їх. Обидва документи на 21 €, а в рядку повернення стоїть 30 €. Залишок за B стає −9 €. Тест використовує вигадані замовлення. Даних про реальні втрати клієнтів немає.

Чотири незалежні пропозиції охоплюють 20 випадків у восьми групах. У таблиці наведено результат запуску й запропоноване значення. Від’ємні рядки, округлення, розподіл надбавки між подарунками, повторні корекції й вибір партії залежать від рішення авторів.

| № | Випадок | Було → пропозиція | PR Sales | Тест |
|---|---|---|---|---|
| 01 | Повне повернення B після акції | `[21, 30, -9]` → `[21, 21, 0]` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#1](https://github.com/resonance-null-backend/sales-review/pull/1) |
| 02 | Повернення A після скасування | `-4` → `0` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#2](https://github.com/resonance-null-backend/sales-review/pull/2) |
| 03 | Часткове скасування A після вилучення B | `-3` → `2.33` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#3](https://github.com/resonance-null-backend/sales-review/pull/3) |
| 04 | Повернення збільшує залишок A | `8` → `0` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#4](https://github.com/resonance-null-backend/sales-review/pull/4) |
| 05 | Рахунок після повернення дає від’ємний рядок | `-3` → `1` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#5](https://github.com/resonance-null-backend/sales-review/pull/5) |
| 06 | Доставку включено в рахунок за товар | `13` → `10` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#6](https://github.com/resonance-null-backend/sales-review/pull/6) |
| 07 | Окремий рахунок за доставку | `0` → `3` | [#33](https://github.com/chantelle-lingerie/sales/pull/33) | [#7](https://github.com/resonance-null-backend/sales-review/pull/7) |
| 08 | Повернення вартості доставки | `NaN` → `3` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#8](https://github.com/resonance-null-backend/sales-review/pull/8) |
| 09 | Скасування доставки | `NaN` → `3` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#9](https://github.com/resonance-null-backend/sales-review/pull/9) |
| 10 | Платна доставка подарунка | `NaN` → `3` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#10](https://github.com/resonance-null-backend/sales-review/pull/10) |
| 11 | Дорожча половина від 1,13 € | `0.56` → `0.57` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#11](https://github.com/resonance-null-backend/sales-review/pull/11) |
| 12 | Дешевша половина від 1,09 € | `0.55` → `0.54` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#12](https://github.com/resonance-null-backend/sales-review/pull/12) |
| 13 | Вплив доставки на округлення товару | `[0.51, 1.5]` → `[0.51, 1.51]` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#13](https://github.com/resonance-null-backend/sales-review/pull/13) |
| 14 | Порядок половин від 1,13 € | `[0.56, 0.57]` → `[0.57, 0.56]` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#14](https://github.com/resonance-null-backend/sales-review/pull/14) |
| 15 | Знижка 9 центів на однакові рядки | `[1.96, 1.95]` → `[1.95, 1.96]` | [#34](https://github.com/chantelle-lingerie/sales/pull/34) | [#15](https://github.com/resonance-null-backend/sales-review/pull/15) |
| 16 | Надбавка поруч із подарунком | `[NaN, NaN]` → `[0, 11]` | [#35](https://github.com/chantelle-lingerie/sales/pull/35) | [#16](https://github.com/resonance-null-backend/sales-review/pull/16) |
| 17 | Надбавка до безкоштовних позицій | `[NaN, NaN]` → `[1, 3]` | [#35](https://github.com/chantelle-lingerie/sales/pull/35) | [#17](https://github.com/resonance-null-backend/sales-review/pull/17) |
| 18 | Зворотна корекція після надбавки | `[5.83, 9.17]` → `[5, 10]` | [#35](https://github.com/chantelle-lingerie/sales/pull/35) | [#18](https://github.com/resonance-null-backend/sales-review/pull/18) |
| 19 | Корекція після надмірної знижки | `[-0.29, 0.29]` → `[0, 0]` | [#35](https://github.com/chantelle-lingerie/sales/pull/35) | [#19](https://github.com/resonance-null-backend/sales-review/pull/19) |
| 20 | Вибір найближчих за сумою одиниць | `[3]` → `[4]` | [#36](https://github.com/chantelle-lingerie/sales/pull/36) | [#20](https://github.com/resonance-null-backend/sales-review/pull/20) |

## Як звірити результат

У чотирьох PR збірки окремо пройшли 62, 67, 59 і 56 тестів відповідно. Базові тести повторюються в кожній гілці. Разом пройшли 79 із 79. На початковій ревізії з тими самими новими тестами 20 перевірок не пройшли.

У 371 з 10 647 змодельованих історій перше порушення припало на останній крок. Після чотирьох правок у тих самих історіях таких випадків було нуль. Lean перевірив цілочисельну модель та експортовані результати. SAT перевірив охоплення обмеженого набору послідовностей. Ці перевірки не доводять коректність усього TypeScript.

[Повторити](https://github.com/resonance-null-backend/sales-review/blob/e73fd80b65f121d7015ed40b2ae6e9b4aeae5cf5/proof/README.md) · [До](https://github.com/resonance-null-backend/sales-review/blob/e73fd80b65f121d7015ed40b2ae6e9b4aeae5cf5/proof/evidence/before/cases.json) · [Після](https://github.com/resonance-null-backend/sales-review/blob/e73fd80b65f121d7015ed40b2ae6e9b4aeae5cf5/proof/evidence/after/cases.json) · [Lean](https://github.com/resonance-null-backend/sales-review/blob/e73fd80b65f121d7015ed40b2ae6e9b4aeae5cf5/proof/Ledger.lean) · [SAT](https://github.com/resonance-null-backend/sales-review/blob/e73fd80b65f121d7015ed40b2ae6e9b4aeae5cf5/proof/schedules.py) · [PR та коміти](evidence/pull-requests.json) · [Контрольні суми](SHA256SUMS)

Архів зберігає локальний патч до публікації. Код бібліотеки після чотирьох правок збігається з патчем, тести в PR розкладено на чотири файли. У JSON зафіксовано стан на час подання. Актуальне рішення авторів видно в кожному PR.

Resonance Null Ø · За участю OpenAI Codex · 19.12.2026

[![Sales · Resonance Null Ø](assets/cover-uk.png)](booklets/sales-uk.pdf?raw=1)
