// The directory serves index.html (Simplified Chinese). Other languages use explicit URLs.
(() => {
  // Keep the section when switching languages, including after in-page navigation.
  function updateLinks() {
    for (const link of document.querySelectorAll('.lang a')) {
      link.hash = location.hash;
    }
  }
  updateLinks();
  window.addEventListener('hashchange', updateLinks);

  // Native disclosure and links remain usable when scripts are disabled.
  const picker = document.querySelector('.language-picker');
  if (!picker) return;
  const trigger = picker.querySelector('summary');
  const links = Array.from(picker.querySelectorAll('a'));
  function dismiss(event) {
    if (!picker.contains(event.target)) picker.open = false;
  }
  document.addEventListener('click', dismiss);
  document.addEventListener('focusin', dismiss);
  window.addEventListener('pageshow', event => { if (event.persisted) picker.open = false; });
  picker.addEventListener('keydown', event => {
    if (event.key === 'Escape' && picker.open) {
      picker.open = false;
      trigger.focus();
      return;
    }
    if (!['ArrowDown', 'ArrowUp'].includes(event.key)) return;
    event.preventDefault();
    picker.open = true;
    const step = event.key === 'ArrowDown' ? 1 : -1;
    const index = links.indexOf(event.target);
    const start = step === 1 ? 0 : links.length - 1;
    links[index < 0 ? start : (index + step + links.length) % links.length].focus();
  });
})();

// Shared mobile navigation on the four home pages and twelve documents.
function toggleNav(open) {
  const button = document.querySelector('.burger');
  document.querySelector('#navigation').classList.toggle('open', open);
  button.setAttribute('aria-expanded', String(open));
  button.textContent = open ? '×' : '☰';
  if (open) document.querySelector('.language-picker').open = false;
}

if (document.querySelector('.burger')) {
  document.addEventListener('click', event => {
    if (!event.target.closest('.burger')) toggleNav(false);
  });
  document.addEventListener('keydown', event => {
    const button = document.querySelector('.burger');
    if (event.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') {
      toggleNav(false);
      button.focus();
    }
  });
  window.addEventListener('pageshow', event => { if (event.persisted) toggleNav(false); });
}
