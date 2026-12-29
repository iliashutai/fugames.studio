/* Счётчик сайта без cookie: прибавляет единицу к итогам дня в нашем Firebase. Цифры видно на странице /pult/.
   Посетителя никак не обозначает и ничего не оставляет на его устройстве. В базу уходит только «+1» к строкам.
   Считаем живых: человек коснулся экрана, шевельнул мышью или нажал клавишу. Роботы открывают страницу и ничего не трогают.
   Итоги месяца, site_counts/{ГГГГММ}/rows:
     x~устройство~часовой пояс                               страницу открыл кто угодно, робот тоже
     p~страница                                              её открыл живой человек
     f~откуда  d~устройство  l~язык  g~часовой пояс  h~час   живой человек пришёл на сайт снаружи
     b~страница~куда                                         нажал кнопку, одна считается один раз за открытие страницы
     s~откуда~куда  c~час                                    первое нажатие «играть» или «скачать»
   Дороги за день, site_days/{ГГГГММДД}/rows, путь = час~откуда~устройство~часовой пояс~язык~страница:
     v~путь           пришёл
     w~путь~куда      ушёл играть
     u~путь~сколько   закрыл сайт, не нажав «играть»: через 9, 30, 60, 200 секунд или позже (999)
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

  const agent = navigator.userAgent.replace(/cubot/gi, '');  // телефон Cubot - не робот
  let quiet = location.hostname !== 'fugames.studio' || navigator.webdriver ||
    /bot\b|crawl|spider|headless|lighthouse|inspectiontool|google-|googleother|mediapartners|facebookexternal|facebookcatalog|meta-external/i.test(agent);
  try {
    quiet = quiet || localStorage.getItem('fugames.no-count') === '1';  // «Не считать меня» на странице пульта
  } catch {}
  if (quiet) return;

  const ours = document.referrer.startsWith(location.origin + '/');
  const inside = from === null ? ours : from === location.hostname;
  const first = via === null && !inside;  // первая страница захода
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
  const hour = clock().getUTCHours();
  const way = [hour, source, device, zone, language, page].join('~');
  function add(rows) {
    const now = clock();
    const month = now.getUTCFullYear() * 100 + now.getUTCMonth() + 1;
    const day = now.getUTCDate();
    fetch(`https://firestore.googleapis.com/v1/${base}:commit`, {
      method: 'POST', keepalive: true, priority: 'low', credentials: 'omit', referrerPolicy: 'no-referrer',
      body: JSON.stringify({writes: rows.map(row => {
        const oneDay = /^[vwu]~/.test(row);
        return {transform: {
          document: `${base}/${oneDay ? `site_days/${month * 100 + day}` : `site_counts/${month}`}/rows/${row}`,
          fieldTransforms: [{fieldPath: oneDay ? 'n' : '`' + day + '`', increment: {integerValue: '1'}}],
        }};
      })}),
    }).catch(() => {});
  }

  const [visit] = performance.getEntriesByType('navigation');
  const type = visit ? visit.type : '';
  const fresh = type !== 'reload' && type !== 'back_forward';  // обновил страницу или вернулся назад - это не новый заход
  function open() {
    if (fresh) add([first ? `x~${device}~${zone}` : `p~${page}`]);
  }
  // Chrome умеет открыть страницу заранее, пока человек только набирает адрес: это ещё не заход.
  if (document.prerendering) document.addEventListener('prerenderingchange', open, {once: true});
  else open();

  // Первое касание, движение мыши или клавиша: на странице живой человек.
  const signs = ['pointerdown', 'pointermove', 'touchstart', 'wheel', 'keydown'];
  let alive = false;
  function live(event) {
    if (alive || !event.isTrusted) return;
    alive = true;
    for (const sign of signs) removeEventListener(sign, live, true);
    if (fresh && first) add([`p~${page}`, `f~${source}`, `d~${device}`, `l~${language}`, `g~${zone}`, `h~${clock().getUTCHours()}`, `v~${way}`]);
  }
  for (const sign of signs) addEventListener(sign, live, {capture: true, passive: true});

  const marks = {
    '[data-language-link]': 'language', '[data-eaw-sound]': 'sound', '[data-eaw-shot]': 'shot', '.more-platforms summary': 'more',
  };
  const notGames = /(^|\.)(youtube\.com|x\.com|discord\.gg|linkedin\.com|tiktok\.com|vk\.ru|t\.me|github\.io|policies\.google\.com)$/;
  const pressed = new Set();
  let played = false;
  let staying = false;  // уходит на другую нашу страницу, а не с сайта
  function press(event) {
    if (!event.isTrusted) return;  // нажал не человек, а чужая программа
    if (event.type === 'auxclick' && event.button !== 1) return;  // средняя кнопка мыши тоже открывает ссылку
    live(event);
    const element = event.target.closest && event.target.closest('a[href], button, summary');
    if (!element) return;
    const link = element.href ? new URL(element.href) : null;
    const outside = Boolean(link) && /^https?:$/.test(link.protocol) && link.origin !== location.origin;

    // Переход на другую нашу страницу: она узнает, откуда начался заход.
    if (link && link.origin === location.origin && link.pathname !== location.pathname && link.pathname.endsWith('/')) {
      link.searchParams.set('fu_via', source);
      element.href = link.href;
      staying = true;
      setTimeout(() => { staying = false; }, 3000);  // открыл в новой вкладке и остался здесь
    }

    const target = outside ? link.hostname.replace(/^www\./, '')
      : link && link.protocol === 'mailto:' ? 'mail'
        : marks[Object.keys(marks).find(mark => element.matches(mark))];
    if (!target || pressed.has(target)) return;
    pressed.add(target);
    const rows = [`b~${page}~${target}`];
    if (outside && !played && !notGames.test(target)) {
      played = true;
      if (type !== 'back_forward') rows.push(`s~${source}~${target}`, `c~${clock().getUTCHours()}`, `w~${way}~${target}`);
    }
    add(rows);
  }
  document.addEventListener('click', press);
  document.addEventListener('auxclick', press);

  // Свернул или закрыл, так и не нажав «играть»: сколько смотрел.
  const began = Date.now();
  let left = false;
  function leave() {
    if (document.visibilityState !== 'hidden' || left || !alive || played || staying || !fresh) return;
    left = true;
    const seconds = (Date.now() - began) / 1000;
    add([`u~${way}~${[9, 30, 60, 200].find(limit => seconds <= limit * 1.5) || 999}`]);
  }
  document.addEventListener('visibilitychange', leave);
})();