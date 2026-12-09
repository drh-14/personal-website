(() => {
  // The underlying page is always visible; animations never set persistent styles.
  let observer;
  const active = new Map();
  const pending = new Set();
  let stopped = false;

  function stop() {
    stopped = true;
    if (observer) observer.disconnect();
    pending.clear();
    for (const animation of active.values()) animation.cancel();
    active.clear();
  }

  function animate(element, opacity, duration) {
    if (!element || element.contains(document.activeElement)) return;
    const animation = element.animate(
      [{ opacity, transform: 'translateY(8px)' }, { opacity: 1, transform: 'translateY(0)' }],
      { duration, easing: 'ease-out' }
    );
    active.set(element, animation);
    animation.onfinish = () => active.delete(element);
    animation.oncancel = () => active.delete(element);
  }

  try {
    if (!window.matchMedia || !window.IntersectionObserver) return;
    const preference = window.matchMedia('(prefers-reduced-motion: reduce)');
    if (preference.matches || !preference.addEventListener) return;
    preference.addEventListener('change', event => { if (event.matches) stop(); });
    document.addEventListener('focusin', event => {
      for (const [element, animation] of active) {
        if (element.contains(event.target)) animation.cancel();
      }
    });
    observer = new window.IntersectionObserver(entries => {
      if (stopped) return;
      try {
        for (const entry of entries) {
          if (!entry.isIntersecting || !pending.has(entry.target)) continue;
          pending.delete(entry.target);
          observer.unobserve(entry.target);
          animate(entry.target, 0.9, 600);
        }
      } catch {
        stop();
      }
    });
    for (const section of document.querySelectorAll('main section')) {
      if (section.getBoundingClientRect().top >= window.innerHeight) {
        pending.add(section);
        observer.observe(section);
      }
    }
    animate(document.querySelector('.hero'), 0.85, 1800);
  } catch {
    // Unsupported APIs or setup errors leave the unanimated page usable.
    stop();
  }
})();
