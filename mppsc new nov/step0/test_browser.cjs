// Real Chromium + real Python native/OCR jobs using authored isolated PDFs only.
const fs=require('fs'),os=require('os'),path=require('path'),assert=require('node:assert/strict');
const {spawn}=require('child_process');const {chromium:pw}=require('playwright-core');const cm=require('@sparticuz/chromium'),chromium=cm.default||cm;
const root=__dirname,temp=fs.mkdtempSync(path.join(os.tmpdir(),'step0-browser-'));let browser,server;
const script=`import sys;sys.path.insert(0,${JSON.stringify(root)});from pathlib import Path;from http.server import ThreadingHTTPServer;from test_step0 import native_pdf,scan_pdf;from server import Store,build_handler;p=Path(${JSON.stringify(temp)});s=p/'sources';s.mkdir();native_pdf(s/'A Native Book.pdf');scan_pdf(s/'B Scanned Book.pdf');(s/'C Broken Book.pdf').write_bytes(b'broken');store=Store([s],p/'runtime',1);store.scan();http=ThreadingHTTPServer(('127.0.0.1',0),build_handler(store));print(http.server_port,flush=True);http.serve_forever()`;
(async()=>{
 server=spawn('python',['-u','-c',script],{env:process.env,stdio:['ignore','pipe','pipe']});let err='';server.stderr.on('data',d=>err+=d);
 const port=await new Promise((resolve,reject)=>{server.stdout.once('data',d=>resolve(Number(String(d).trim())));server.once('exit',c=>reject(Error(c+' '+err)))});
 browser=await pw.launch({executablePath:await chromium.executablePath(),args:chromium.args.filter(a=>!['--disable-web-security','--allow-running-insecure-content','--disable-site-isolation-trials'].includes(a)),env:{...process.env,LD_LIBRARY_PATH:['/tmp/al2023/lib',process.env.LD_LIBRARY_PATH].filter(Boolean).join(':')},headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1050}}),base=`http://127.0.0.1:${port}`,errors=[];page.on('pageerror',e=>errors.push(e.message));await page.goto(base);await page.locator('.book').first().waitFor();assert.equal(await page.locator('.book').count(),3);
 assert.equal(await page.locator('#m-ready').innerText(),'0');
 await page.locator('#subject').selectOption('modern');assert.equal(await page.locator('.book').count(),0);await page.locator('#subject').selectOption('all');assert.equal(await page.locator('.book').count(),3);
 let request=await page.request.post(base+'/api/scan',{data:{}});assert.equal(request.status(),403);
 request=await page.request.get(base+'/api/artifact?job=../../etc/passwd&kind=md');assert.equal(request.status(),404);
 await page.locator('#inspect').click();await page.getByText('Inspection finished; no Markdown generated',{exact:true}).waitFor({timeout:30000});
 assert.equal(await page.locator('#m-ready').innerText(),'0');await page.locator('#convert').click();await page.locator('#read-md').waitFor({timeout:30000});assert.equal(await page.locator('[data-tab="markdown"]').getAttribute('class'),'active');
 assert.equal(await page.locator('#m-ready').innerText(),'1');await page.locator('[data-tab="markdown"]').click();await page.locator('pre').filter({hasText:'Step zero native text fixture page 1'}).waitFor();
 const native=await page.locator('pre').innerText();assert(native.indexOf('page 1.')<native.indexOf('page 2.'));
 let dl=await page.request.get(base+(await page.getByRole('link',{name:'Download full Markdown',exact:true}).getAttribute('href')));assert.equal(dl.status(),200);assert.match(await dl.text(),/GENERATED_UNREVIEWED/);
 await page.locator('[data-tab="backup"]').click();await page.getByText('Original PDF backup: verified',{exact:true}).waitFor();await page.getByText('Markdown backup: verified',{exact:true}).waitFor();
 await page.locator('.book').filter({hasText:'B Scanned Book'}).click();await page.locator('#engine').selectOption('rapidocr');await page.locator('#convert').click();await page.locator('#read-md').waitFor({timeout:60000});
 assert.equal(await page.locator('#m-ready').innerText(),'2');await page.locator('[data-tab="markdown"]').click();await page.locator('pre').filter({hasText:'Readable English text'}).waitFor();assert((await page.locator('pre').innerText()).replace(/\s/g,'').includes('LOCALOCRTESTPAGE1'));
 const state=await (await page.request.get(base+'/api/state')).json();let scan=state.books.find(b=>b.title==='B Scanned Book');assert.equal(scan.md.page_workers.length,2);assert.equal(new Set(scan.md.page_workers.map(w=>w.pid)).size,2);
 const shots=process.env.STEP0_SCREENSHOTS;if(shots){fs.mkdirSync(shots,{recursive:true});await page.screenshot({path:path.join(shots,'ocr-result-desktop.png')})}
 await page.locator('#language').selectOption('hin+eng');await page.locator('#convert').click();await page.getByText(/OCR engine unavailable for selected language/).first().waitFor({timeout:30000});assert.equal(await page.locator('#m-ready').innerText(),'2');
 await page.locator('.book').filter({hasText:'C Broken Book'}).click();await page.locator('#convert').click();await page.locator('.notice.error').first().waitFor({timeout:30000});
 await page.locator('.book').filter({hasText:'A Native Book'}).click();await page.reload();await page.locator('.book').first().waitFor();assert.equal(await page.locator('#m-ready').innerText(),'2');
 await page.setViewportSize({width:390,height:844});await page.locator('[data-tab="markdown"]').click();await page.locator('pre').waitFor();assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));if(shots)await page.screenshot({path:path.join(shots,'native-mobile.png')});
 assert.deepEqual(errors,[]);console.log('PASS Chromium: actual book inventory; inspect-only; native MD; verified backups; real 2-process OCR; downloads; unsupported Hindi error; corrupt PDF error; version retention; reload; same-origin write protection; no page overflow at 390px. Isolated authored fixtures, no Owner books accepted.');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(async()=>{if(browser)await browser.close();if(server)server.kill('SIGTERM');fs.rmSync(temp,{recursive:true,force:true})});
