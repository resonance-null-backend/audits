"""Bilingual observations from reviewed engineering audit edition 08."""

PROOF = {'F01': {'uk': 'Перебір читає 10 000 ключів. Новий ID отримує N. Compare відокремлює V4 навіть без '
               'каталогу. Архівний запуск macOS не змінює підсумок Ubuntu і Windows у двох '
               'фікстурах. Compare і Trends показують архів.',
         'en': 'Enumeration reads 10,000 keys. The new ID starts at N. Compare keeps V4 separate '
               'without the catalog. An archive-only macOS leg leaves the Ubuntu and Windows '
               'summary intact in both fixtures. Compare and Trends retain the archive.'},
 'F02': {'uk': '100 → 20 нс. На сумісній парі значок −80% лишається, зі зміненим комітом або job '
               'зникає. Різні назви CPU у 11 із 12 пар Ubuntu зафіксованого зрізу.',
         'en': '100 to 20 ns. The −80% badge remains for the matched pair and disappears when the '
               'commit or job changes. CPU labels differ in 11 of 12 pinned Ubuntu pairs.'},
 'F03': {'uk': 'Алокації 0/64 Б проти 64/64 Б. Хибний спільний 1,00× змінюється на n/a, кількість '
               'перемог лишається. Окремі контроли перевіряють пропуски, додатні й рівні нулі.',
         'en': 'Allocations of 0/64 B versus 64/64 B. The misleading shared 1.00× becomes n/a '
               'while win counts remain. Separate controls cover missing, positive and all-zero '
               'data.'},
 'F04': {'uk': 'Літеральна база https://localhost і шлях api/v1. Span кидав ArgumentException. '
               'Очікується https://localhost/api/v1. 72 комбінації кореневої бази й шляху дали 0 '
               'розходжень після правки.',
         'en': 'Literal https://localhost with path api/v1. Span threw ArgumentException. Expected '
               'https://localhost/api/v1. The patch passes all 72 root-base and path cases.'},
 'F05': {'uk': '[a, b, a] → [b, b] для фіксованого b. Поточний GenerationSize=10 дає 20 записів. '
               'Патч уточнює методику й залишає цю операцію сталою.',
         'en': '[a, b, a] gives [b, b] with fixed key b. Today GenerationSize=10 yields 20 '
               'records. The patch clarifies the description and preserves the operation.'},
 'F06': {'uk': '1 000 записів і контрольна сума 2b6732912817ccf5. Перший повний обхід додає 52 056 '
               'Б у ZeroFormatter на цьому наборі даних.',
         'en': '1,000 records, checksum 2b6732912817ccf5. ZeroFormatter’s first full-field scan '
               'adds 52,056 B on this fixture.'},
 'F07': {'uk': 'Штатна перевірка довгого рядка з кінцевими пробілами. Після правки рядок береться '
               'з записаного префікса. Ця перевірка підтверджує вихід, а її результат на старому '
               'коді залежить від стану пулу.',
         'en': 'The existing long-input assertion with trailing spaces exercises the slug result '
               'after the patch. It verifies the output contract. Its result on the old code '
               'depends on pool state.'},
 'F08': {'uk': 'На базі Equals(self)=false і Contains=false для того самого builder. Патч зберігає '
               'пошук у множині й словнику навіть після редагування builder.',
         'en': 'On the base, Equals(self)=false and Contains=false for the same builder. The patch '
               'preserves set and dictionary lookup even after editing the builder.'},
 'F09': {'uk': 'Після відхиленого ключа валідний запит має один «?». Перший замір із кешем на '
               'потік отримує N, наступний бере його базу. Картка трьох старих замірів описує '
               'спільний static builder.',
         'en': 'A valid query after rejection starts with one question mark. The first '
               'thread-cached run gets N and the next uses its baseline. The three historical runs '
               'retain the shared static builder description.'},
 'F10': {'uk': 'Контракт позицій пройшов на .NET 10 і 11. Окремий ID для очищення масиву дає N на '
               'першому замірі та власну базу на наступному. Архівний ряд відкривається в Trends.',
         'en': 'Positional checks pass on .NET 10 and 11. The clear-on-return ID gets N on its '
               'first run and its own baseline on the next. The archived trend remains available.'},
 'F11': {'uk': 'Штатний тест знаходить спільний екземпляр на базі та різні екземпляри з патчем. '
               'ZIP також відтворює повторне використання й 144 послідовні перевірки на рантайм.',
         'en': 'The repository test finds one shared instance on the base and distinct instances '
               'with the patch. The ZIP also replays instance reuse and 144 sequential checks per '
               'runtime.'}}
