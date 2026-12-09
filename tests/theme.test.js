const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const code = fs.readFileSync('theme.js', 'utf8');
function setup({stored = null, dark = false, storageFails = false} = {}) {
  const attrs = {}; const listeners = {}; let saved = stored;
  const button = {hidden: true, setAttribute: (k, v) => attrs[k] = v, addEventListener: (k, f) => listeners[k] = f};
  const root = {dataset: {}};
  const media = {matches: dark, addEventListener: (k, f) => listeners.system = f};
  const localStorage = {getItem() { if (storageFails) throw Error('denied'); return saved; }, setItem(k, v) { if (storageFails) throw Error('denied'); saved = v; }};
  vm.runInNewContext(code, {document: {documentElement: root, querySelector: () => button}, window: {matchMedia: () => media, localStorage}});
  return {root, button, attrs, listeners, media, saved: () => saved};
}
{
  const s = setup(); assert.equal(s.button.hidden, false); assert.equal(s.root.dataset.theme, undefined); assert.match(s.attrs['aria-label'], /dark/i);
  s.media.matches = true; s.listeners.system({matches: true}); assert.equal(s.root.dataset.theme, undefined); assert.match(s.attrs['aria-label'], /light/i);
  s.listeners.click(); assert.equal(s.root.dataset.theme, 'light'); assert.equal(s.saved(), 'light');
  s.media.matches = false; s.listeners.system({matches: false}); assert.equal(s.root.dataset.theme, 'light');
}
{
  const s = setup({stored: 'dark'}); assert.equal(s.root.dataset.theme, 'dark'); assert.match(s.attrs['aria-label'], /light/i);
  s.listeners.click(); assert.equal(s.root.dataset.theme, 'light'); assert.equal(s.saved(), 'light');
}
{
  const s = setup({storageFails: true, dark: true}); assert.equal(s.root.dataset.theme, undefined); s.listeners.click(); assert.equal(s.root.dataset.theme, 'light');
}
{
  const s = setup({stored: 'invalid'}); assert.equal(s.root.dataset.theme, undefined);
}
console.log('Theme behavior tests passed');
