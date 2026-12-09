const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const code = fs.readFileSync('motion.js', 'utf8');
function setup(options = {}) {
  const animations = [], listeners = {}, observed = new Set();
  const media = {matches: !!options.reduced, addEventListener(type, fn) { if (options.mediaError) throw Error('media'); listeners.change = fn; }};
  const make = (top, name) => ({name, getBoundingClientRect: () => ({top, bottom: top + 100}), contains: el => el && el.owner === name,
    animate(frames, timing) { if (options.animateError) throw Error('animation'); const animation = {frames, timing, canceled: false, cancel() { this.canceled = true; }}; animations.push({element: this, animation}); return animation; }});
  const hero = make(0, 'hero'), visible = make(100, 'visible'), below = make(900, 'below');
  let observer;
  class Observer { constructor(callback) { if (options.observerError) throw Error('observer'); this.callback = callback; observer = this; } observe(el) { if (options.observeError) throw Error('observe'); observed.add(el); } unobserve(el) { observed.delete(el); } disconnect() { observed.clear(); } }
  const document = {activeElement: options.focused ? {owner: options.focused} : null, querySelector: () => hero, querySelectorAll: () => [visible, below], addEventListener: (type, fn) => listeners[type] = fn};
  const window = {innerHeight: 800, matchMedia: () => media};
  if (!options.unsupported) window.IntersectionObserver = Observer;
  vm.runInNewContext(code, {document, window});
  return {hero, visible, below, animations, observed, observer, media, listeners, document};
}
{
  const s = setup(); assert.equal(s.animations.length, 1); assert.equal(s.animations[0].element, s.hero);
  assert.equal(s.animations[0].animation.frames[0].opacity, 0.85); assert.equal(s.animations[0].animation.frames[0].transform, 'translateY(8px)'); assert.equal(s.animations[0].animation.timing.duration, 1800); assert.equal(s.animations[0].animation.timing.easing, 'ease-out');
  assert(!s.observed.has(s.visible)); assert(s.observed.has(s.below));
  s.observer.callback([{target: s.below, isIntersecting: false}]); assert.equal(s.animations.length, 1);
  s.observer.callback([{target: s.below, isIntersecting: true}]); assert.equal(s.animations.length, 2); assert.equal(s.animations[1].animation.frames[0].opacity, 0.9); assert.equal(s.animations[1].animation.frames[0].transform, 'translateY(8px)'); assert.equal(s.animations[1].animation.timing.duration, 600); assert.equal(s.animations[1].animation.timing.easing, 'ease-out'); assert(!s.observed.has(s.below));
  s.observer.callback([{target: s.below, isIntersecting: true}]); assert.equal(s.animations.length, 2);
}
{ const s = setup({reduced: true}); assert.equal(s.animations.length, 0); assert.equal(s.observed.size, 0); }
{ const s = setup(); s.observer.callback([{target: s.below, isIntersecting: true}]); s.media.matches = true; s.listeners.change({matches: true}); assert(s.animations.every(a => a.animation.canceled)); assert.equal(s.observed.size, 0); }
{ const s = setup({focused: 'below'}); s.observer.callback([{target: s.below, isIntersecting: true}]); assert.equal(s.animations.length, 1); }
{ const s = setup(); s.observer.callback([{target: s.below, isIntersecting: true}]); s.listeners.focusin({target: {owner: 'below'}}); assert(s.animations[1].animation.canceled); }
for (const option of ['unsupported', 'observerError', 'observeError', 'mediaError', 'animateError']) { const s = setup({[option]: true}); assert.equal(s.observed.size, 0, option); assert(s.animations.every(a => a.animation.canceled), option); }
console.log('Motion behavior tests passed');
