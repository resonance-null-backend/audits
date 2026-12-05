from pathlib import Path
import json,hashlib,re,subprocess
import fitz
from PIL import Image,ImageDraw
r=Path(__file__).parent.parent.resolve();out=r/'quality';out.mkdir(exist_ok=True)
rows=json.loads((r/'evidence/candidates.json').read_text());required={c['pull_request'] for c in rows};report={}
for lang in ['uk','en']:
 pdf=r/'booklets'/f'orunmila-audit-live-{lang}.pdf';doc=fitz.open(pdf);text='\n'.join(p.get_text() for p in doc)
 assert len(doc)==15 and doc.xref_get_key(doc.pdf_catalog(),'Lang')[1]==lang
 assert not any(s in text for s in ['No new PR has been submitted','0 new PRs opened','Нові PR ще не подані','LAYOUT PROOF','VALIDATION IN PROGRESS'])
 cyr=len(re.findall(r'[А-Яа-яІіЇїЄєҐґ]',text));assert cyr>5000 if lang=='uk' else cyr==0,(lang,cyr)
 assert '\ufffd' not in text
 assert set(doc.embfile_names())=={'pr-candidates.zip','local-verification.json','live-pull-requests.json'}
 for name in doc.embfile_names():assert doc.embfile_get(name)==(r/'evidence'/('orunmila-review-04-ten-prs.zip' if name=='pr-candidates.zip' else name)).read_bytes()
 urls=set();destinations=[]
 for n,page in enumerate(doc):
  assert all(page.rect.contains(fitz.Rect(b[:4])) for b in page.get_text('blocks')),(lang,n,'bounds')
  for l in page.get_links():
   if l['kind']==fitz.LINK_URI:urls.add(l['uri'])
   if l['kind']==fitz.LINK_GOTO:
    assert 0<=l['page']<len(doc)
    if n==1:destinations.append(l['page'])
 assert required<=urls,(lang,required-urls)
 assert destinations==list(range(3,13))
 for i,c in enumerate(rows):
  ftext=doc[i+3].get_text();assert c['id'] in ftext and c['commit'] in ftext
  assert c['pull_request'] in {l.get('uri') for l in doc[i+3].get_links()}
 assert all(word in doc[7].get_text() for word in ['OPEN','CLOSED','MERGED','updated'])
 assert '720' in doc[11].get_text()
 assert 'node test/conflicts.js' in doc[6].get_text()
 assert '100%' in doc[2].get_text() and ('Sentinel enabled' in doc[2].get_text() if lang=='en' else 'увімкненим Sentinel' in doc[2].get_text())
 assert 'https://raw.githubusercontent.com/resonance-null-backend/audits/main/orunmila/2026-12-05/evidence/orunmila-review-04-ten-prs.zip' in urls
 images=out/lang;images.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','1100','-png',str(pdf),str(images/'page')],capture_output=True,check=True)
 pages=sorted(images.glob('page-*.png'));assert len(pages)==15
 contacts=[]
 for start in range(0,len(pages),6):
  group=pages[start:start+6];canvas=Image.new('RGB',(1020,750*((len(group)+1)//2)),'#d7d4ce');draw=ImageDraw.Draw(canvas)
  for i,name in enumerate(group):
   image=Image.open(name).convert('RGB');image.thumbnail((500,720));x=(i%2)*510+(510-image.width)//2;y=(i//2)*750+23
   canvas.paste(image,(x,y));draw.text(((i%2)*510+8,(i//2)*750+5),f'{lang} / {start+i+1:02}',fill='black')
  name=out/f'{lang}-pages-{start+1:02}-{start+len(group):02}.png';canvas.save(name);contacts.append(str(name))
 report[lang]={'pages':len(doc),'cyrillic_characters':cyr,'links':len(urls),'required_live_prs':len(required),'attachments':doc.embfile_names(),'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'contact_sheets':contacts,'logical_checks':'passed','visual_review':'pending'}
(out/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
