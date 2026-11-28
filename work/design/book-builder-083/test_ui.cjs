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
  assert.equal(d.querySelectorAll('[data-tab]').length, 20, d.querySelector('#error').textContent + errors.join(';'));
  assert.match(d.querySelector('.paper pre').textContent, /SUBTOPIC/);
  assert.match(d.querySelector('.paper pre').textContent, /SUBHEADING/);
  for (const tab of tabs) {
    d.querySelector(`[data-tab="${tab.id}"]`).click();
    assert.match(d.querySelector('#content').textContent, /INPUT/);
    assert.match(d.querySelector('#content').textContent, /TOOLS & TECHNOLOGIES/);
    assert.match(d.querySelector('#content').textContent, /SIGN-OFF/);
    const radio = d.querySelector('#content input');
    radio.click();
    const textarea = d.querySelector('#content textarea');
    textarea.value = 'Owner suggestion for ' + tab.id;
    textarea.dispatchEvent(new dom.window.Event('input'));
  }
  d.querySelector('#summarybutton').click();
  d.querySelector('#content input').click();
  assert.equal(d.querySelector('#lock').disabled, false);
  d.querySelector('#save').click();
  await tick();
  assert.equal(Object.keys(stored.answers).length, 21);
  d.querySelector('[data-tab="s1"]').click();
  assert.equal(d.querySelector('textarea').value, 'Owner suggestion for s1');
  d.querySelector('#lock').click();
  await tick();
  assert.equal(stored.locked, true);
  assert.equal(d.querySelector('fieldset').disabled, true);
  assert.equal(d.querySelector('#save').disabled, true);
  assert.deepEqual(errors, []);
  console.log('PASS: 20 tabs render, full skeleton visible, per-tab feedback survives navigation, 21 decisions save and lock in mock DOM. No live Owner state touched.');
  dom.window.close();
})().catch(error => {console.error(error); process.exitCode = 1; dom.window.close();});
