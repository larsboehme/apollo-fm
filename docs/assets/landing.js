/* Seite für Direktlinks: Gebietskarte. Auswahl per Karte oder Schaltfläche, der gewählte Ort wird ins Formular übernommen. */
(function () {
  'use strict';
  var karte = document.querySelector('[data-karte]');
  if (!karte) return;
  var knopf = karte.querySelector('[data-karte-anfrage]');
  var feld = document.querySelector('input[name="ort"]');
  var ort = '', uebernommen = '';

  function waehle(region, neuerOrt) {
    ort = neuerOrt || '';
    karte.querySelectorAll('.lp-region').forEach(function (r) { r.hidden = r.dataset.region !== region; });
    karte.querySelectorAll('.lp-wahl button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.region === region)); });
    karte.querySelectorAll('.lp-region button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.ort === ort)); });
    karte.querySelectorAll('.lp-flaeche').forEach(function (f) { f.classList.toggle('ist-an', f.dataset.region === region); });
    karte.querySelectorAll('.lp-karte text').forEach(function (x) { x.classList.toggle('ist-an', x.dataset.ort === ort); });
    knopf.querySelector('span').textContent = ort ? 'Angebot für ' + ort + ' anfragen' : 'Angebot anfragen';
  }

  karte.addEventListener('click', function (e) {
    var ziel = e.target.closest('[data-region]');
    if (ziel && !ziel.classList.contains('lp-region')) waehle(ziel.dataset.region, ziel.dataset.ort);
  });
  knopf.addEventListener('click', function () {
    // Eigene Eingaben des Besuchers nie überschreiben
    if (feld && (!feld.value || feld.value === uebernommen)) { feld.value = ort; uebernommen = ort; }
  });
  waehle('ruhrgebiet', '');
})();
