(() => {
  const button = document.querySelector('.theme-toggle');
  const root = document.documentElement;
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  let selected = null;

  try {
    const saved = window.localStorage.getItem('theme');
    if (saved === 'light' || saved === 'dark') selected = saved;
  } catch {
    // The site still follows the device when storage is unavailable.
  }

  function update() {
    if (selected) root.dataset.theme = selected;
    else delete root.dataset.theme;
    const dark = selected ? selected === 'dark' : system.matches;
    button.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
  }

  button.addEventListener('click', () => {
    const dark = selected ? selected === 'dark' : system.matches;
    selected = dark ? 'light' : 'dark';
    try {
      window.localStorage.setItem('theme', selected);
    } catch {
      // Keep the choice for this page even if it cannot be saved.
    }
    update();
  });
  system.addEventListener('change', update);
  update();
  button.hidden = false;
})();
