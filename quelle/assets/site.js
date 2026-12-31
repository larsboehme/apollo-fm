/* Apollo Facility Management – Navigation und Kontaktformular (ohne Abhängigkeiten) */
(function () {
  'use strict';

  /* ---------- Header-Schatten beim Scrollen ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Mobile Navigation ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('hauptnavigation');
  if (toggle && nav) {
    var setOpen = function (open, returnFocus) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
      nav.classList.toggle('is-open', open);
      if (open) {
        var first = nav.querySelector('a');
        if (first) first.focus();
      } else if (returnFocus) {
        toggle.focus();
      }
    };
    toggle.addEventListener('click', function () {
      setOpen(toggle.getAttribute('aria-expanded') !== 'true', false);
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setOpen(false, false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') setOpen(false, true);
    });
    document.addEventListener('click', function (e) {
      if (toggle.getAttribute('aria-expanded') === 'true' && !nav.contains(e.target) && !toggle.contains(e.target)) setOpen(false, false);
    });
    // Fokus im offenen Menü halten (Tab-Taste)
    nav.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab' || toggle.getAttribute('aria-expanded') !== 'true') return;
      var items = nav.querySelectorAll('a, button');
      var last = items[items.length - 1];
      if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); toggle.focus(); }
    });
    toggle.addEventListener('keydown', function (e) {
      if (e.key === 'Tab' && !e.shiftKey && toggle.getAttribute('aria-expanded') === 'true') {
        e.preventDefault();
        var first = nav.querySelector('a');
        if (first) first.focus();
      }
    });
    window.matchMedia('(min-width: 1301px)').addEventListener('change', function (m) { if (m.matches) setOpen(false, false); });
  }

  /* ---------- Hero-Video: großer Play-Knopf, danach native Steuerung ---------- */
  var player = document.querySelector('.hero-player');
  var playBtn = document.querySelector('[data-video-play]');
  if (player && playBtn) {
    player.controls = false;
    var zeigen = function () { playBtn.hidden = true; player.controls = true; };
    playBtn.addEventListener('click', function () { zeigen(); var pr = player.play(); if (pr && pr.catch) pr.catch(function () {}); player.focus(); });
    player.addEventListener('play', zeigen);
  }

  /* ---------- Kontaktformular ---------- */
  var MELDUNGEN = {
    valueMissing: 'Bitte füllen Sie dieses Feld aus.',
    typeMismatch: 'Bitte geben Sie eine gültige E-Mail-Adresse ein.',
    patternMismatch: 'Bitte prüfen Sie das Format.',
    tooShort: 'Bitte etwas ausführlicher.',
    consent: 'Bitte stimmen Sie der Verarbeitung Ihrer Angaben zu.'
  };

  function fehlerText(el) {
    var v = el.validity;
    if (v.valid) return '';
    if (el.type === 'checkbox') return MELDUNGEN.consent;
    if (v.valueMissing) return el.dataset.msg || MELDUNGEN.valueMissing;
    if (v.typeMismatch) return MELDUNGEN.typeMismatch;
    if (v.patternMismatch) return el.dataset.pattern || MELDUNGEN.patternMismatch;
    if (v.tooShort) return MELDUNGEN.tooShort;
    return MELDUNGEN.valueMissing;
  }

  function pruefe(el) {
    var box = document.getElementById(el.id + '-err');
    var msg = fehlerText(el);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    if (box) box.textContent = msg;
    return !msg;
  }

  function mailtoLink(form, ziel) {
    var d = new FormData(form);
    var zeilen = [];
    ['name', 'firma', 'email', 'telefon', 'ort', 'objektart', 'leistung', 'flaeche', 'nachricht'].forEach(function (k) {
      var v = (d.get(k) || '').toString().trim();
      if (v) zeilen.push(k.charAt(0).toUpperCase() + k.slice(1) + ': ' + v);
    });
    return 'mailto:' + ziel + '?subject=' + encodeURIComponent('Anfrage über apollo-fm.de') + '&body=' + encodeURIComponent(zeilen.join('\n'));
  }

  document.querySelectorAll('form[data-form="anfrage"]').forEach(function (form) {
    var felder = Array.prototype.slice.call(form.querySelectorAll('input:not(.hp):not([type="hidden"]), select, textarea'));
    var ok = form.querySelector('[data-state="ok"]');
    var err = form.querySelector('[data-state="err"]');
    var info = form.querySelector('[data-state="info"]');
    var summary = form.querySelector('[data-state="summary"]');
    var btn = form.querySelector('button[type="submit"]');
    var ziel = form.dataset.ziel;
    var endpoint = form.dataset.endpoint;           // leer = Versand deaktiviert (Entwurf/Vorschau)

    var geladen = Date.now();

    function zeigeFehler() {
      var a = err.querySelector('a[data-mailto]');
      if (a) a.href = mailtoLink(form, ziel);
      err.hidden = false; err.focus();
    }

    felder.forEach(function (el) {
      el.addEventListener('blur', function () { if (el.value || el.type === 'checkbox') pruefe(el); });
      el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true') pruefe(el); });
      el.addEventListener('change', function () { if (el.getAttribute('aria-invalid') === 'true') pruefe(el); });
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      [ok, err, info, summary].forEach(function (n) { if (n) n.hidden = true; });

      var ungueltig = felder.filter(function (el) { return !pruefe(el); });
      if (ungueltig.length) {
        if (summary) {
          summary.textContent = ungueltig.length === 1
            ? 'Bitte korrigieren Sie 1 Feld.'
            : 'Bitte korrigieren Sie ' + ungueltig.length + ' Felder.';
          summary.hidden = false;
        }
        ungueltig[0].focus();
        return;
      }

      // Spam-Schutz: verstecktes Feld muss leer bleiben
      var hp = form.querySelector('.hp');
      if (hp && hp.value) { zeigeFehler(); return; }

      if (!endpoint) {
        if (info) { info.hidden = false; info.focus(); }
        return;
      }

      var daten = {};
      new FormData(form).forEach(function (v, k) { daten[k] = v; });
      daten._dauer = Math.round((Date.now() - geladen) / 1000);
      btn.disabled = true;
      var label = btn.innerHTML;
      btn.textContent = 'Wird gesendet …';

      // text/plain, weil Google Apps Script keine CORS-Voranfrage (OPTIONS) beantwortet
      var abbruch = new AbortController();
      var frist = setTimeout(function () { abbruch.abort(); }, 45000);
      var inhalt = JSON.stringify(daten);
      // Bei kurzen Aussetzern bis zu zweimal wiederholen. Das Script stellt dieselbe Anfrage nur einmal zu.
      var senden = function (rest) {
        return fetch(endpoint, {
          method: 'POST',
          headers: { 'Content-Type': 'text/plain;charset=utf-8' },
          body: inhalt,
          signal: abbruch.signal
        }).then(function (r) {
          if (!r.ok) throw new Error('HTTP ' + r.status);
          return r.json();
        }).then(function (res) {
          if (res && ['fehler', 'ausgelastet', 'mail'].indexOf(res.grund) >= 0) throw new Error(res.grund);
          return res;
        }).catch(function (e) {
          if (!rest || abbruch.signal.aborted) throw e;
          return new Promise(function (weiter) { setTimeout(weiter, 1500); }).then(function () { return senden(rest - 1); });
        });
      };
      senden(2).then(function (res) {
        if (res && res.success === true) {
          form.reset();
          felder.forEach(function (el) { el.removeAttribute('aria-invalid'); });
          ok.hidden = false; ok.focus();
        } else {
          throw new Error('Antwort ohne Erfolg');
        }
      }).catch(zeigeFehler).then(function () {
        clearTimeout(frist);
        btn.disabled = false;
        btn.innerHTML = label;
      });
    });
  });
})();
