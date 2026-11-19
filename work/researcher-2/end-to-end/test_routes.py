"""Real Chromium tests against the pinned Next app with staged binding applied."""
import json, urllib.request, urllib.error, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path('work/researcher-2/end-to-end/evidence');OUT.mkdir(exist_ok=True)
base='http://127.0.0.1:3000'
slugs=['polity','history','economy','geography','language']
results={'environment':'Disposable archive of actual shared webapp plus additive Researcher2 binding. Not canonical integration.','browser':'Chromium from npm @sparticuz/chromium 153.0.0, driven by Python Playwright','http':[],'browser_checks':[]}
for path in ['/researcher-2']+['/researcher-2/'+x for x in slugs]+['/researcher-2/invalid','/subject/polity','/subject/history','/subject/economy','/subject/geography','/subject/english','/subject/language']:
 try:
  with urllib.request.urlopen(base+path,timeout=90) as r: code=r.status;data=r.read()
 except urllib.error.HTTPError as e:code=e.code;data=e.read()
 results['http'].append({'path':path,'status':code,'body_sha256':hashlib.sha256(data).hexdigest()})
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/tmp/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [1280,375]:
  context=browser.new_context(viewport={'width':width,'height':900},java_script_enabled=False)
  page=context.new_page()
  for slug in slugs:
   errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
   response=page.goto(base+'/researcher-2/'+slug,wait_until='networkidle',timeout=90000)
   page.locator('.r2-lesson').wait_for()
   assert response.status==200
   assert page.locator('.r2-lesson #lesson').inner_text().strip()
   assert page.locator('.r2-lesson svg title').count()==1
   assert page.locator('.r2-lesson details').count()==2
   summary=page.locator('.r2-lesson summary').first
   summary.focus();page.keyboard.press('Enter')
   opened=page.locator('.r2-lesson details').first.get_attribute('open') is not None
   assert opened
   overflow=page.evaluate('document.documentElement.scrollWidth > innerWidth')
   assert not overflow, f'{slug} horizontal page overflow at {width}'
   page.screenshot(path=str(OUT/f'{slug}-{width}.png'),full_page=True)
   results['browser_checks'].append({'slug':slug,'width':width,'javascript_enabled':False,'status':response.status,'keyboard_feedback_opened':opened,'page_overflow':overflow,'lesson_text_present':True,'svg_title_present':True,'page_errors':errors})
  context.close()
 context=browser.new_context(viewport={'width':1280,'height':900})
 page=context.new_page();page.goto(base+'/researcher-2');page.get_by_role('link',name='Administrative voice: preserve agency, modality and conditions').click();page.wait_for_url('**/researcher-2/language')
 results['index_navigation']='PASS with JavaScript enabled'
 page.emulate_media(media='print');page.pdf(path=str(OUT/'language-print.pdf'),format='A4',print_background=True)
 results['print']='Language A4 PDF emitted; visual proof requires review of actual PDF'
 browser.close()
(OUT/'ROUTE-AND-BROWSER-RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
