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
const words = [
  [
    '一日墨读',
    '晨雾',
    '白昼',
    '暮色',
    '月下',
    '破晓',
    '制作书摘',
    '摘录',
    '署名或书名',
    '晨山',
    '暮霞',
    '夜泊',
    '横排',
    '竖排',
    '宋体',
    '黑体',
    '钤印',
    '保存 PNG',
    '仅在本机制作，文字不会上传。',
    '雨停以后，巷子里只剩下屋檐在慢慢地数时间。',
    '雨后的渡口',
    '暂停动效',
    '播放动效',
    '请输入摘录',
    '已生成图片',
    '重置',
    '下载失败，请重试',
    '墨',
  ],
  [
    '一日墨讀',
    '晨霧',
    '白晝',
    '暮色',
    '月下',
    '破曉',
    '製作書摘',
    '摘錄',
    '署名或書名',
    '晨山',
    '暮霞',
    '夜泊',
    '橫排',
    '直排',
    '明體',
    '黑體',
    '蓋章',
    '儲存 PNG',
    '僅在此裝置製作，文字不會上傳。',
    '雨停以後，巷子裡只剩下屋簷在慢慢地數時間。',
    '雨後的渡口',
    '暫停動效',
    '播放動效',
    '請輸入摘錄',
    '已產生圖片',
    '重設',
    '下載失敗，請重試',
    '墨',
  ],
  [
    'A day with InkReads',
    'Dawn',
    'Daylight',
    'Dusk',
    'Moonlight',
    'First light',
    'Make a card',
    'Passage',
    'Author or title',
    'Mist',
    'Sunset',
    'Night',
    'Portrait',
    'Landscape',
    'Serif',
    'Sans',
    'Seal',
    'Save PNG',
    'Your text stays on this device.',
    'After the rain, only the eaves kept counting the seconds.',
    'After the Rain',
    'Pause motion',
    'Play motion',
    'Enter a passage',
    'Image created',
    'Reset',
    'Download failed. Try again.',
    '墨',
  ],
  [
    '墨読の一日',
    '朝霧',
    '昼下がり',
    '夕暮れ',
    '月明かり',
    '夜明け',
    'カードを作る',
    '引用文',
    '著者名・書名',
    '朝の山',
    '夕焼け',
    '夜の舟',
    '横書き',
    '縦書き',
    '明朝体',
    'ゴシック体',
    '落款',
    'PNG を保存',
    '入力した内容は端末の外に送信されません。',
    '雨がやむと、軒先のしずくだけが時を刻んでいた。',
    '雨上がりの渡し場',
    '動きを止める',
    '動きを再生',
    '引用文を入力してください',
    '画像を作成しました',
    'リセット',
    '保存できませんでした。もう一度お試しください。',
    '墨',
  ],
];
const w = (i) => words[lang][i],
  inkImage = new Image();
// Local file previews need a same-origin data URL to keep the export canvas readable.
function loadLandscape() {
  if (location.protocol !== 'file:') {
    inkImage.src = 'assets/hills.webp';
    return inkImage.decode();
  }
  return new Promise((resolve, reject) => {
    const offline = document.createElement('script');
    offline.src = 'assets/offline-hills.js';
    offline.onload = () => resolve(inkImage.decode());
    offline.onerror = reject;
    document.head.appendChild(offline);
  });
}
const observer = new IntersectionObserver((entries) =>
  entries.forEach((e) => e.target.classList.toggle('sleep', !e.isIntersecting)),
);
function mountains(id) {
  return `<div aria-hidden="true" class="vista"><div class="range"></div><i class="disc"></i><div class="fog"></div>
<svg class="birds" viewBox="0 0 134 58"><defs><path id="wing${id}" d="M0 0Q11 1 14 8Q19 1 30 4Q20 4 14 12Q9 4 0 0"/></defs><use href="#wing${id}" x="10" y="22"/><use href="#wing${id}" transform="translate(47 7) scale(.78)"/><use href="#wing${id}" transform="translate(87 0) scale(.5)"/><use href="#wing${id}" transform="translate(59 40) scale(.4)"/></svg>
<i class="boatRipple"></i><svg class="boat" viewBox="0 0 176 96" fill="#193735"><path d="M5 58Q74 71 163 54L144 67Q94 73 31 69Z M66 63Q69 44 85 44H112Q125 49 124 62Z M40 61L43 37L51 35L56 59L49 58L49 64Z M34 37L47 30L59 36Z"/><path stroke="#193735" stroke-width="2" d="M43 40L11 76M79 60V9"/><path fill="#ac4329" d="M79 9L108 15L79 19Z"/><path opacity=".36" d="M2 73H161L54 76L144 80L63 82L116 86L29 84L76 80Z"/></svg>
</div>`;
}
let paused = false;
function pause() {
  paused = !paused;
  document.documentElement.classList.toggle('still', paused);
  motionButton();
  queue();
}
function motionButton() {
  observer.disconnect();
  all('.vista').forEach((v) => observer.observe(v));
  let b = $('.motion');
  b.textContent = paused ? '▶' : 'Ⅱ';
  b.title = b.ariaLabel = w(paused ? 22 : 21);
}
function drift() {
  let y = scrollY,
    h = innerHeight;
  if (y > h * 2) return;
  let f = reduce.matches || paused ? 0 : Math.min(y / h, 1);
  $('.hero .vista').style.transform = 'translateY(' + f * 13 + '%)';
  $('.hero .birds').style.translate = f * 150 + 'px ' + -f * 80 + 'px';
}
addEventListener('pointermove', (e) => {
  if (
    e.pointerType === 'mouse' &&
    !paused &&
    !reduce.matches &&
    scrollY < innerHeight
  )
    $('.hero .range').style.translate =
      (0.5 - e.clientX / innerWidth) * 20 + 'px 0';
});
let draft = null,
  by = null,
  paper = 0,
  layout = 0,
  font = 0,
  stamp = true;
function editor() {
  const set = (start, n, current) =>
    `<div class="opts">${Array.from({ length: n }, (_, i) => `<button aria-pressed="${current === i}" onclick="choose(${start},${i})">${w(start + i)}</button>`).join('')}</div>`;
  return `<section id="make"><div class="wrap bench"><div class="print"><canvas aria-label="${w(6)}" role="img"></canvas></div><div class="edit"><div class="num">21:00　 /　${w(4)}</div><h2>${w(6)}</h2>
 <label>${w(7)} <output></output><textarea maxlength="96" rows="3"></textarea></label><label>${w(8)}<input maxlength="32"></label>
 ${set(9, 3, paper)}<div class="optsRow">${set(12, 2, layout)}${set(14, 2, font)}<button id="stamp" aria-pressed="${stamp}" onclick="choose(16,0)">${w(16)}</button></div>
 <div class="saveLine"><button id="save" onclick="save()">↓　${w(17)}</button><button onclick="resetCard()">${w(25)}</button></div><small role="status">${w(18)}</small></div></div></section>`;
}
function resetCard() {
  draft = by = null;
  paper = layout = font = 0;
  stamp = true;
  initCard();
}
function choose(n, i) {
  if (n === 9) paper = i;
  if (n === 12) layout = i;
  if (n === 14) font = i;
  if (n === 16) stamp = !stamp;
  draw();
  if (!reduce.matches && !paused)
    $('canvas').animate(
      n === 16
        ? [{ scale: 1.025 }, { scale: 1 }]
        : [
            { transform: 'perspective(900px) rotateY(8deg)' },
            { transform: 'none' },
          ],
      { duration: 300 },
    );
}
function initCard() {
  let q = $('textarea'),
    a = $('.edit input'),
    c = $('canvas');
  q.value = draft ?? w(19);
  a.value = by ?? w(20);
  q.oninput = () => {
    draft = q.value;
    draw();
  };
  a.oninput = () => {
    by = a.value;
    draw();
  };
  swipe(c, (d) => choose(9, (paper + d + 3) % 3));
  c.onpointermove = (e) => {
    if (e.pointerType === 'mouse' && !reduce.matches && !paused)
      c.style.transform =
        'perspective(900px) rotateY(' +
        8 * (e.offsetX / c.clientWidth - 0.5) +
        'deg)';
  };
  c.onpointerleave = () => (c.style.transform = '');
  draw();
  loadLandscape()
    .then(draw)
    .catch(() => {
      if (!inkImage.naturalWidth) $('.edit small').textContent = w(26);
    });
}
function draw() {
  const c = $('canvas'),
    a = c.getContext('2d'),
    q = $('textarea').value.trim(),
    s = $('.edit input').value.trim(),
    wide = lang === 2 && layout,
    vertical = lang !== 2 && layout;
  const W = (c.width = wide ? 1350 : 1080),
    H = (c.height = wide ? 1080 : 1350);
  $('.edit output').value = $('textarea').value.length + ' / 96';
  const tooMany = q.split(/\n/).length > 12;
  $('#save').disabled = !q || tooMany || !inkImage.naturalWidth;
  $('.edit small').textContent = tooMany
    ? [
        '请减少换行，最多 12 行。',
        '請減少換行，最多 12 行。',
        'Use up to 12 lines.',
        '12 行以内で入力してください。',
      ][lang]
    : w(q ? 18 : 23);
  $('textarea').setAttribute('aria-invalid', tooMany);
  $('.edit output').style.color = tooMany ? '#ffb398' : 'inherit';
  if (tooMany) $('.edit output').value = $('.edit small').textContent;
  all('.opts').forEach((g, j) =>
    [...g.children].forEach((b, i) =>
      b.setAttribute('aria-pressed', i === [paper, layout, font][j]),
    ),
  );
  $('#stamp').setAttribute('aria-pressed', stamp);
  const fg = paper === 2 ? '#f8ebc8' : '#213e33',
    bg = ['#f8f5ea', '#ffe6cd', '#123931'][paper];
  a.fillStyle = bg;
  a.fillRect(0, 0, W, H);
  if (inkImage.naturalWidth) {
    a.drawImage(inkImage, 0, H - 540, W, 540);
    const fade = a.createLinearGradient(0, H - 540, 0, H);
    fade.addColorStop(0, bg);
    fade.addColorStop(0.52, bg + ['66', '63', '98'][paper]);
    fade.addColorStop(1, bg + '33');
    a.fillStyle = fade;
    a.fillRect(0, H - 540, W, 540);
  }
  a.strokeStyle = fg + '66';
  a.lineWidth = 2;
  a.strokeRect(38, 38, W - 76, H - 76);
  a.fillStyle = ['#c85834', '#db572c', '#ffedb8'][paper];
  a.beginPath();
  a.arc(W * 0.71, H - 294, 52, 0, 7);
  a.fill();
  const family = font
    ? 'system-ui,sans-serif'
    : '"Songti SC","Hiragino Mincho ProN",Georgia,serif';
  a.fillStyle = fg;
  a.textBaseline = 'middle';
  a.font = '32px Georgia';
  a.fillText('InkReads', 94, 112);
  if (stamp) {
    a.fillStyle = '#af3926';
    a.fillRect(W - 168, 80, 78, 78);
    a.font = '54px serif';
    a.fillStyle = '#fff2d5';
    a.fillText(w(27), W - 155, 121);
  }
  a.fillStyle = fg;
  let size = 78,
    lines,
    space = H - 600;
  for (; size >= 14; size -= 2) {
    a.font = size + 'px ' + family;
    lines = [];
    for (const para of (q.split(/\n/).length > 12
      ? q.replace(/\n+/g, ' ')
      : q
    ).split(/\n/)) {
      let row = '';
      if (!vertical && lang < 2 && q === w(19) && size === 78) {
        lines.push(q.slice(0, 11), q.slice(11));
        continue;
      }
      for (let token of para.match(/[a-zA-Z0-9]{1,12}|./gu) || []) {
        if (vertical) {
          for (const ch of token) {
            if (Array.from(row).length * size * 1.18 + size > space) {
              lines.push(row);
              row = '';
            }
            row += ch;
          }
        } else {
          if (a.measureText(row + token).width > W - 220) {
            lines.push(row);
            row = '';
          }
          row += row ? token : token.trimStart();
        }
      }
      lines.push(row);
    }
    if (lines.length * size * 1.52 < (vertical ? W - 210 : space)) break;
  }
  if (size < 14) {
    lines = lines.filter((x) => x.trim());
    size = 14;
  }
  a.textAlign = 'center';
  lines.forEach((line, j) => {
    let off = (j - (lines.length - 1) / 2) * size * 1.52;
    if (vertical)
      Array.from(line).forEach((ch, i) =>
        a.fillText(
          { '，': '︐', '。': '︒', '、': '︑', '！': '︕', '？': '︖' }[ch] ||
            ch,
          W / 2 - off,
          228 + i * size * 1.18,
        ),
      );
    else a.fillText(line, W / 2, 195 + space / 2 + off, W - 180);
  });
  a.font = '34px ' + family;
  a.fillText(s ? '—  ' + s : '', W / 2, H - 365, W - 210);
}
function save() {
  if ($('#save').disabled) return;
  let c = $('canvas'),
    msg = $('.edit small');
  c.toBlob((b) => {
    if (!b) {
      msg.textContent = w(26);
      return;
    }
    let link = document.createElement('a');
    link.href = URL.createObjectURL(b);
    link.download = 'InkReads-' + (lang === 0 ? 'zh-Hans' : locale) + '.png';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
    msg.textContent = w(24);
  });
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
  $('#read').dataset.phase = k;
  all('.chapters button').forEach((b, j) =>
    b.setAttribute('aria-pressed', j === k),
  );
  $('.story .num').textContent =
    ['09:00', '12:00', '14:30', '16:30'][k] + '　 /　' + w(2);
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
  drift();
  const p =
    reduce.matches || paused
      ? 0
      : Math.min(1, Math.max(0, (r.top - h) / (innerHeight * 0.62)));
  $('.leaf').style.transform = 'rotateY(' + -165 * (1 - p) + 'deg)';
  $('.phone').style.transform =
    'perspective(1100px) rotateY(' + -24 * p + 'deg) rotateZ(' + p * 5 + 'deg)';
}
function queue() {
  if (!frame) frame = requestAnimationFrame(update);
}
addEventListener('scroll', queue, { passive: true });
addEventListener('resize', () => {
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
// Carry edits only across an explicit language change in this tab.
const draftKey = 'inkreads-card-v3';
try {
  const saved = JSON.parse(sessionStorage.getItem(draftKey));
  sessionStorage.removeItem(draftKey);
  if (
    saved &&
    saved.path === location.pathname &&
    Date.now() - saved.at < 15000
  ) {
    ({ draft, by, paper, layout, font, stamp, paused } = saved);
    document.documentElement.classList.toggle('still', paused);
  }
} catch {}
$('#evening').insertAdjacentHTML('beforebegin', editor());
initCard();
motionButton();
update();
reduce.addEventListener('change', queue);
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
    const link = e.target.closest('a');
    if (link) {
      syncLinks();
      if (!e.metaKey && !e.ctrlKey && !e.shiftKey)
        try {
          sessionStorage.setItem(
            draftKey,
            JSON.stringify({
              draft,
              by,
              paper,
              layout,
              font,
              stamp,
              paused,
              path: new URL(link.href).pathname,
              at: Date.now(),
            }),
          );
        } catch {}
    }
  },
  true,
);
