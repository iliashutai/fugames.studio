(() => {
  'use strict';
  const root = document.documentElement;
  const id = root.dataset.analyticsId;
  const host = root.dataset.analyticsHost;
  const prompt = document.querySelector('[data-analytics-prompt]');
  const openButton = document.querySelector('[data-analytics-settings]');
  if (!/^G-[A-Z0-9]+$/.test(id || '') || location.hostname !== host || !prompt || !openButton) return;

  const key = 'fugames.analytics-consent.v1';
  const lifetime = 180 * 24 * 60 * 60 * 1000;
  const allow = prompt.querySelector('[data-analytics-allow]');
  const decline = prompt.querySelector('[data-analytics-decline]');
  const close = prompt.querySelector('[data-analytics-close]');
  const status = prompt.querySelector('[data-analytics-status]');
  let started = false;
  let opener = null;

  function readChoice() {
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      const age = Date.now() - saved?.savedAt;
      if (saved?.version === 1 && ['granted', 'denied'].includes(saved.choice) &&
          typeof saved.savedAt === 'number' && age >= 0 && age < lifetime) return saved.choice;
    } catch {}
    return null;
  }
  let choice = readChoice();

  function clearAnalyticsCookies() {
    const names = document.cookie.split(';').map(value => value.split('=')[0].trim())
      .filter(name => /^_ga(?:_|$)/.test(name));
    names.forEach(name => {
      ['', '; Domain=' + host, '; Domain=.' + host].forEach(domain => {
        document.cookie = name + '=; Max-Age=0; Path=/; SameSite=Lax; Secure' + domain;
      });
    });
  }
  function stopAnalytics() {
    window['ga-disable-' + id] = true;
    clearAnalyticsCookies();
    if (started) location.reload();
  }
  function startAnalytics() {
    if (started) return;
    started = true;
    window['ga-disable-' + id] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', {
      analytics_storage: 'denied', ad_storage: 'denied',
      ad_user_data: 'denied', ad_personalization: 'denied'
    });
    window.gtag('consent', 'update', {analytics_storage: 'granted'});
    window.gtag('js', new Date());
    window.gtag('config', id, {
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      cookie_expires: lifetime / 1000,
      cookie_flags: 'SameSite=Lax;Secure'
    });
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    script.dataset.fugamesAnalytics = 'true';
    document.head.append(script);
  }
  function showPrompt() {
    status.hidden = !choice;
    status.textContent = choice === 'granted' ? status.dataset.granted : status.dataset.denied;
    close.hidden = !choice;
    prompt.hidden = false;
  }
  function hidePrompt() {
    prompt.hidden = true;
    opener?.focus({preventScroll: true});
    opener = null;
  }
  function choose(value) {
    choice = value;
    try {
      localStorage.setItem(key, JSON.stringify({version: 1, choice: value, savedAt: Date.now()}));
    } catch {}
    hidePrompt();
    if (value === 'granted') startAnalytics();
    else stopAnalytics();
  }
  function syncChoice() {
    const saved = readChoice();
    if (saved === choice) return;
    choice = saved;
    if (choice === 'granted') {
      hidePrompt();
      startAnalytics();
    } else {
      stopAnalytics();
      if (choice === 'denied') hidePrompt();
      else showPrompt();
    }
  }

  openButton.hidden = false;
  openButton.addEventListener('click', () => {
    opener = openButton;
    showPrompt();
    decline.focus({preventScroll: true});
  });
  allow.addEventListener('click', () => choose('granted'));
  decline.addEventListener('click', () => choose('denied'));
  close.addEventListener('click', hidePrompt);
  prompt.addEventListener('keydown', event => {
    if (event.key === 'Escape') hidePrompt();
  });
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) syncChoice();
  });
  window.addEventListener('pageshow', syncChoice);

  if (choice === 'granted') startAnalytics();
  else {
    stopAnalytics();
    if (!choice) showPrompt();
  }
})();
