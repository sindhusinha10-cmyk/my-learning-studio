// DOM interaction smoke tests, not real-browser layout or accessibility certification.
const fs=require('fs'),path=require('path'),assert=require('assert');
const {JSDOM}=require(process.env.JSDOM_PATH||'jsdom');
const root=__dirname;
(async()=>{
const dom=new JSDOM(fs.readFileSync(path.join(root,'index.html'),'utf8'),{url:'http://localhost/',runScripts:'outside-only'});
const w=dom.window;let errors=[];w.addEventListener('error',e=>errors.push(e.message));
w.fetch=async p=>({ok:true,json:async()=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'))});
w.eval(fs.readFileSync(path.join(root,'app.js'),'utf8'));
const tick=()=>new Promise(r=>setTimeout(r,10));await tick();let checked=0;
assert.equal(w.document.querySelectorAll('[data-case]').length,5);
for(let c=0;c<5;c++){
 w.document.querySelector(`[data-case="${c}"]`).click();
 for(let s=0;s<6;s++){
  w.document.querySelector(`[data-stage="${s}"]`).click();await tick();
  assert(w.document.querySelector('#panel').textContent.trim().length>200);
  let ids=[...w.document.querySelectorAll('[id]')].map(e=>e.id);assert.equal(ids.length,new Set(ids).size,'duplicate ids');
  for(const svg of w.document.querySelectorAll('svg')){
   assert.equal(svg.getAttribute('role'),'img');
   for(const id of svg.getAttribute('aria-labelledby').split(' '))assert(w.document.getElementById(id));
   const parsed=new w.DOMParser().parseFromString(svg.outerHTML,'image/svg+xml');assert.equal(parsed.querySelectorAll('parsererror').length,0);
  }
  if(s===5){assert(w.document.querySelector('details'));assert(w.document.querySelector('svg'));}
  checked++;
 }
}
assert.deepEqual(errors,[]);
const result={status:'PASS',views_checked:checked,checks:'Five subject switches, six stages each, content present, unique DOM IDs, SVG naming references and XML parsing, final lesson answer controls.',limits:'JSDOM only. No real-browser layout, print pagination, clipboard permission, download interaction, screen-reader or academic review.'};
fs.writeFileSync(path.join(root,'dom-results.json'),JSON.stringify(result,null,2)+'\n');console.log(result);w.close();
})().catch(e=>{console.error(e);process.exit(1)});
