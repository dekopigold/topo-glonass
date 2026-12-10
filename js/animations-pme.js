/* =============================================================
   Animations PME (DEKOPI GOLD) : 10 effets légers, sans bibliothèque.
   Styles dans css/animations-pme.css. Réglages sur la balise <script> :

   <script src="js/animations-pme.js"
     data-cartes=".carte, .produit"     cartes : halo et inclinaison (ordinateur)
     data-boutons=".btn, .wa-float"     boutons : magnétiques (ordinateur), enfoncés à l'appui
     data-entete=".header"              en-tête collant : ombre dès qu'on descend
     data-apparition="section h2"       blocs qui glissent en entrant à l'écran (laisser vide si le site le fait déjà)
     data-wa=".wa-float"                bouton WhatsApp flottant : le bouton « haut » se pose au-dessus
     data-bureau="(min-width: 900px)"   largeur à partir de laquelle le menu déroulant s'ouvre
     data-sans="apparition doux"        effets à ne pas lancer parce que le site les a déjà
   ></script>

   Noms des effets pour data-sans : magnetique halo incline apparition collant appui deroule curseur doux haut.
   1, 2, 3 et 8 (magnétique, halo, inclinaison, curseur) : seulement avec une souris.
   Mouvement réduit demandé : rien ne bouge ; le bouton « haut » et le menu déroulant restent, sans animation.
   Rien n'est jamais caché (pas d'opacité à 0) : une capture de la page entière montre tout.
   ============================================================= */
(function () {
  var script = document.currentScript || {};
  var reglage = function (nom, defaut) {
    var v = script.getAttribute && script.getAttribute('data-' + nom);
    return v === null || v === undefined ? defaut : v;
  };
  var sans = ' ' + reglage('sans', '') + ' ';
  var actif = function (nom) { return sans.indexOf(' ' + nom + ' ') < 0; };

  var racine = document.documentElement;
  var calme = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var souris = !calme && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var CARTES = reglage('cartes', '');
  var BOUTONS = reglage('boutons', '.btn');
  racine.classList.add('ap');
  if (calme) racine.classList.add('ap-calme');

  /* 9. Défilement doux (CSS) : marge haute = hauteur de l'en-tête, pour que le titre ne passe pas dessous */
  var entete = document.querySelector(reglage('entete', 'header'));
  if (actif('doux')) {
    racine.classList.add('ap-doux');
    if (entete) racine.style.setProperty('--ap-entete', entete.offsetHeight + 16 + 'px');
  }

  /* 10. Bouton « haut de page » */
  var haut = null;
  if (actif('haut')) {
    haut = document.createElement('a');
    haut.href = '#';
    haut.className = 'ap-haut';
    haut.setAttribute('aria-label', 'Revenir en haut de la page');
    haut.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
    document.body.appendChild(haut);
    var wa = document.querySelector(reglage('wa', '.wa-float, .wa-flottant'));
    var placer = function () {
      var visible = wa && getComputedStyle(wa).display !== 'none';
      if (!visible) { haut.style.bottom = haut.style.right = ''; return; }
      var r = wa.getBoundingClientRect();
      haut.style.bottom = Math.max(16, Math.round(window.innerHeight - r.top + 12)) + 'px';
      /* même axe vertical que le bouton WhatsApp */
      haut.style.right = Math.max(8, Math.round(document.documentElement.clientWidth - r.right + (r.width - haut.offsetWidth) / 2)) + 'px';
    };
    window.addEventListener('load', placer);
    window.addEventListener('resize', placer);
    placer();
    haut.addEventListener('click', function (e) {
      e.preventDefault();
      if (calme) {
        /* saut direct, même si le CSS du site demande un défilement doux */
        racine.style.scrollBehavior = 'auto';
        try { window.scrollTo({ top: 0, behavior: 'instant' }); } catch (err) { window.scrollTo(0, 0); }
        requestAnimationFrame(function () { racine.style.scrollBehavior = ''; });
      } else window.scrollTo({ top: 0, behavior: 'smooth' });
      var premier = document.querySelector('header a, a');
      if (premier) premier.focus({ preventScroll: true });
    });
  }

  /* 5. Menu collant + 10. : un seul écouteur de défilement, calculé une fois par image */
  if (entete && actif('collant')) entete.classList.add('ap-entete');
  var attente = false;
  var surDefilement = function () {
    attente = false;
    var y = window.scrollY;
    racine.classList.toggle('ap-defile', y > 40);
    if (haut) haut.classList.toggle('ap-vu', y > window.innerHeight * 1.2);
  };
  window.addEventListener('scroll', function () {
    if (!attente) { attente = true; requestAnimationFrame(surDefilement); }
  }, { passive: true });
  surDefilement();

  /* 6. Retour visuel à l'appui (téléphone et ordinateur) : le bouton s'enfonce un peu */
  if (actif('appui') && !calme) {
    var appuye = null;
    var relacher = function () { if (appuye) { appuye.classList.remove('ap-appui'); appuye = null; } };
    document.addEventListener('pointerdown', function (e) {
      var b = e.target.closest && e.target.closest(BOUTONS);
      if (b) { appuye = b; b.classList.add('ap-appui'); }
    }, { passive: true });
    ['pointerup', 'pointercancel', 'dragstart'].forEach(function (t) { document.addEventListener(t, relacher, { passive: true }); });
  }

  /* 7. Menu déroulant : <div class="ap-deroule"><a>Lien</a><button class="ap-deroule-btn">…</button><ul class="ap-deroule-menu">…</ul></div>
        Sur grand écran seulement ; sur téléphone le menu du site reste comme avant
        (avec la classe ap-deroule--plat, les sous-liens y restent comme des liens ordinaires). */
  var bureau = window.matchMedia(reglage('bureau', '(min-width: 900px)'));
  var majBureau = function () { racine.classList.toggle('ap-bureau', bureau.matches); };
  majBureau();
  if (bureau.addEventListener) bureau.addEventListener('change', majBureau);
  if (actif('deroule')) {
    document.querySelectorAll('.ap-deroule').forEach(function (d) {
      var btn = d.querySelector('.ap-deroule-btn');
      if (!btn) return;
      var fermer = function () { d.classList.remove('ap-ouvert'); btn.setAttribute('aria-expanded', 'false'); };
      btn.addEventListener('click', function (e) {
        e.stopPropagation();
        var ouvert = !d.classList.contains('ap-ouvert');
        d.classList.toggle('ap-ouvert', ouvert);
        btn.setAttribute('aria-expanded', String(ouvert));
      });
      document.addEventListener('click', function (e) { if (!d.contains(e.target)) fermer(); });
      d.addEventListener('keydown', function (e) { if (e.key === 'Escape') { fermer(); btn.focus(); } });
      d.querySelectorAll('.ap-deroule-menu a').forEach(function (a) { a.addEventListener('click', fermer); });
    });
  }

  /* 4. Apparition au défilement : les blocs glissent de 24 px, une seule fois, sans jamais être cachés */
  var APPARITION = reglage('apparition', '');
  if (actif('apparition') && APPARITION && !calme && 'IntersectionObserver' in window) {
    var vigie = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('ap-entre');
        vigie.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    var preparer = function () {
      document.querySelectorAll(APPARITION).forEach(function (el, i) {
        if (el.dataset.apVu) return;
        el.dataset.apVu = '1';
        /* déjà à l'écran au chargement : il ne bouge pas */
        if (el.getBoundingClientRect().top < window.innerHeight) return;
        el.style.setProperty('--ap-delai', (i % 4) * 70 + 'ms');
        el.classList.add('ap-glisse');
        vigie.observe(el);
      });
    };
    preparer();
    window.addEventListener('load', preparer); /* cartes ajoutées par le script du site */
    document.addEventListener('transitionend', function (e) {
      var el = e.target;
      if (el.classList && el.classList.contains('ap-entre')) { el.classList.remove('ap-glisse', 'ap-entre'); el.style.removeProperty('--ap-delai'); }
    });
  }

  if (!souris) return;
  racine.classList.add('ap-souris');

  /* Une carte qui défile déjà de côté (carrousel) ne s'incline pas */
  var dansCarrousel = function (el) {
    for (var p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      var o = getComputedStyle(p).overflowX;
      if (o === 'auto' || o === 'scroll') return true;
    }
    return false;
  };

  /* 2 et 3. Halo qui suit la souris + carte qui s'incline (5° au plus, 2° pour une carte très large) */
  var carte = null, max = 5;
  var quitterCarte = function () {
    if (!carte) return;
    carte.classList.remove('ap-incline');
    carte.style.removeProperty('--ap-rx'); carte.style.removeProperty('--ap-ry');
    carte = null;
  };
  if (CARTES && (actif('halo') || actif('incline'))) {
    document.addEventListener('pointermove', function (e) {
      var c = e.target.closest && e.target.closest(CARTES);
      if (c !== carte) quitterCarte();
      if (!c) return;
      if (!c.dataset.apCarte) {
        c.dataset.apCarte = dansCarrousel(c) ? 'non' : 'oui';
        if (c.dataset.apCarte === 'oui') {
          if (getComputedStyle(c).position === 'static') c.classList.add('ap-relatif');
          /* le halo utilise ::after : on ne l'ajoute pas si la carte s'en sert déjà */
          if (actif('halo') && getComputedStyle(c, '::after').content === 'none') c.classList.add('ap-halo');
        }
      }
      if (c.dataset.apCarte !== 'oui') return;
      carte = c;
      var r = c.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      c.style.setProperty('--ap-mx', (x * 100).toFixed(1) + '%');
      c.style.setProperty('--ap-my', (y * 100).toFixed(1) + '%');
      if (actif('incline')) {
        max = r.width > 600 ? 2 : 5;
        c.style.setProperty('--ap-ry', ((x - 0.5) * 2 * max).toFixed(2) + 'deg');
        c.style.setProperty('--ap-rx', ((0.5 - y) * 2 * max).toFixed(2) + 'deg');
        c.classList.add('ap-incline');
      }
    }, { passive: true });
  }

  /* 1. Bouton magnétique : attiré vers la souris (8 px au plus) */
  var bouton = null;
  if (actif('magnetique')) {
    document.addEventListener('pointermove', function (e) {
      var b = e.target.closest && e.target.closest(BOUTONS + ', .ap-haut');
      if (b !== bouton && bouton) bouton.style.translate = '';
      bouton = b;
      if (!b) return;
      var r = b.getBoundingClientRect();
      var dx = (e.clientX - r.left - r.width / 2) / (r.width / 2);
      var dy = (e.clientY - r.top - r.height / 2) / (r.height / 2);
      b.style.translate = (dx * 8).toFixed(1) + 'px ' + (dy * 6).toFixed(1) + 'px';
    }, { passive: true });
  }

  /* 8. Curseur personnalisé : un anneau qui suit la flèche (la flèche normale reste) et grossit sur les liens */
  if (actif('curseur')) {
    var anneau = document.createElement('div');
    anneau.className = 'ap-curseur';
    anneau.setAttribute('aria-hidden', 'true');
    document.body.appendChild(anneau);
    var cx = -100, cy = -100, ax = -100, ay = -100, boucle = 0;
    var suivre = function () {
      ax += (cx - ax) * 0.22; ay += (cy - ay) * 0.22;
      anneau.style.transform = 'translate(' + ax.toFixed(1) + 'px,' + ay.toFixed(1) + 'px)';
      /* la boucle s'arrête dès que l'anneau a rattrapé la souris : rien ne tourne au repos */
      boucle = (Math.abs(cx - ax) > 0.3 || Math.abs(cy - ay) > 0.3) ? requestAnimationFrame(suivre) : 0;
    };
    document.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      if (!anneau.classList.contains('ap-vu')) { ax = e.clientX; ay = e.clientY; anneau.classList.add('ap-vu'); }
      cx = e.clientX; cy = e.clientY;
      anneau.classList.toggle('ap-lien', !!e.target.closest('a, button, summary, label, select, [role=button], [role=tab]'));
      if (!boucle) boucle = requestAnimationFrame(suivre);
    }, { passive: true });
    racine.addEventListener('pointerleave', function () { anneau.classList.remove('ap-vu'); });
  }
})();
