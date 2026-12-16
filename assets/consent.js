/* DP.SYS cookie consent. Shows a small Accept / Decline window until the
   visitor chooses, saves the choice in localStorage as dp-consent
   ("granted" or "denied"), and passes it to Google Consent Mode v2.
   The defaults (all denied) are set in the analytics setup in <head>.
   Any element with data-consent-open reopens the window. */
(() => {
  const KEY = 'dp-consent';
  const get = () => { try { return localStorage.getItem(KEY); } catch (_) { return null; } };
  const set = v => { try { localStorage.setItem(KEY, v); } catch (_) {} };
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };

  function clearGaCookies() {
    const host = location.hostname, doms = ['', host, '.' + host];
    document.cookie.split(';').map(c => c.split('=')[0].trim()).filter(n => /^_ga|^_gid$|^_gat/.test(n)).forEach(n =>
      doms.forEach(d => { document.cookie = n + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : ''); }));
  }

  function apply(choice) {
    set(choice);
    gtag('consent', 'update', { analytics_storage: choice });
    dataLayer.push({ event: 'dp_consent', consent: choice });
    if (choice === 'denied') clearGaCookies();
  }

  let box = null, opener = null;
  function build() {
    box = document.createElement('section');
    box.className = 'dp-window dp-window--sm dp-consent';
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', 'Cookie consent');
    box.innerHTML =
      '<div class="dp-window__bar"><span class="dp-window__title">COOKIES.SYS</span></div>' +
      '<div class="dp-window__body">' +
      '<p class="dp-consent__text" id="dp-consent-text">This site uses Google Analytics to see which pages people read. ' +
      'Analytics cookies are only stored if you accept. No ads, no selling data. ' +
      '<a href="/privacy.html">Privacy notice</a></p>' +
      '<p class="dp-consent__state dp-micro" aria-live="polite"></p>' +
      '<div class="dp-consent__actions">' +
      '<button type="button" class="dp-btn dp-btn--primary" data-choice="granted"><span><u>A</u>ccept</span></button>' +
      '<button type="button" class="dp-btn" data-choice="denied"><span><u>D</u>ecline</span></button>' +
      '</div></div>';
    box.addEventListener('click', e => {
      const b = e.target.closest('[data-choice]'); if (!b) return;
      apply(b.dataset.choice); hide();
    });
    box.addEventListener('keydown', e => {
      if (e.key === 'Escape') { hide(); return; }
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const k = e.key.toLowerCase(), b = box.querySelector(k === 'a' ? '[data-choice="granted"]' : k === 'd' ? '[data-choice="denied"]' : null);
      if (b) { e.preventDefault(); e.stopPropagation(); b.click(); }
    });
    document.body.appendChild(box);
  }

  function show(focus) {
    if (!box) build();
    const c = get();
    box.querySelector('.dp-consent__state').textContent =
      c === 'granted' ? 'Current choice: accepted' : c === 'denied' ? 'Current choice: declined' : '';
    box.hidden = false;
    if (focus) box.querySelector('[data-choice]').focus();
  }
  function hide() {
    if (!box) return;
    const had = box.contains(document.activeElement);
    box.hidden = true;
    if (had && opener) opener.focus();
  }

  document.addEventListener('click', e => {
    const o = e.target.closest('[data-consent-open]'); if (!o) return;
    e.preventDefault(); opener = o; show(true);
  });

  // Browsers that send Global Privacy Control count as a decline until the visitor says otherwise.
  const c = get();
  if (c !== 'granted' && c !== 'denied' && navigator.globalPrivacyControl !== true) show(false);
})();
