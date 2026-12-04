"""Build the bilingual A5 submission record from its pinned GitHub evidence."""

import argparse
import base64
import html
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

import fitz
from playwright.sync_api import sync_playwright

from audit_copy import FINDINGS, INDEX
from evidence_copy import PROOF as PROOF_ENTRIES

ROOT = Path(__file__).resolve().parent
VOLUME = ROOT.parent
OUTPUT = VOLUME / 'booklets'
LIVE = json.loads((VOLUME / 'evidence/github.json').read_text())
REVIEW = json.loads((VOLUME / 'evidence/local-verification.json').read_text())
SHA = LIVE['audited_revision']
ARCHIVE = REVIEW['archived_measurement_revision']
UPSTREAM = 'https://github.com/' + LIVE['upstream']
REPORT_ROOT = 'https://github.com/resonance-null-backend/audits/blob/main/curiousbenchmarks/2026-12-03/'
CAPTURE = LIVE['capture_time']
PULLS = {row['id']: row for row in LIVE['findings']}
PAGES = {1: 3, 2: 4, 3: 4, 4: 6, 5: 5, 6: 5, 7: 7, 8: 6, 9: 6, 10: 7, 11: 8}
PRIORITIES = REVIEW['severity']
PROOF_PAGES = {1: 10, 2: 10, 3: 10, 4: 11, 5: 11, 6: 11, 7: 12, 8: 12, 9: 12, 10: 13, 11: 13}
TOTAL_PAGES = 13
CSS = (ROOT / 'audit.css').read_text()


def esc(value):
    return html.escape(str(value))


def local(lang, uk, en):
    return uk if lang == 'uk' else en


def paragraph(text, label=None, css_class=None):
    label = f'<strong>{esc(label)}.</strong> ' if label else ''
    attribute = f' class="{css_class}"' if css_class else ''
    return f'<p{attribute}>{label}{esc(text)}</p>'


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def mark():
    return 'data:image/jpeg;base64,' + base64.b64encode((ROOT / 'imprint.jpg').read_bytes()).decode('ascii')


def finding(lang, number, *, change=True):
    identifier = f'F{number:02}'
    record = FINDINGS[identifier]
    title, category, issue, proof, repair = record[lang]
    pr = PULLS[identifier]
    source = '<span class="finding-links">' + ' · '.join([
        link(pr['pull_request'], f"PR #{pr['number']}"),
        link('#proof-' + identifier, local(lang, 'Доказ', 'Evidence')),
    ]) + '</span>'
    out = [f'<article class="finding" id="{identifier}">',
           f'<div class="finding-meta"><span>{identifier} / {PRIORITIES[identifier]} / {esc(category)}</span>{source}</div>',
           f'<h3>{esc(title)}</h3>', paragraph(issue),
           paragraph(proof, local(lang, 'Перевірка', 'Evidence'))]
    if change:
        out.append(paragraph(repair, local(lang, 'Зміна', 'Change')))
    return ''.join(out) + '</article>'


def sheet(lang, page, label, content, style=''):
    footer_label = local(lang, 'CuriousBenchmarks · інженерний аудит', 'CuriousBenchmarks · engineering audit')
    navigation = '' if page in (1, 2) else link('#p2', local(lang, 'Зміст', 'Contents'))
    return (f'<section class="sheet {style}" id="p{page}">'
            f'<header><span>Resonance Null Ø</span><span>{esc(label)}</span></header>'
            f'<div class="content">{content}</div>'
            f'<footer><span>{esc(footer_label)}</span>{navigation}<span>{page:02} / {TOTAL_PAGES:02}</span></footer></section>')


def cover(lang, image, merge_update):
    main = local(lang, 'Сортування без читання ключів', 'Sorting without reading the keys')
    bio = local(lang,
        'Три бенчмарки створювали відкладений запит. У запропонованій правці перебір читає 10 000 ключів на 10 000 моделей, а новий замір отримує окрему історію.',
        'Three benchmarks built a deferred query. With the proposed patch, enumeration reads 10,000 keys for 10,000 models and the new workload gets a separate baseline.')
    states = [row['state'] for row in PULLS.values()]
    opened, merged = states.count('open'), states.count('merged')
    status = local(lang, f'{opened} відкритих PR · {merged} злито', f'{opened} open PRs · {merged} merged')
    if merge_update:
        status = local(lang, '11 із 11 PR злито · 04.12.2026', '11 of 11 PRs merged · 4 Dec 2026')
    report_link = link(REPORT_ROOT + local(lang, 'README.uk.md', 'README.md'),
                       local(lang, 'Звіт і поточний стан PR', 'Report and current PR status'))
    exact = link(UPSTREAM + '/tree/' + SHA, SHA[:7])
    body = (f'<p class="eyebrow">{local(lang, "Інженерний аудит", "Engineering audit")}</p>'
            '<h1>CuriousBenchmarks</h1>'
            f'<p class="subtitle">{local(lang, "Коректність бенчмарків і порівнянь", "Benchmark validity and comparison integrity")}</p>'
            f'<div class="cover-panel"><img src="{image}" alt="Resonance Null Ø">'
            f'<div><div class="cover-stat"><b>{local(lang, "0 → 10 000", "0 → 10,000")}</b>'
            f'<span>{local(lang, "прочитаних ключів", "key reads")}</span></div>'
            f'<div class="cover-stat"><span>{esc(status)}</span></div>'
            f'<div class="cover-stat"><span>{local(lang, "Ревізія", "Source")} {exact}</span></div></div></div>'
            f'<p class="cover-note"><strong>{esc(main)}.</strong> {esc(bio)}</p>'
            f'<p class="cover-edition">{report_link if merge_update else local(lang, "Випуск 01 · Подачі та докази", "Volume 01 · Upstream submissions")}</p>')
    return sheet(lang, 1, local(lang, '03 грудня 2026 · УКР', '03 December 2026 · EN'), body, 'cover')


def contents(lang):
    labels = local(lang, ('Пункт', 'Рівень', 'Спостереження', 'PR', 'С.'), ('Finding', 'Level', 'Observation', 'PR', 'P.'))
    rows = ['<tr>' + ''.join(f'<th>{esc(v)}</th>' for v in labels) + '</tr>']
    for number, name in enumerate(INDEX[lang], 1):
        identifier = f'F{number:02}'
        level = PRIORITIES[identifier]
        pr = PULLS[identifier]
        rows.append(f'<tr><td class="index-id">{identifier}</td>'
                    f'<td class="priority {level.lower()}">{level}</td><td>{link("#" + identifier, name)}</td>'
                    f'<td class="index-pr">{link(pr["pull_request"], "#" + str(pr["number"]))}</td>'
                    f'<td class="page-no">{PAGES[number]:02}</td></tr>')
    legend = local(lang,
        ['P1. Порушено основний висновок вимірювання.',
         'P2. Хибний результат, порівняння або рекомендація в доведеному сценарії.',
         'P3. Локальний дефект допоміжного API поза типовим заміром.'],
        ['P1. The main measurement conclusion is invalid.',
         'P2. Wrong output, comparison or guidance within a demonstrated scenario.',
         'P3. Local helper defect outside the default measurement.'])
    body = (f'<h2>{local(lang, "Карта знахідок", "Findings at a glance")}</h2>'
            f'<p class="lead">{local(lang, "Рівні задають пріоритет виправлення для цього репозиторію. Заголовки відкривають відповідні пункти.", "Levels indicate repair priority for this repository. Select a title to open its finding.")}</p>'
            + '<table class="index">' + ''.join(rows) + '</table>'
            + '<div class="legend">' + ''.join(paragraph(line) for line in legend) + '</div>')
    return sheet(lang, 2, 'F01–F11', body)


def sort_page(lang):
    original, proposed = local(lang, ('База', 'Запропонований перебір'), ('Base', 'Proposed enumeration'))
    left, right = local(lang, ('0', '10 000'), ('0', '10,000'))
    description = local(lang, 'прочитаних ключів', 'key reads')
    measured = local(lang, 'OrderV2 · ShortRun .NET 10 · 10 000 моделей', 'OrderV2 · ShortRun .NET 10 · 10,000 models')
    body = (f'<h2>{local(lang, "Час без сортування", "Timing without sorting")}</h2>' + finding(lang, 1)
            + f'<div class="counter"><div><strong>{left}</strong><span>{original} · {description}</span></div>'
              f'<div><strong>{right}</strong><span>{proposed} · {description}</span></div></div>'
            + f'<table class="readings"><tr><th colspan="2">{measured}</th></tr>'
              f'<tr><td>{original}</td><td class="value">{local(lang, "21,91 нс", "21.91 ns")}</td></tr>'
              f'<tr><td>{proposed}</td><td class="value">{local(lang, "252,08 мс", "252.08 ms")}</td></tr></table>'
            + '<div class="callout">' + esc(local(lang,
                'Архівні 14,858 нс OrderV2 вимірюють створення запиту. У запропонованій правці Compare позначає архів, Platforms вилучає його з підсумків, Trends зберігає історію.',
                'The archived 14.858 ns for OrderV2 measures query construction. With the proposed patch, Compare labels the archive, Platforms excludes it from summaries and Trends retains the history.')) + '</div>')
    return sheet(lang, 3, 'F01 / P1', body)


def detail_page(lang, page, title, numbers, note='', dense=False):
    body = f'<h2>{esc(title)}</h2>' + ''.join(finding(lang, n) for n in numbers)
    if note:
        body += f'<div class="callout">{esc(note)}</div>'
    label = ' · '.join(f'F{n:02}' for n in numbers)
    return sheet(lang, page, label, body, 'dense uri-sheet' if page == 6 else 'dense' if dense else '')


def json_page(lang):
    controls = local(lang, (
        ('Повторне використання у потоці', 'Той самий екземпляр'),
        ('Власник стану в іншому потоці', 'Окремий екземпляр'),
        ('Послідовні перевірки значень', '144 / рантайм'),
    ), (
        ('Repeat use within a thread', 'Same instance'),
        ('State ownership on another thread', 'Distinct instance'),
        ('Sequential value checks', '144 / runtime'),
    ))
    rows = ''.join(f'<tr><td>{esc(label)}</td><td class="value">{esc(value)}</td></tr>' for label, value in controls)
    caption = local(lang, 'Що підтвердили локальні перевірки', 'What the local checks verified')
    body = (f'<h2>{local(lang, "Паралельний JSON", "Parallel JSON")}</h2>' + finding(lang, 11)
            + f'<table class="readings"><tr><th colspan="2">{caption}</th></tr>{rows}</table>'
            + '<div class="callout">' + local(lang,
                'Команди в PR перевіряють належність кешу й сумісність адаптера. Послідовні перевірки значень виконували локально. Пропускну здатність не вимірювали.',
                'The pull request includes commands for ownership and compatibility checks. The sequential value checks ran locally. Throughput was outside the test scope.') + '</div>')
    return sheet(lang, 8, 'F11 / P2', body)


def method(lang):
    totals = REVIEW['local_verification']
    observed = CAPTURE[:16].replace('T', ' ') + ' UTC' + CAPTURE[-6:]
    states = [row['state'] for row in PULLS.values()]
    runs = [run for row in PULLS.values() for run in row['workflow_runs']]
    gated = sum(run['conclusion'] == 'action_required' for run in runs)
    sample_run = next((run for run in runs if run['conclusion'] == 'action_required'), None)
    ci_link = (f'<p>{link(sample_run["url"], local(lang, "Приклад очікування схвалення від супроводжувача", "Example awaiting maintainer approval"))}</p>'
               if sample_run else '')
    tests = local(lang,
        f"Локально пройшли {totals['node_total']} Node-тестів, серед них {totals['pages_command_total']} з команди Pages, і по 321 тесту на .NET 10 і 11. Незалежний прогін перевірив п’ять сценаріїв F01 у Chromium та 46 656 комбінацій платформ.",
        f"Local checks passed {totals['node_total']} Node tests, including {totals['pages_command_total']} from the Pages command, and 321 tests each on .NET 10 and 11. Independent review replayed five F01 scenarios in Chromium and checked 46,656 platform combinations.")
    submission = local(lang,
        f"Знімок GitHub від {observed}. Відкрито {states.count('open')} PR, злито {states.count('merged')}. GitHub Actions позначив {gated} із {len(runs)} запусків як action_required.",
        f"GitHub snapshot at {observed}. Open pull requests: {states.count('open')}. Merged: {states.count('merged')}. GitHub Actions marked {gated} of {len(runs)} runs as action_required.")
    scope = local(lang,
        'Перевірки відтворюють поведінку й коректність порівняння на зафіксованих даних. Свіжого рейтингу продуктивності не вимірювали. Для поточного стану рев’ю та CI відкрийте відповідний PR.',
        'The checks establish behavior and comparison logic on the recorded inputs. No fresh performance ranking was measured. Follow the relevant pull request for current review and CI status.')
    body = (f'<h2>{local(lang, "Перевірка й подачі", "Verification and submissions")}</h2>'
            f'<h3 class="section-title">{local(lang, "Локальні перевірки", "Local verification")}</h3>' + paragraph(tests)
            + f'<h3 class="section-title">{local(lang, "Стан на GitHub", "Upstream status")}</h3>' + paragraph(submission) + ci_link
            + f'<h3 class="section-title">{local(lang, "Межі висновку", "Scope")}</h3>' + paragraph(scope)
            + '<div class="source-list">'
            + f'<p>{link(REPORT_ROOT + local(lang, "README.uk.md", "README.md"), local(lang, "Повний аудит на GitHub", "Full audit on GitHub"))}</p>'
            + f'<p>{local(lang, "Перевірена ревізія", "Audited revision")}<br><span class="small-mono">{link(UPSTREAM + "/tree/" + SHA, SHA)}</span></p>'
            + f'<p>{local(lang, "Ревізія архівних вимірів", "Archived measurement revision")}<br><span class="small-mono">{link(UPSTREAM + "/tree/" + ARCHIVE, ARCHIVE)}</span></p></div>')
    return sheet(lang, 9, local(lang, 'МЕТОД І ДЖЕРЕЛА', 'METHOD AND SOURCES'), body, 'method')


def proof_sheet(lang, number, ids):
    title = local(lang, 'Перевірки', 'Verification')
    body = f'<h2>{title}</h2><p class="lead">{local(lang, "Кожен пункт веде до подачі, diff і точного коміту на GitHub.", "Each entry links to the public pull request, diff and exact Git commit.")}</p>'
    for item in ids:
        identifier = f'F{item:02}'
        entry = PROOF_ENTRIES[identifier]
        pr = PULLS[identifier]
        refs = ' · '.join([
            link(pr['pull_request'], f"PR #{pr['number']}"),
            link(pr['files_changed'], local(lang, 'Зміни', 'Diff')),
            link(pr['head_commit'], pr['head_sha'][:8]),
        ])
        body += (f'<article class="finding proof-card" id="proof-{identifier}">'
                 f'<div class="finding-meta"><span>{identifier}</span>{link("#" + identifier, local(lang, "Знахідка", "Finding"))}</div>'
                 f'<h3>{esc(INDEX[lang][item - 1])}</h3>' + paragraph(entry[lang])
                 + f'<p class="source">{refs}</p></article>')
    return sheet(lang, number, f'{ids[0]:02}–{ids[-1]:02} / {local(lang, "ДОКАЗИ", "EVIDENCE")}', body)


def document(lang, image, merge_update):
    uk = lang == 'uk'
    pages = [cover(lang, image, merge_update), contents(lang), sort_page(lang),
             detail_page(lang, 4, 'Правила порівняння' if uk else 'Comparison rules', [2, 3], local(lang,
                         'Відтворено на тестових даних. У зафіксованих результатах таких пар немає. Різні назви CPU мають 11 із 12 пар Ubuntu.',
                         'Reproduced with fixtures. The pinned results contained no affected commit/job pairs; 11 of 12 Ubuntu pairs had different CPU labels.'), dense=True),
             detail_page(lang, 5, 'Що включає замір' if uk else 'What the timing includes', [5, 6]),
             detail_page(lang, 6, 'URI та запити' if uk else 'URIs and queries', [4, 8, 9], dense=True),
             detail_page(lang, 7, 'Коректність пулових буферів' if uk else 'Pooled buffer correctness', [7, 10]),
             json_page(lang), method(lang),
             proof_sheet(lang, 10, [1, 2, 3]), proof_sheet(lang, 11, [4, 5, 6]),
             proof_sheet(lang, 12, [7, 8, 9]), proof_sheet(lang, 13, [10, 11])]
    title = 'CuriousBenchmarks · ' + ('інженерний аудит' if uk else 'engineering audit')
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'


def build(merge_update=False):
    assert SHA == REVIEW['audited_revision']
    assert list(FINDINGS) == list(PULLS) == list(PRIORITIES)
    assert len(PULLS) == 11 and [pr['number'] for pr in PULLS.values()] == list(range(217, 228))
    if merge_update:
        update = json.loads((VOLUME / 'evidence/upstream-merges.json').read_text())
        assert [row['number'] for row in update] == [pr['number'] for pr in PULLS.values()]
        assert all(row['merged_at'].startswith('2026-12-04T') and len(row['merge_commit_sha']) == 40
                   for row in update)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    image = mark()
    with TemporaryDirectory(prefix='rn-audit-print-') as tmp, sync_playwright() as playwright:
        chrome = shutil.which('google-chrome') or shutil.which('chromium')
        browser = playwright.chromium.launch(executable_path=chrome)
        for lang in ('uk', 'en'):
            render = browser.new_page()
            render.set_content(document(lang, image, merge_update), wait_until='load')
            render.evaluate('document.fonts.ready')
            overflow = render.locator('.sheet').evaluate_all('''sheets => sheets.flatMap((sheet, index) => {
                const content = sheet.querySelector('.content').getBoundingClientRect();
                const footer = sheet.querySelector('footer').getBoundingClientRect();
                return content.bottom > footer.top - 8 ? [{page:index+1, excess:content.bottom-footer.top+8}] : [];
            })''')
            if overflow:
                raise ValueError(f'{lang}: content overlaps the footer: {overflow}')
            filename = f'curiousbenchmarks-{"merged-" if merge_update else ""}{lang}.pdf'
            temporary = Path(tmp) / filename
            render.pdf(path=temporary, print_background=True, prefer_css_page_size=True, tagged=True, outline=True)
            render.close()
            with fitz.open(temporary) as pdf:
                assert len(pdf) == TOTAL_PAGES, (lang, len(pdf))
                for number, page in enumerate(pdf, 1):
                    page_text = page.get_text()
                    assert f'{number:02} / {TOTAL_PAGES:02}' in page_text and '\ufffd' not in page_text, (lang, number)
                    assert all(page.rect.contains(fitz.Rect(b[:4])) for b in page.get_text('blocks')), (lang, number)
                for number, page_number in PAGES.items():
                    assert f'F{number:02}' in pdf[page_number - 1].get_text(), (lang, number)
                destinations = {item.get('nameddest'): item.get('page') for item in pdf[1].get_links()}
                assert {key: value for key, value in destinations.items() if key} == {f'F{number:02}': page - 1 for number, page in PAGES.items()}
                report_url = REPORT_ROOT + local(lang, 'README.uk.md', 'README.md')
                if merge_update:
                    assert report_url in {item.get('uri') for item in pdf[0].get_links()}
                assert {UPSTREAM + '/tree/' + SHA, UPSTREAM + '/tree/' + ARCHIVE, report_url} <= {item.get('uri') for item in pdf[8].get_links()}
                for number, page_number in PAGES.items():
                    destination = f'proof-F{number:02}'
                    assert any(item.get('nameddest') == destination and item.get('page') == PROOF_PAGES[number] - 1
                               for item in pdf[page_number - 1].get_links()), (lang, destination)
                for number, page_number in PAGES.items():
                    pr = PULLS[f'F{number:02}']
                    main_links = {item.get('uri') for item in pdf[page_number - 1].get_links()}
                    evidence_links = {item.get('uri') for item in pdf[PROOF_PAGES[number] - 1].get_links()}
                    assert pr['pull_request'] in main_links, (lang, number, main_links)
                    assert {pr['pull_request'], pr['files_changed'], pr['head_commit']} <= evidence_links, (lang, number, evidence_links)
                pdf.set_metadata({**pdf.metadata, 'author': 'Resonance Null Ø',
                                  'subject': 'CuriousBenchmarks upstream submission record, source ' + SHA})
                pdf.save(OUTPUT / filename, garbage=4, deflate=True)
            print(OUTPUT / filename)
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--merge-update', action='store_true',
                        help='Build a separate edition with the verified upstream merge status on its cover.')
    build(parser.parse_args().merge_update)
