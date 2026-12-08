// DOM interaction test, not a visual/browser/accessibility acceptance test.
// Install jsdom in an approved test environment; this script never contacts the live state API.
const {JSDOM, VirtualConsole} = require('jsdom');
const fs = require('fs');
const path = require('path');
const assert = require('node:assert/strict');
const questions = JSON.parse(fs.readFileSync(path.join(__dirname, 'questions.json')));
const tabs = JSON.parse(fs.readFileSync(path.join(__dirname, 'walkthrough.json')));
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', error => errors.push(error.message));
let stored = {answers: {}, revision: 0, locked: false};
const dom = new JSDOM(fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8'), {
  url: 'http://workshop.test/', runScripts: 'dangerously', virtualConsole: vc,
  beforeParse(w) {
    w.HTMLElement.prototype.scrollIntoView = function() {};
    w.confirm = () => true;
    w.fetch = async (url, options) => {
      if (options?.body) {
        const payload = JSON.parse(options.body);
        stored = {...payload, locked: url.endsWith('/lock'), revision: stored.revision + 1};
      }
      return {ok: true, json: async () => JSON.parse(JSON.stringify(url.endsWith('/questions') ? questions : stored))};
    };
  }
});
const tick = () => new Promise(resolve => setTimeout(resolve, 20));
(async () => {
  await tick();
  const d = dom.window.document;
  assert.equal(d.querySelectorAll('[data-tab]').length, tabs.length, d.querySelector('#error').textContent + errors.join(';'));
  const phaseButtons = [...d.querySelectorAll('nav[aria-label="Original Claude and Kimi phases"] button')];
  assert.equal(phaseButtons.length, 22);
  phaseButtons.find(b => b.textContent.startsWith('P6 /')).click();
  assert.match(d.querySelector('iframe').srcdoc, /A rate cut on Friday/);
  assert.equal(d.querySelector('iframe').getAttribute('sandbox'), '');
  [...d.querySelectorAll('nav[aria-label="Original Claude and Kimi phases"] button')].find(b => b.textContent.startsWith('P7 /')).click();
  assert.equal((d.querySelector('iframe').srcdoc.match(/<svg /g) || []).length, 2);
  d.querySelector('[data-tab="s1"]').click();
  assert.match(d.querySelector('.paper pre').textContent, /SUBTOPIC/);
  assert.match(d.querySelector('.paper pre').textContent, /SUBHEADING/);
  for (const tab of tabs) {
    d.querySelector(`[data-tab="${tab.id}"]`).click();
    assert.match(d.querySelector('#content').textContent, /INPUT/);
    assert.match(d.querySelector('#content').textContent, /TOOLS & TECHNOLOGIES/);
    assert.match(d.querySelector('#content').textContent, /SIGN-OFF/);
    for (const field of d.querySelectorAll('#content fieldset')) {
      const radio = field.querySelector('input');
      radio.click();
      const textarea = field.querySelector('textarea');
      textarea.value = 'Owner suggestion for ' + radio.name;
      textarea.dispatchEvent(new dom.window.Event('input'));
    }
    if (tab.id === 's5') assert.equal(d.querySelectorAll('.svgbox svg').length, 3);

  }
  d.querySelector('#summarybutton').click();
  d.querySelector('#content input').click();
  assert.equal(d.querySelector('#lock').disabled, false);
  d.querySelector('#save').click();
  await tick();
  assert.equal(Object.keys(stored.answers).length, questions.length);
  d.querySelector('[data-tab="s1"]').click();
  assert.equal(d.querySelector('textarea').value, 'Owner suggestion for s1');
  d.querySelector('#lock').click();
  await tick();
  assert.equal(stored.locked, true);
  assert.equal(d.querySelector('fieldset').disabled, true);
  assert.equal(d.querySelector('#save').disabled, true);
  assert.deepEqual(errors, []);
  console.log('PASS: all revised tabs and requirement questions render, three visual blueprint wireframes exist, suggestions survive navigation and all responses save/lock in mock DOM. No live Owner state touched.');
  dom.window.close();
})().catch(error => {console.error(error); process.exitCode = 1; dom.window.close();});
