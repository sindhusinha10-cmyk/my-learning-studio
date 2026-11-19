// Run with NODE_PATH=<installation containing jsdom>/node_modules node this-file.
// DOM smoke only, NOT browser visual/AT/print acceptance.
const {JSDOM}=require('jsdom');
const fs=require('fs'),assert=require('assert');
const page=fs.readFileSync('work/researcher-2/chapter-phase-view/index.html','utf8');
const dom=new JSDOM(page,{runScripts:'dangerously'}),d=dom.window.document;
assert.equal(d.querySelectorAll('#rows tr').length,28);
assert.equal(d.querySelectorAll('#rows button[data-phase]').length,588);
assert.equal(d.querySelectorAll('#tree > details').length,28);
const filter=d.getElementById('filter');filter.value='H17';filter.dispatchEvent(new dom.window.Event('change'));
assert.equal(d.querySelectorAll('#rows tr').length,1);
assert.equal(d.querySelectorAll('#rows button[data-phase]').length,21);
filter.value='all';filter.dispatchEvent(new dom.window.Event('change'));
const input=d.getElementById('search');input.value='no-matching-chapter-xyz';input.dispatchEvent(new dom.window.Event('input'));
assert.equal(d.querySelectorAll('#rows tr').length,0);
input.value='H17';input.dispatchEvent(new dom.window.Event('input'));
assert.equal(d.querySelectorAll('#rows tr').length,1);
const dialog=d.getElementById('detail');dialog.showModal=()=>dialog.setAttribute('open','');dialog.close=()=>dialog.removeAttribute('open');
d.querySelector('#rows button').click();assert(dialog.hasAttribute('open'));
assert(d.getElementById('dialogtitle').textContent.includes('UNVERIFIED'));
d.getElementById('close').click();assert(!dialog.hasAttribute('open'));
assert(!d.querySelector('script[src],link[href],img[src^="http"]'));
console.log('PASS: 28 rows, 588 phase buttons, 28 chapter trees, filter, search, empty state, scoped evidence dialog, close, no external assets. DOM-only; native dialog behavior/browser rendering/AT/print NOT_RUN.');
dom.window.close();
