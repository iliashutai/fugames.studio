const menuButton = document.querySelector('.menu-toggle');
const mobileNavigation = document.querySelector('#mobile-nav');
function closeMenu() {
  if (!menuButton || !mobileNavigation) return;
  menuButton.setAttribute('aria-expanded', 'false');
  mobileNavigation.hidden = true;
}
menuButton?.addEventListener('click', () => {
  const expanded = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!expanded));
  mobileNavigation.hidden = expanded;
});
mobileNavigation?.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    menuButton.focus();
  }
});
window.matchMedia('(min-width: 761px)').addEventListener('change', event => {
  if (event.matches) closeMenu();
});
const filterButtons = document.querySelectorAll('[data-filter]');
const cards = document.querySelectorAll('.game-card[data-category]');
const countLabel = document.querySelector('#filter-count');
const russianPage = document.documentElement?.lang === 'ru';
const russianPlural = russianPage ? new Intl.PluralRules('ru') : null;
document.querySelectorAll('[data-language-link]').forEach(link => link.addEventListener('click', () => {
  link.hash = window.location.hash;
}));
filterButtons.forEach(button => button.addEventListener('click', () => {
  const selected = button.dataset.filter;
  filterButtons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  let count = 0;
  cards.forEach(card => {
    const visible = selected === 'all' || card.dataset.category === selected;
    card.hidden = !visible;
    if (visible) count++;
  });
  if (countLabel) countLabel.textContent = russianPage
    ? `${count} ${{one:'игра',few:'игры',many:'игр',other:'игры'}[russianPlural.select(count)]} в коллекции`
    : `${count} ${count === 1 ? 'game' : 'games'} to explore`;
}));

const spotlight = document.querySelector('[data-spotlight]');
if (spotlight) {
  const slides = [...spotlight.querySelectorAll('[data-spotlight-slide]')];
  const surface = spotlight.querySelector('.spotlight-slides');
  const counter = spotlight.querySelector('[data-spotlight-count]');
  const status = spotlight.querySelector('[data-spotlight-status]');
  let selected = 0;
  let gesture = null;
  let suppressClick = false;

  function showSlide(index) {
    const next = (index + slides.length) % slides.length;
    if (next === selected) return;
    const moveFocus = slides[selected].contains(document.activeElement);
    slides[selected].hidden = true;
    selected = next;
    slides[selected].querySelector('img').loading = 'eager';
    slides[selected].hidden = false;
    counter.textContent = `${String(selected + 1).padStart(2, '0')} / ${String(slides.length).padStart(2, '0')}`;
    status.textContent = slides[selected].getAttribute('aria-label');
    if (moveFocus) slides[selected].querySelector('a').focus({preventScroll:true});
  }

  spotlight.querySelector('[data-spotlight-prev]').addEventListener('click', () => showSlide(selected - 1));
  spotlight.querySelector('[data-spotlight-next]').addEventListener('click', () => showSlide(selected + 1));
  spotlight.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const destinations = {ArrowLeft:selected - 1, ArrowRight:selected + 1, Home:0, End:slides.length - 1};
    if (!Object.hasOwn(destinations, event.key)) return;
    event.preventDefault();
    showSlide(destinations[event.key]);
  });

  spotlight.addEventListener('pointerdown', event => {
    suppressClick = false;
    gesture = null;
    if (!surface.contains(event.target) || event.isPrimary === false) return;
    if (event.pointerType !== 'touch' && event.pointerType !== 'pen') return;
    gesture = {id:event.pointerId, x:event.clientX, y:event.clientY};
  });
  window.addEventListener('pointerup', event => {
    if (!gesture || gesture.id !== event.pointerId) return;
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    gesture = null;
    if (Math.abs(dx) < 40 || Math.abs(dx) <= Math.abs(dy) * 1.25) return;
    suppressClick = true;
    showSlide(selected + (dx < 0 ? 1 : -1));
  });
  window.addEventListener('pointercancel', () => { gesture = null; });
  spotlight.addEventListener('click', event => {
    if (suppressClick && event.detail !== 0) {
      event.preventDefault();
      event.stopPropagation();
    }
    suppressClick = false;
  }, true);
  spotlight.querySelector('[data-spotlight-controls]').hidden = false;
}

const quickPlay = document.querySelector('[data-quick-play]');
if (quickPlay) {
  const googlePlay = quickPlay.querySelector('[data-platform="Google Play"]');
  const yandex = quickPlay.querySelector('[data-platform="Yandex Games"]');
  // Метка ролика из QR (utm_campaign=ep1...) уходит в ссылку, чтобы магазин показал, с какой серии пришли.
  const query = new URLSearchParams(window.location.search);
  const source = query.get('utm_source');
  const campaign = query.get('utm_campaign');
  if ([source, campaign].every(value => /^[\w-]{1,40}$/.test(value || ''))) {
    const label = `utm_source=${source}&utm_campaign=${campaign}`;
    googlePlay.href += `&referrer=${encodeURIComponent(label)}`;
    yandex.href += `?${label}`;
  }
  // В РФ и Беларуси покупки Google Play не работают: там обе кнопки, Яндекс Игры первыми.
  // Всем остальным главная кнопка одна, Google Play, а Яндекс Игры лежат в «Других площадках».
  const noGooglePurchases = /^(Europe\/(Kaliningrad|Moscow|Simferopol|Samara|Saratov|Ulyanovsk|Astrakhan|Volgograd|Kirov|Minsk)|Asia\/(Yekaterinburg|Omsk|Novosibirsk|Barnaul|Tomsk|Novokuznetsk|Krasnoyarsk|Irkutsk|Chita|Yakutsk|Khandyga|Vladivostok|Ust-Nera|Magadan|Sakhalin|Srednekolymsk|Kamchatka|Anadyr))$/;
  const others = document.querySelector('.more-platforms');
  if (others && !noGooglePurchases.test(Intl.DateTimeFormat().resolvedOptions().timeZone || '')) {
    const list = others.querySelector('.platform-list');
    const item = list.firstElementChild.cloneNode(true);
    const link = item.querySelector('a');
    link.href = yandex.href;
    link.firstChild.textContent = `${yandex.querySelector('.quick-play-platform').textContent} `;
    list.append(item);
    others.querySelector('summary span').textContent = list.children.length;
    yandex.remove();
  }
}
