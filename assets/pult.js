/* Счётчик сайта без cookie: прибавляет единицу к итогам дня в нашем Firebase. Цифры видно на странице /pult/.
   Посетителя никак не обозначает и ничего не оставляет на его устройстве. В базу уходит только «+1» к строкам:
     p~страница                                              открыли страницу
     f~откуда  d~устройство  l~язык  g~часовой пояс  h~час   заход: человек пришёл на сайт снаружи
     b~страница~куда                                         нажали кнопку, одна считается один раз за открытие страницы
     s~откуда~куда  c~час                                    первое нажатие «играть» или «скачать»
   Внутри сайта «откуда» передаётся в адресе (fu_from, fu_via) и сразу из него убирается.
   Номер страницы (data-page) ставит tools/build_languages.py. Правила базы: BuildAndroidGooglePlay/firestore.rules
   в репозитории игры, их проверка там же, tests/site_counts_rules.emulator.cjs. */
(() => {
  'use strict';
  if (window.fuLeaving) return;  // английская страница уже отправила человека на его язык, посчитает та
  const page = document.currentScript.dataset.page;
  const address = new URL(location.href);
  const from = address.searchParams.get('fu_from');  // откуда человек пришёл до смены языка
  const via = address.searchParams.get('fu_via');    // откуда начался заход, если это уже не первая страница
  if (from !== null || via !== null) {
    address.searchParams.delete('fu_from');
    address.searchParams.delete('fu_via');
    history.replaceState(history.state, '', address);
  }

  const agent = navigator.userAgent;
  let quiet = location.hostname !== 'fugames.studio' || navigator.webdriver ||
    /bot\/|crawl|spider|headless|lighthouse|inspectiontool|googleother|mediapartners/i.test(agent);
  try {
    quiet = quiet || localStorage.getItem('fugames.no-count') === '1';  // «Не считать меня» на странице пульта
  } catch {}
  if (quiet) return;

  const ours = document.referrer.startsWith(location.origin + '/');
  const inside = from === null ? ours : from === location.hostname;
  const tag = name => (/^[\w-]{1,40}$/.exec(address.searchParams.get(name) || '') || [''])[0];
  const host = (from !== null ? from : ours ? 'inside' : document.referrer.split('/')[2]) || 'direct';
  const source = (via || [tag('utm_source'), tag('utm_source') && tag('utm_campaign')].filter(Boolean).join(':') ||
    host.toLowerCase().replace(/^www\.|:\d+$/g, '')).replace(/[^\w.:-]/g, '').slice(0, 81);
  const device = /iPhone|iPad|iPod/.test(agent) || (/Macintosh/.test(agent) && navigator.maxTouchPoints > 1) ? 'ios'
    : /Android/.test(agent) ? 'droid' : 'pc';
  const language = (/^[a-z]{2,3}/.exec((navigator.language || '').toLowerCase()) || ['none'])[0];
  const zone = (Intl.DateTimeFormat().resolvedOptions().timeZone || 'none').replace(/\//g, '.').replace(/[^\w.+-]/g, '');

  // Сутки и часы по зимнему Белграду, так же считают правила базы.
  const clock = () => new Date(Date.now() + 36e5);
  const base = 'projects/europe-at-war/databases/(default)/documents';
  function add(rows) {
    const now = clock();
    const month = now.getUTCFullYear() * 100 + now.getUTCMonth() + 1;
    const plusOne = [{fieldPath: '`' + now.getUTCDate() + '`', increment: {integerValue: '1'}}];
    fetch(`https://firestore.googleapis.com/v1/${base}:commit`, {
      method: 'POST', keepalive: true, priority: 'low', credentials: 'omit', referrerPolicy: 'no-referrer',
      body: JSON.stringify({writes: rows.map(row =>
        ({transform: {document: `${base}/site_counts/${month}/rows/${row}`, fieldTransforms: plusOne}}))}),
    }).catch(() => {});
  }

  function open() {
    const [visit] = performance.getEntriesByType('navigation');
    if (visit && (visit.type === 'reload' || visit.type === 'back_forward')) return;
    const rows = [`p~${page}`];
    if (via === null && !inside) {
      rows.push(`f~${source}`, `d~${device}`, `l~${language}`, `g~${zone}`, `h~${clock().getUTCHours()}`);
    }
    add(rows);
  }
  // Chrome умеет открыть страницу заранее, пока человек только набирает адрес: это ещё не заход.
  if (document.prerendering) document.addEventListener('prerenderingchange', open, {once: true});
  else open();

  const marks = {
    '[data-language-link]': 'language', '[data-eaw-sound]': 'sound', '[data-eaw-shot]': 'shot', '.more-platforms summary': 'more',
  };
  const notGames = /(^|\.)(youtube\.com|github\.io|policies\.google\.com)$/;
  const pressed = new Set();
  let played = false;
  function press(event) {
    if (event.type === 'auxclick' && event.button !== 1) return;  // средняя кнопка мыши тоже открывает ссылку
    const element = event.target.closest && event.target.closest('a[href], button, summary');
    if (!element) return;
    const link = element.href ? new URL(element.href) : null;
    const outside = Boolean(link) && /^https?:$/.test(link.protocol) && link.origin !== location.origin;

    // Переход на другую нашу страницу: она узнает, откуда начался заход.
    if (link && link.origin === location.origin && link.pathname !== location.pathname && link.pathname.endsWith('/')) {
      link.searchParams.set('fu_via', source);
      element.href = link.href;
    }

    const target = outside ? link.hostname.replace(/^www\./, '')
      : link && link.protocol === 'mailto:' ? 'mail'
        : marks[Object.keys(marks).find(mark => element.matches(mark))];
    if (!target || pressed.has(target)) return;
    pressed.add(target);
    const rows = [`b~${page}~${target}`];
    if (outside && !played && !notGames.test(target)) {
      played = true;
      rows.push(`s~${source}~${target}`, `c~${clock().getUTCHours()}`);
    }
    add(rows);
  }
  document.addEventListener('click', press);
  document.addEventListener('auxclick', press);
})();
