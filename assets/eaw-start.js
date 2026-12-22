/* Страница «Европы в огне»: какие кнопки показать и на каком языке ролик.
   Подключается в <head> без defer, а части страницы вызывают window.eawStart сразу под собой, поэтому ничего не мигает.
   Правила Ильи от 22.12.2026:
   - Android: Google Play первым, игра в браузере второй;
   - iPhone и iPad: только браузер, пока игры нет в App Store;
   - компьютер: браузер первым, рядом Google Play и QR для телефона;
   - браузер: в России и Беларуси Яндекс Игры, всем остальным Playhop (те же Яндекс Игры для Запада). */
(() => {
  'use strict';
  const root = document.documentElement;
  const russian = root.lang === 'ru';
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) ||
    (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  const device = ios ? 'ios' : /Android/.test(navigator.userAgent) ? 'droid' : 'pc';
  const zone = Intl.DateTimeFormat().resolvedOptions().timeZone || '';
  const russiaOrBelarus = /^(Europe\/(Kaliningrad|Moscow|Simferopol|Samara|Saratov|Ulyanovsk|Astrakhan|Volgograd|Kirov|Minsk)|Asia\/(Yekaterinburg|Omsk|Novosibirsk|Barnaul|Tomsk|Novokuznetsk|Krasnoyarsk|Irkutsk|Chita|Yakutsk|Khandyga|Vladivostok|Ust-Nera|Magadan|Sakhalin|Srednekolymsk|Kamchatka|Anadyr))$/.test(zone);
  root.classList.add(`eaw-${device}`, russiaOrBelarus ? 'eaw-rb' : 'eaw-world');

  // У русского есть своя страница. Остальным на английской странице ролик и скриншоты на языке их браузера.
  const media = ['ar', 'de', 'es', 'fr', 'hi', 'id', 'it', 'ja', 'ko', 'pt', 'tr', 'zh', 'en'];
  const wanted = (navigator.languages || [navigator.language || '']).map(tag => tag.slice(0, 2).toLowerCase());
  const language = russian ? 'ru' : media.includes(wanted[0]) ? wanted[0] : 'en';

  function buttons() {
    const nav = document.querySelector('[data-eaw-launch]');
    const play = nav.querySelector('.eaw-android');
    const web = nav.querySelectorAll('.eaw-browser');
    if (device !== 'droid') play.before(...web);

    // Метка ролика из QR или ссылки уходит дальше: магазин покажет, откуда пришёл игрок.
    const query = new URLSearchParams(location.search);
    const source = query.get('utm_source');
    const campaign = query.get('utm_campaign');
    if (![source, campaign].every(value => /^[\w-]{1,40}$/.test(value || ''))) return;
    const store = new URL(play.href);
    store.searchParams.set('referrer', `utm_source=${source}&utm_campaign=${campaign}`);
    play.href = store.href;
    web.forEach(link => {
      const target = new URL(link.href);
      target.searchParams.set('utm_source', source);
      target.searchParams.set('utm_campaign', campaign);
      link.href = target.href;
    });
  }

  function video() {
    const figure = document.querySelector('[data-eaw-video]');
    const player = figure.querySelector('video');
    const controls = figure.querySelector('[data-eaw-controls]');
    const pause = controls.querySelector('[data-eaw-pause]');
    const sound = controls.querySelector('[data-eaw-sound]');
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData;
    let stopped = Boolean(calm);

    player.poster = `/assets/eaw/poster-${language}.webp`;
    player.preload = calm ? 'none' : 'metadata';
    player.src = `/assets/eaw/trailer-${language}-${matchMedia('(max-width: 760px)').matches ? 854 : 1280}.mp4`;
    controls.hidden = false;

    function label() {
      figure.classList.toggle('is-paused', player.paused);
      figure.classList.toggle('is-muted', player.muted);
      pause.setAttribute('aria-label', player.paused ? pause.dataset.play : pause.dataset.pause);
      sound.setAttribute('aria-label', player.muted ? sound.dataset.on : sound.dataset.off);
    }
    // Телефон может запретить автозапуск (экономия заряда): остаётся кадр и кнопка «играть».
    const start = () => player.play().catch(label);
    function toggle() {
      stopped = !player.paused;
      if (stopped) player.pause();
      else start();
    }
    ['play', 'pause', 'volumechange'].forEach(name => player.addEventListener(name, label));
    pause.addEventListener('click', toggle);
    player.addEventListener('click', toggle);
    sound.addEventListener('click', () => {
      player.muted = !player.muted;
      if (!player.muted && player.paused) {
        stopped = false;
        start();
      }
    });
    // Пока ролик не на экране, не тратим заряд телефона.
    new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting) player.pause();
      else if (!stopped) start();
    }, {threshold: .25}).observe(player);
    label();
  }

  function screenshots() {
    if (['ru', 'en'].includes(language)) return;
    document.querySelectorAll('[data-eaw-shot]').forEach(link => {
      const path = `/assets/eaw/${link.dataset.eawShot}-${language}.webp`;
      link.href = path;
      link.querySelector('img').src = path;
    });
  }

  window.eawStart = {buttons, video, screenshots};
})();
