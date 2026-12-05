"""Build the bilingual A5 audit from exact submitted heads and observed PR status."""
import argparse,base64,hashlib,html,json,shutil,tempfile
from pathlib import Path
import fitz
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent;V=R.parent;OUT=V/'booklets'
COPY=json.loads((R/'copy.json').read_text());C={x['id']:x for x in json.loads((V/'evidence/candidates.json').read_text())};F={x['id']:x for x in json.loads((V/'evidence/findings.json').read_text())['findings']}
SHA='d602bdc612aa4203d07b80ee2cbab5fb338b5ed7';TOTAL=15
LIVE=json.loads((V/'evidence/live-pull-requests.json').read_text())
PUBLIC='https://github.com/resonance-null-backend/audits/blob/main/orunmila/2026-12-05/README.md'
ZIP_URL='https://raw.githubusercontent.com/resonance-null-backend/audits/main/orunmila/2026-12-05/evidence/orunmila-review-04-ten-prs.zip'
CSS=(R/'audit.css').read_text()
def e(x):return html.escape(str(x))
def t(lang,uk,en):return uk if lang=='uk' else en
def p(x,cls=''):return f'<p class="{cls}">{e(x)}</p>'
def a(url,label):return f'<a href="{e(url)}">{e(label)}</a>'
def sheet(lang,n,label,content,cls=''):
 return f'<section class="sheet {cls}" id="p{n}"><header><span>RESONANCE NULL Ø</span><span>{e(label)}</span></header><div class="content">{content}</div><footer><span>ORUNMILA / 1.1.1</span>{a("#p2",t(lang,"Зміст","Contents")) if n>2 else ""}<span>{n:02} / {TOTAL:02}</span></footer></section>'
def document(lang,proof,draft):
 image='data:image/jpeg;base64,'+base64.b64encode((R/'imprint.jpg').read_bytes()).decode()
 out=[]
 cover=f'<div class="eyebrow">{t(lang,"Інженерний аудит / подані PR","Engineering audit / submitted PRs")}</div><h1>{t(lang,"Де губляться докази","Where evidence is lost")}</h1>'
 cover+=p(t(lang,'Десять помилок коректності в Orunmila та десять поданих виправлень.','Ten correctness findings in Orunmila and ten submitted fixes.'),'subtitle')
 cover+=f'<div class="cover-grid"><img alt="Resonance Null imprint" src="{image}"><div>'
 for value,uk,en in [('10','підтверджених знахідок','confirmed findings'),('02','високого пріоритету','high-priority findings'),('10','поданих PR','submitted PRs')]:cover+=f'<div class="cover-stat"><b>{value}</b><span>{t(lang,uk,en)}</span></div>'
 cover+='</div></div>'+p(t(lang,'Захоплення події, збереження журналу й рішення звіту мають тримати один доказ. Перевірено шлях, де ця відповідність порушується.','Capture, storage and reporting must preserve the same evidence. This review tests where that correspondence breaks.'),'cover-note')
 cover+=f'<div class="mono">UPSTREAM / {SHA}<br>05 DEC 2026 / NODE 22.23.0 / LINUX</div>'
 cover+=p(t(lang,'Подані правки. Знімок GitHub: 10 відкритих PR, 0 злиттів.','Submitted patches. GitHub snapshot: 10 open PRs, 0 merged.'),'cover-note')
 if draft:cover+=p('LAYOUT PROOF / VALIDATION IN PROGRESS','draft')
 out.append(sheet(lang,1,'BACKEND / AUDITS',cover,'cover'))
 index=f'<h2>{t(lang,"Карта знахідок","Finding map")}</h2><table class="index"><thead><tr><th>ID</th><th>{t(lang,"Порушений контракт","Broken contract")}</th><th></th><th></th></tr></thead><tbody>'
 for i,f in enumerate(COPY,4):index+=f'<tr><td>{f["id"]}</td><td>{a("#p"+str(i),f["title_"+lang])}</td><td>{F[f["id"]]["priority"]}</td><td>{i:02}</td></tr>'
 index+='</tbody></table><div class="legend">'+p(t(lang,'P1: стійка втрата живого захоплення або збережених доказів. P2: суттєва помилка підтвердження чи звіту в конкретному підтримуваному шляху.','P1: persistent capture or retained-evidence loss. P2: a material confirmation or reporting error in a specific supported path.'))+p(t(lang,'Пріоритети інженерної коректності. Старий event log і новий intake розрізнені в кожному пункті.','Engineering correctness priorities. Legacy event-log and new intake paths are distinguished throughout.'))+'</div>'
 out.append(sheet(lang,2,t(lang,'НАВІГАЦІЯ','NAVIGATION'),index))
 method=f'<h2>{t(lang,"Як отримано доказ","How evidence was obtained")}</h2><div class="pipeline"><div>{t(lang,"Захоплення","Capture")}</div><div>{t(lang,"Журнал","Ledger")}</div><div>{t(lang,"Рішення","Decision")}</div></div><div class="small">'
 for uk,en in [
 ('Основні десять знахідок відтворено на базі d602bdc6. Після незалежних рев’ю уточнено контракти та додано червоні й зелені контроли до фінальних комітів. Мутації повертають помилкову поведінку й викликають падіння тестів.','The ten primary findings were reproduced at base d602bdc6. Independent reviews refined the contracts and added red and green controls for the final commits. Mutations restore faulty behavior and make the tests fail.'),
 ('Справжні hooks, CLI та бібліотечні входи працюють у тимчасових проєктах. Watcher-контроли звіряють точні шляхи й хеші. Шість writer-процесів зберегли всі 720 нових записів після обірваного хвоста.','Real hooks, CLI and library entry points run in disposable projects. Watcher controls check exact paths and hashes. Six writer processes retained all 720 new records after a torn tail.'),
 ('Кожен із десяти поданих SHA має чотири локальні гейти: npm test, coverage, accuracy:gate та lint. Повні тести й coverage пройшли 128/128 suites. На розміченому fixture-наборі репозиторію з увімкненим Sentinel точність виявлення становить 100%. Детальні метрики містяться у вкладеному маніфесті.','Each of the ten submitted SHAs has four local gates: npm test, coverage, accuracy:gate and lint. Full tests and coverage passed 128/128 suites. Detection accuracy is 100% on the repository’s labelled fixture suite with Sentinel enabled. The embedded manifest records the detailed metrics.'),
 ('Дві пробні черги охопили main і окремий PR #22. F05/F07 пройшли 21 спільний контроль на кожній базі. У зведеному коді виявлено всі 22 та 23 цільові мутації відповідно.','Two trial queues cover main and the separate PR #22. F05/F07 passed 21 combined controls on each base. The assembled code detected all 22 and 23 selected mutations respectively.'),
 ('Локальна платформа: Linux, Node 22.23.0. Матриця Node 18/20 і macOS/Windows потребує upstream CI. На знімку GitHub усі десять CI мають action_required.','Local platform: Linux, Node 22.23.0. Node 18/20 and macOS/Windows need upstream CI. At the GitHub snapshot, all ten CI runs report action_required.'),
 ]:method+=p(t(lang,uk,en))
 method+='</div>'
 out.append(sheet(lang,3,t(lang,'МЕТОД','METHOD'),method))
 for page,f in enumerate(COPY,4):
  ident=f['id'];candidate=C[ident];site=F[ident]['sources'][0]
  content=f'<div class="meta">{ident} / {F[ident]["priority"]} / {t(lang,"ПІДТВЕРДЖЕНО ЛОКАЛЬНО","LOCALLY CONFIRMED")}</div><h2>{e(f["title_"+lang])}</h2>'
  content+=p(f['problem_'+lang])
  content+='<div class="comparison"><div><b>'+t(lang,'На базі','On the baseline')+'</b>'+e(f['before_'+lang]).replace(' / ','&nbsp;/&nbsp;')+'</div><div><b>'+t(lang,'Із запропонованою правкою','With the proposed patch')+'</b>'+e(f['after_'+lang]).replace(' / ','&nbsp;/&nbsp;')+'</div></div>'
  content+=f'<div class="label">{t(lang,"Причина","Cause")}</div>'+p(f['cause_'+lang])
  content+=f'<div class="label">{t(lang,"Зміна","Change")}</div>'+p(f['fix_'+lang])
  content+=p(f['limit_'+lang],'limit')
  suite=proof.get(ident,{}).get('suite') if proof else None
  # Suite metadata is also present in candidate records after final staging.
  suite=candidate.get('suite',suite or 'test suite in candidate manifest')
  commands='node '+suite
  if ident=='F04':commands+='\nnode test/conflicts.js'
  content+=f'<p class="proof-line">{a(site["url"],t(lang,"Джерело бази","Baseline source"))} · {a(candidate['pull_request'],"PR #"+str(candidate['pr_number']))} · {a("https://github.com/resonance-null-backend/orunmila/commit/"+candidate['commit'],t(lang,"Коміт","Commit"))}<br><code>{e(commands).replace(chr(10),"<br>")}</code></p>'
  content+=f'<div class="branch mono">{e(candidate["branch"])}<br>{e(candidate["commit"])}</div>'
  out.append(sheet(lang,page,t(lang,'ЗНАХІДКА / ПРАВКА','FINDING / PATCH'),content,'finding'))
 registry=f'<h2>{t(lang,"Десять поданих PR","Ten submitted PRs")}</h2>'
 registry+=p(t(lang,'Знімок GitHub: ','GitHub snapshot: ')+LIVE['checked_at'][:19]+' UTC','mono')
 registry+='<table class="registry live"><thead><tr><th>ID</th><th>'+t(lang,'PR / коміт','PR / commit')+'</th><th>CI</th></tr></thead><tbody>'
 for f in COPY:
  c=C[f['id']]
  registry+=f'<tr><td>{f["id"]}</td><td>{a(c["pull_request"],"#"+str(c["pr_number"]))}<br><span class="mono">{c["commit"][:12]}</span></td><td><code>{e(c["ci"])}</code></td></tr>'
 registry+='</tbody></table>'
 registry+='<div class="callout">'+e(t(lang,'10 відкритих PR. 0 злиттів. CI кожної подачі має action_required. GitHub потребує дії перед виконанням цих перевірок.','10 open PRs. 0 merged. Every CI run reports action_required. GitHub requires action before these checks can execute.'))+'</div>'
 registry+=p(t(lang,'Архів pr-candidates.zip фіксує локальні перевірки review-04 до подачі. Знімок живих PR вкладений як live-pull-requests.json.','pr-candidates.zip records the local review-04 checks before submission. The live PR snapshot is embedded as live-pull-requests.json.'),'small')
 out.append(sheet(lang,14,t(lang,'ПОДАЧІ','SUBMISSIONS'),registry))
 limits=f'<h2>{t(lang,"Межі та походження","Limits and provenance")}</h2><div class="small">'
 for uk,en in [
 ('Результат охоплює вказану базу, десять комітів і описані контракти захоплення, збереження, повторного читання та рішення звіту. Пріоритети P1/P2 оцінюють наслідок помилки коректності.','The result covers the pinned base, ten commits and the described capture, storage, replay and reporting contracts. P1/P2 priorities assess the consequence of a correctness failure.'),
 ('GitHub-статус зафіксовано на час знімка. Подальші рев’ю, нові коміти й злиття перевіряються за прямими посиланнями PR. Раніше поданий #22 розглядається окремо від цієї десятки.','GitHub status is frozen at the snapshot time. Later reviews, commits and merges can be checked at the direct PR links. Earlier PR #22 is separate from this set of ten.'),
 ('Виходи gh у регресіях є офлайн зразками. Стан поданих PR та їхні SHA повторно зчитано з живого GitHub. Локальні гейти прив’язані до цих точних комітів.','Regression gh outputs are offline fixtures. Submitted PR status and SHAs were read back from live GitHub. Local gates are bound to those exact commits.'),
 ('Усі 45 пар гілок конфліктують у спільних файлах. Запропонований порядок злиття починається з F03. Автор відповідає за rebase, зведення коду й метаданих та перевірки наступних SHA.','All 45 branch pairs conflict in shared files. The proposed merge order begins with F03. The author owns rebases, code and metadata integration, and checks on subsequent SHAs.'),
 ]:limits+=p(t(lang,uk,en))
 limits+=p('F03 → F08 → F10 → F07 → F04 → F05 → F06 → F01 → F02 → F09','mono')
 limits+='</div><h3>'+t(lang,'Джерела та зв’язок','Sources and contact')+'</h3>'
 limits+=p('RevSheggs/orunmila / '+SHA,'mono')
 limits+=p(t(lang,'Apache-2.0 / пакет 1.1.1 / 5 грудня 2026','Apache-2.0 / package 1.1.1 / 5 December 2026'),'small')
 limits+=f'<p class="small">{a("https://github.com/RevSheggs/orunmila/tree/"+SHA,t(lang,"Перевірений upstream","Audited upstream"))}<br>{a("https://github.com/resonance-null-backend/orunmila",t(lang,"Форк із поданими комітами","Fork with submitted commits"))}<br>{a("mailto:resonancenull@proton.me","resonancenull@proton.me")}</p>'
 limits+=f'<p class="small">{a(PUBLIC,t(lang,"Запис аудиту та джерела","Audit record and sources"))}<br>{a(ZIP_URL,t(lang,"Завантажити ZIP із доказами","Download the evidence ZIP"))}</p>'
 attachment=V/'evidence/orunmila-review-04-ten-prs.zip'
 limits+=p('SHA-256 / pr-candidates.zip','label')+p(hashlib.sha256(attachment.read_bytes()).hexdigest(),'hash')
 out.append(sheet(lang,15,t(lang,'МЕЖІ / ПОХОДЖЕННЯ','LIMITS / PROVENANCE'),limits))
 return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>Orunmila audit / {lang}</title><style>{CSS}</style></head><body>'+''.join(out)+'</body></html>'
def main():
 args=argparse.ArgumentParser();args.add_argument('--draft',action='store_true');opt=args.parse_args()
 proof_path=V/'evidence/local-verification.json';proof=json.loads(proof_path.read_text()) if proof_path.exists() else {}
 if not opt.draft:
  assert len(proof)==10 and all(x['exit']==0 for x in proof.values()),'ten qualified coverage runs required'
  assert (V/'evidence/orunmila-review-04-ten-prs.zip').exists()
 OUT.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='rn-orunmila-print-',dir='/var/tmp') as temp,sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
  for lang in ['uk','en']:
   text=document(lang,proof,opt.draft);(OUT/f'orunmila-audit-{lang}.html').write_text(text)
   page=browser.new_page();page.set_content(text,wait_until='load');page.evaluate('document.fonts.ready')
   bad=page.locator('.sheet').evaluate_all('''s=>s.flatMap((x,i)=>{const a=x.querySelector('.content').getBoundingClientRect(),b=x.querySelector('footer').getBoundingClientRect();return a.bottom>b.top-8?[{page:i+1,excess:a.bottom-b.top+8}]:[]})''')
   if bad:raise ValueError((lang,bad))
   raw=Path(temp)/f'{lang}.pdf';page.pdf(path=raw,print_background=True,prefer_css_page_size=True,tagged=True,outline=True);page.close()
   with fitz.open(raw) as pdf:
    # Chromium's named anchors can point at the bottom of a printed sheet.
    # Keep the annotation identity, but make page navigation open at its top.
    for link_page in pdf:
     for item in link_page.get_links():
      if item.get('nameddest') and item.get('page', -1) >= 0:
       link_page.update_link({'xref': item['xref'], 'kind': fitz.LINK_GOTO, 'from': item['from'], 'page': item['page'], 'to': fitz.Point(0, 0), 'zoom': 0})
    assert len(pdf)==TOTAL,(lang,len(pdf))
    all_text=''
    for i,pdfpage in enumerate(pdf,1):
     words=pdfpage.get_text();all_text+=words
     assert f'{i:02} / {TOTAL:02}' in words,(lang,i)
     assert '\ufffd' not in words
     assert all(pdfpage.rect.contains(fitz.Rect(b[:4])) for b in pdfpage.get_text('blocks')),(lang,i,'bounds')
    assert ('Де губляться докази' in all_text.replace('\n',' ')) if lang=='uk' else 'Where evidence is lost' in all_text.replace('\n',' ')
    pdf.xref_set_key(pdf.pdf_catalog(), 'Lang', '(' + lang + ')')
    pdf.set_metadata({**pdf.metadata,'author':'Resonance Null Ø','title':t(lang,'Orunmila: аудит коректності','Orunmila: correctness audit'),'subject':'Ten submitted pull requests, exact heads and observed GitHub status','keywords':'Orunmila, correctness, evidence, audit, Resonance Null','creator':'Resonance Null / reproducible HTML publisher'})
    if not opt.draft:
     pdf.embfile_add('pr-candidates.zip',(V/'evidence/orunmila-review-04-ten-prs.zip').read_bytes(),filename='pr-candidates.zip',desc='Ten patch candidates, proofs and exact reproduction commands')
     pdf.embfile_add('local-verification.json',proof_path.read_bytes(),filename='local-verification.json',desc='Exact per-candidate gate verification')
     pdf.embfile_add('live-pull-requests.json',(V/'evidence/live-pull-requests.json').read_bytes(),filename='live-pull-requests.json',desc='Observed GitHub URLs, heads and workflow states')
    filename=('layout-' if opt.draft else '')+f'orunmila-audit-live-{lang}.pdf'
    pdf.save(OUT/filename,garbage=4,deflate=True)
    print(filename,len(pdf),'pages')
  browser.close()
if __name__=='__main__':main()
