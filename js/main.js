/* Affichage du site Topo Glonass à partir de js/data.js */
(function () {
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var echap = function (t) {
    return String(t).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };

  /* Lien WhatsApp : avec le numéro s'il est renseigné, sinon WhatsApp demande le destinataire */
  var lienWa = function (texte) {
    return 'https://wa.me/' + (SITE.whatsapp || '') + '?text=' + encodeURIComponent(texte);
  };
  var majLiensWa = function () {
    document.querySelectorAll('[data-wa]').forEach(function (a) {
      a.href = lienWa(a.getAttribute('data-wa'));
      a.target = '_blank';
      a.rel = 'noopener';
    });
  };

  /* Textes du client (adresse, téléphone…) */
  document.querySelectorAll('[data-site]').forEach(function (el) {
    var v = SITE[el.getAttribute('data-site')];
    if (v) el.textContent = v;
  });

  /* Atouts */
  $('#atouts').innerHTML = ATOUTS.map(function (a) {
    return '<li class="atout"><strong>' + echap(a.chiffre) + '</strong><span>' + echap(a.texte) + '</span></li>';
  }).join('');

  /* Services */
  $('#liste-services').innerHTML = SERVICES.map(function (s) {
    var msg = 'Bonjour Topo Glonass, je souhaite un devis pour : ' + s.titre + '. Mon terrain se trouve à : ';
    return '<article class="service" id="service-' + s.id + '">' +
      '<div class="service-photo"><img loading="lazy" width="800" height="560" alt="' + echap(s.alt) + '"' +
      ' src="' + unsplash(s.photo, 800) + '&h=560"' +
      ' srcset="' + unsplash(s.photo, 480) + '&h=336 480w, ' + unsplash(s.photo, 800) + '&h=560 800w"' +
      ' sizes="(min-width: 980px) 33vw, (min-width: 640px) 50vw, 100vw"></div>' +
      '<div class="service-corps">' +
      '<h3>' + echap(s.titre) + (s.aConfirmer ? ' <span class="badge">à confirmer</span>' : '') + '</h3>' +
      '<p>' + echap(s.texte) + '</p>' +
      '<p class="pour"><strong>Pour :</strong> ' + echap(s.pour) + '</p>' +
      '<a class="lien-wa" data-wa="' + echap(msg) + '" href="https://wa.me/">Demander un devis →</a>' +
      '</div></article>';
  }).join('');

  /* Menu déroulant des services et liste du formulaire */
  $('#menu-services').innerHTML = SERVICES.map(function (s) {
    return '<li><a href="#service-' + s.id + '">' + echap(s.titre) + '</a></li>';
  }).join('');
  $('#choix-service').innerHTML = SERVICES.map(function (s) {
    return '<option>' + echap(s.titre) + '</option>';
  }).join('') + '<option>Autre / je ne sais pas</option>';

  /* Étapes */
  $('#etapes').innerHTML = ETAPES.map(function (e, i) {
    return '<li class="etape"><span class="etape-num">' + (i + 1) + '</span><div><h3>' + echap(e.titre) + '</h3><p>' + echap(e.texte) + '</p></div></li>';
  }).join('');

  /* FAQ */
  $('#faq-liste').innerHTML = FAQ.map(function (f, i) {
    return '<details' + (i === 0 ? ' open' : '') + '><summary>' + echap(f.q) + '</summary><p>' + echap(f.r) + '</p></details>';
  }).join('');

  /* Crédits photos */
  var vus = {};
  $('#credits').innerHTML = CREDITS.filter(function (c) {
    if (vus[c.auteur]) return false;
    vus[c.auteur] = 1; return true;
  }).map(function (c) {
    return '<a href="' + echap(c.lien) + '" target="_blank" rel="noopener">' + echap(c.auteur) + '</a>';
  }).join(', ');

  majLiensWa();
  $('#annee').textContent = new Date().getFullYear();

  /* Formulaire : prépare le message WhatsApp (aucune donnée n'est envoyée au site) */
  var form = $('#formulaire');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var lieu = (d.get('lieu') || '').trim();
    var aide = $('#form-aide');
    if (!lieu) {
      aide.textContent = 'Indiquez où se trouve le terrain : c\'est le plus utile pour le devis.';
      form.elements.lieu.focus();
      return;
    }
    var lignes = ['Bonjour Topo Glonass,'];
    if ((d.get('nom') || '').trim()) lignes.push('Je suis ' + d.get('nom').trim() + '.');
    lignes.push('Service souhaité : ' + d.get('service'));
    lignes.push('Lieu du terrain : ' + lieu);
    if ((d.get('surface') || '').trim()) lignes.push('Surface : ' + d.get('surface').trim());
    if ((d.get('message') || '').trim()) lignes.push('Précisions : ' + d.get('message').trim());
    lignes.push('Merci de m\'envoyer un devis.');
    aide.textContent = 'Le message est prêt dans WhatsApp, il ne reste qu\'à l\'envoyer.';
    window.open(lienWa(lignes.join('\n')), '_blank', 'noopener');
  });

  /* Menu sur téléphone */
  var bouton = $('.nav-toggle');
  var nav = $('#nav');
  var fermer = function () {
    document.body.classList.remove('menu-ouvert');
    bouton.setAttribute('aria-expanded', 'false');
    bouton.setAttribute('aria-label', 'Ouvrir le menu');
    bouton.textContent = '☰';
  };
  bouton.addEventListener('click', function () {
    var ouvert = !document.body.classList.contains('menu-ouvert');
    document.body.classList.toggle('menu-ouvert', ouvert);
    bouton.setAttribute('aria-expanded', String(ouvert));
    bouton.setAttribute('aria-label', ouvert ? 'Fermer le menu' : 'Ouvrir le menu');
    bouton.textContent = ouvert ? '✕' : '☰';
  });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) fermer(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') fermer(); });

  /* Accueil : halo lumineux ambré qui suit la souris (ordinateur seulement, coupé si moins d'animations demandé) */
  var hero = $('.hero');
  if (hero && window.matchMedia('(hover: hover) and (pointer: fine)').matches &&
      !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var lx = 0, ly = 0, cx = 0, cy = 0, rafHalo = 0, init = false;
    var bouger = function () {
      cx += (lx - cx) * 0.18; cy += (ly - cy) * 0.18;
      hero.style.setProperty('--lx', cx.toFixed(1) + 'px');
      hero.style.setProperty('--ly', cy.toFixed(1) + 'px');
      rafHalo = (Math.abs(lx - cx) + Math.abs(ly - cy) > 0.5) ? requestAnimationFrame(bouger) : 0;
    };
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      lx = e.clientX - r.left; ly = e.clientY - r.top;
      if (!init) { cx = lx; cy = ly; init = true; }
      hero.classList.add('lumiere-on');
      if (!rafHalo) rafHalo = requestAnimationFrame(bouger);
    });
    hero.addEventListener('pointerleave', function () { hero.classList.remove('lumiere-on'); init = false; });
  }

  /* Section visible soulignée dans le menu */
  var liens = {};
  nav.querySelectorAll(':scope > a, :scope > .ap-deroule > a').forEach(function (a) {
    liens[a.getAttribute('href').slice(1)] = a;
  });
  if ('IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (en) {
        if (!en.isIntersecting) return;
        Object.keys(liens).forEach(function (id) { liens[id].classList.toggle('actif', id === en.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(liens).forEach(function (id) { var s = document.getElementById(id); if (s) obs.observe(s); });
  }
})();
