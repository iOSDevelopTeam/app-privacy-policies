const $ = (q) => document.querySelector(q),
  all = (q) => [...document.querySelectorAll(q)],
  modal = $('dialog');
const mobile = matchMedia('(max-width:800px),(max-height:560px)'),
  reduce = matchMedia('(prefers-reduced-motion:reduce)');
const shots = [
  'home',
  'library',
  'reader',
  'note',
  'notebook',
  'stats',
  'annual',
];
const locale = document.documentElement.lang;
const lang = ['zh-CN', 'zh-Hant', 'en', 'ja'].indexOf(locale);
const copy = JSON.parse($('#screens').textContent);
const tr = () => copy,
  img = (k) =>
    'assets/' + (locale === 'zh-CN' ? 'zh-Hans' : locale) + '-' + k + '.webp';
let step = 0,
  card = 0,
  frame = 0;
function headline(str) {
  return lang < 2 ? str.replace(/^(.+?，)(.+)$/, '$1<span>$2</span>') : str;
}
const groups = [[0, 1, 2], [3], [4], [5, 6]],
  station = (i) => groups.findIndex((g) => g.includes(i));
const selected = [0, 3, 4, 5];
function mountains(id) {
  let seed = 180;
  const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  let svg =
    '<svg class="scape" viewBox="0 0 1440 500" preserveAspectRatio="none" aria-hidden="true"><defs><filter id="grain' +
    id +
    '"><feTurbulence baseFrequency=".46" numOctaves="3" stitchTiles="stitch"/></filter><linearGradient id="mist' +
    id +
    '" x2="0" y2="1"><stop offset="0" stop-color="#f7f5ed" stop-opacity="0"/><stop offset=".87" stop-color="#f7f5ed" stop-opacity=".72"/></linearGradient><linearGradient id="lake' +
    id +
    '" x2="0" y2="1"><stop stop-color="#ccdcd1"/><stop offset="1" stop-color="#f5f2e6"/></linearGradient></defs><circle class="sun" cx="1090" cy="161" r="39" fill="#d57d5b"/>';
  ['#dce2d8', '#c1cec1', '#9eafa3', '#819b90', '#486f65', '#214e46'].forEach(
    (c, i) => {
      let d = 'M0 500',
        v = 0;
      for (let x = 0; x <= 1440; x += 3) {
        v = 0.91 * v + (rand() - 0.5) * 7;
        let y =
          315 +
          i * 31 -
          Math.pow(Math.abs(x - 720) / 720, 0.85) * (225 - i * 5) +
          (Math.sin(x / 66 + i * 3) * 34 + Math.sin(x / 28 + i) * 13 + v) *
            (Math.abs(x - 720) / 740 + 0.21);
        d += 'L' + x + ' ' + Math.round(y);
      }
      svg += '<path fill="' + c + '" d="' + d + 'L1440 500Z"/>';
      if (i < 5)
        svg +=
          '<rect y="' +
          (156 + i * 34) +
          '" width="1440" height="194" fill="url(#mist' +
          id +
          ')"/>';
    },
  );
  svg +=
    '<path fill="url(#lake' +
    id +
    ')" d="M0 392 Q400 369 700 367T1440 385V500H0Z"/>';
  for (let i = 0; i < 135; i++) {
    let x = rand() * 1440,
      y = 375 + rand() * 125;
    svg +=
      '<path stroke="#63877e" opacity=".22" d="M' +
      x +
      ' ' +
      y +
      'h' +
      rand() * 95 +
      '"/>';
  }
  for (let i = 0; i < 55; i++) {
    let w = rand() * 70;
    svg +=
      '<path stroke="#fff6df" stroke-width="1.7" opacity=".72" d="M' +
      (1080 - w / 2 + rand() * 76 - 38) +
      ' ' +
      (382 + rand() * 104) +
      'h' +
      w +
      '"/>';
  }
  for (let i = 0; i < 5; i++)
    svg +=
      '<path d="M0 0q8 -2 14 5q6 -9 16 -8" transform="translate(' +
      (274 + i * 37) +
      ' ' +
      (172 + Math.sin(i * 1.3) * 19) +
      ') scale(' +
      (rand() * 0.45 + 0.4) +
      ')" fill="none" stroke="#34534a" stroke-width="2"/>';
  return (
    svg +
    '<g fill="#1a4037" transform="translate(765,414)"><path d="M-58 -4Q0 4 60 -5L44 5H-43Z M0 -10V-82Q50 -33 38 -11Z M-4 -10V-62L-28 -10Z"/><path d="M0 -5V-88" stroke="#1a4037" stroke-width="2"/><path stroke="#38564c" opacity=".4" d="M-38 11h78M-24 16h51M-28 20h31M-14 25h36M-11 30h14M-8 37h26M-10 44h18"/></g><rect width="1440" height="500" opacity=".067" filter="url(#grain' +
    id +
    ')"/></svg>'
  );
}

function enlarge(image) {
  $('dialog img').src = image.src;
  $('dialog img').alt = image.alt;
  modal.showModal();
  document.body.style.overflow = 'hidden';
}
modal.onclose = () => (document.body.style.overflow = '');
modal.onclick = (e) => {
  if (e.target === modal) modal.close();
};
function swipe(el, fn) {
  let x, y;
  el.addEventListener(
    'touchstart',
    (e) => {
      x = e.touches[0].clientX;
      y = e.touches[0].clientY;
    },
    { passive: true },
  );
  el.addEventListener(
    'touchend',
    (e) => {
      let dx = x - e.changedTouches[0].clientX,
        dy = y - e.changedTouches[0].clientY;
      if (Math.abs(dx) > 42 && Math.abs(dx) > Math.abs(dy) * 1.3)
        fn(Math.sign(dx));
    },
    { passive: true },
  );
}
function turn(i) {
  card = (i + 3) % 3;
  all('.card').forEach((b, j) => {
    b.className = 'card ' + ['front', 'right', 'left'][(j - card + 3) % 3];
    b.tabIndex = j === card ? 0 : -1;
  });
  all('.tools button').forEach((b, j) =>
    b.setAttribute('aria-pressed', j === card),
  );
  $('.pager span').textContent = '0' + (card + 1) + ' / 03';
}
// Four scroll stops share seven screenshots. The last choice in each stop is remembered.
function travel() {
  return Math.max(1, $('#read').offsetHeight - $('.tour').offsetHeight);
}
function center(i, b) {
  const y =
    $('#read').getBoundingClientRect().top + scrollY - $('header').offsetHeight;
  scrollTo({ top: y + (travel() * station(i)) / 3, behavior: b });
}
function go(i) {
  i = (i + 7) % 7;
  if (!mobile.matches && station(step) !== station(i)) center(i, 'instant');
  select(i);
}
function select(i) {
  step = i;
  const t = tr(),
    k = station(i);
  selected[k] = i;
  all('.chapters button').forEach((b, j) =>
    b.setAttribute('aria-pressed', j === k),
  );
  $('.story .num').textContent =
    '0' + (k + 1) + ' / 04　' + all('.chapters button')[k].textContent;
  $('.story h2').innerHTML = headline(t.steps[i][0]);
  $('.story p').textContent = t.steps[i][1];
  all('.subtabs button').forEach((b, n) => {
    b.hidden = station(n) !== k || groups[k].length < 2;
    b.setAttribute('aria-pressed', i === n);
  });
  const picture = $('.phone img');
  picture.src = img(shots[i]);
  picture.classList.remove('reveal');
  void picture.offsetWidth;
  picture.classList.add('reveal');
  picture.alt = t.tabs[i] + ' · ' + t.steps[i][0];
  $('.phone').ariaLabel = t.zoom + ' · ' + t.tabs[i];
  $('.mobileTour span').textContent = t.tabs[i] + '　' + (i + 1) + ' / 7';
}
function update() {
  frame = 0;
  const h = $('header').offsetHeight,
    r = $('#read').getBoundingClientRect();
  if (!mobile.matches && r.top < innerHeight && r.bottom > h) {
    const next = Math.min(
      3,
      Math.max(0, Math.round(((h - r.top) * 3) / travel())),
    );
    if (next !== station(step)) select(selected[next]);
  }
  if (!reduce.matches) {
    const dy = Math.min(scrollY, innerHeight);
    $('.hero .scape').style.translate = '0 ' + dy * 0.11 + 'px';
    $('.hero .scape g').style.translate = dy * 0.07 + 'px 0';
  }
}
function fitSun() {
  all('.scape').forEach((svg) => {
    const sun = svg.querySelector('.sun'),
      r = svg.getBoundingClientRect();
    const ratio = (r.height * 2.88) / r.width;
    sun.setAttribute(
      'transform',
      'translate(1090 161) scale(' +
        Math.min(1, ratio) +
        ' ' +
        Math.min(1, 1 / ratio) +
        ') translate(-1090 -161)',
    );
  });
}
function queue() {
  if (!frame) frame = requestAnimationFrame(update);
}
addEventListener('scroll', queue, { passive: true });
addEventListener('resize', () => {
  fitSun();
  queue();
});
document.addEventListener('keydown', (e) => {
  if (modal.open || e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    let dir = e.key === 'ArrowRight' ? 1 : -1;
    if (e.target.closest('#studio')) turn(card + dir);
    if (e.target.closest('#read')) go(step + dir);
  }
});

$('.hero').insertAdjacentHTML('beforeend', mountains('start'));
$('.finish').insertAdjacentHTML('beforeend', mountains('end'));
swipe($('.tour'), (d) => go(step + d));
swipe($('.stack'), (d) => turn(card + d));
const params = new URLSearchParams(location.search);
// Explicit language links preserve the reader and card selection across pages.
const initial = Number(params.get('screen'));
select(Number.isInteger(initial) && initial >= 0 && initial < 7 ? initial : 0);
turn(
  [1, 2].includes(Number(params.get('card'))) ? Number(params.get('card')) : 0,
);
fitSun();
function restoreTour() {
  if (
    location.hash === '#read' &&
    params.has('screen') &&
    initial >= 0 &&
    initial < 7 &&
    Number.isInteger(initial)
  ) {
    select(initial);
    if (!mobile.matches) center(initial, 'instant');
  }
  update();
}
window.addEventListener('pageshow', (e) => {
  if (!e.persisted) restoreTour();
});
const picker = $('.language-picker');
function syncLinks() {
  const sections = all('main>section').filter(
    (s) => s.getBoundingClientRect().top <= innerHeight * 0.42,
  );
  const current = sections.at(-1)?.id || 'opening';
  for (const link of all('.lang a')) {
    const url = new URL(link.href);
    url.searchParams.set('screen', step);
    url.searchParams.set('card', card);
    url.hash =
      location.hash === '#updates' &&
      $('#updates').getBoundingClientRect().top < innerHeight
        ? 'updates'
        : current;
    link.href = url.href;
  }
}
picker.addEventListener('toggle', () => {
  if (picker.open) syncLinks();
});
picker.addEventListener(
  'click',
  (e) => {
    if (e.target.closest('a')) syncLinks();
  },
  true,
);
