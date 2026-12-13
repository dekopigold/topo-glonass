/* Affichage du site Topo Glonass à partir de js/data.js.
   Chaque bloc est isolé : si l'un échoue sur un navigateur (ancien Safari, navigateur intégré…),
   les autres, et surtout le menu, continuent de fonctionner. */
(function () {
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var echap = function (t) {
    return String(t).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  var essai = function (f) {
    try { f(); } catch (e) { if (window.console && console.error) console.error(e); }
  };
  var rendre = function (sel, html) { var el = $(sel); if (el) el.innerHTML = html; };

  /* Lien WhatsApp : avec le numéro s'il est renseigné, sinon WhatsApp demande le destinataire */
  var lienWa = function (texte) {
    return 'https://wa.me/' + (SITE.whatsapp || '') + '?text=' + encodeURIComponent(texte);
  };
  var majLiensWa = function () {
    var liens = document.querySelectorAll('[data-wa]');
    for (var i = 0; i < liens.length; i++) {
      liens[i].href = lienWa(liens[i].getAttribute('data-wa'));
      liens[i].target = '_blank';
      liens[i].rel = 'noopener';
    }
  };

  /* Menu sur téléphone : en premier, pour qu'il marche même si un autre bloc échoue */
  var nav = $('#nav');
  essai(function () {
    var bouton = $('.nav-toggle');
    if (!bouton || !nav) return;
    var fermer = function () {
      document.body.classList.remove('menu-ouvert');
      bouton.setAttribute('aria-expanded', 'false');
      bouton.setAttribute('aria-label', 'Ouvrir le menu');
      bouton.textContent = '☰';
    };
    bouton.addEventListener('click', function () {
      var ouvert = !document.body.classList.contains('menu-ouvert');
      if (ouvert) document.body.classList.add('menu-ouvert'); else document.body.classList.remove('menu-ouvert');
      bouton.setAttribute('aria-expanded', String(ouvert));
      bouton.setAttribute('aria-label', ouvert ? 'Fermer le menu' : 'Ouvrir le menu');
      bouton.textContent = ouvert ? '✕' : '☰';
    });
    nav.addEventListener('click', function (e) {
      var n = e.target;
      while (n && n !== nav) { if (n.tagName === 'A') { fermer(); return; } n = n.parentNode; }
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') fermer(); });
  });

  /* Textes du client (adresse, téléphone…) */
  essai(function () {
    var els = document.querySelectorAll('[data-site]');
    for (var i = 0; i < els.length; i++) {
      var v = SITE[els[i].getAttribute('data-site')];
      if (v) els[i].textContent = v;
    }
  });

  /* Atouts */
  essai(function () {
    rendre('#atouts', ATOUTS.map(function (a) {
      return '<li class="atout"><strong>' + echap(a.chiffre) + '</strong><span>' + echap(a.texte) + '</span></li>';
    }).join(''));
  });

  /* Services */
  essai(function () {
    rendre('#liste-services', SERVICES.map(function (s) {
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
    }).join(''));
  });

  /* Menu déroulant des services et liste du formulaire */
  essai(function () {
    rendre('#menu-services', SERVICES.map(function (s) {
      return '<li><a href="#service-' + s.id + '">' + echap(s.titre) + '</a></li>';
    }).join(''));
    rendre('#choix-service', SERVICES.map(function (s) {
      return '<option>' + echap(s.titre) + '</option>';
    }).join('') + '<option>Autre / je ne sais pas</option>');
  });

  /* Étapes */
  essai(function () {
    rendre('#etapes', ETAPES.map(function (e, i) {
      return '<li class="etape"><span class="etape-num">' + (i + 1) + '</span><div><h3>' + echap(e.titre) + '</h3><p>' + echap(e.texte) + '</p></div></li>';
    }).join(''));
  });

  /* FAQ (une version fixe existe aussi dans index.html, au cas où ce script ne tourne pas) */
  essai(function () {
    rendre('#faq-liste', FAQ.map(function (f, i) {
      return '<details' + (i === 0 ? ' open' : '') + '><summary>' + echap(f.q) + '</summary><p>' + echap(f.r) + '</p></details>';
    }).join(''));
  });

  /* Crédits photos */
  essai(function () {
    var vus = {};
    rendre('#credits', CREDITS.filter(function (c) {
      if (vus[c.auteur]) return false;
      vus[c.auteur] = 1; return true;
    }).map(function (c) {
      return '<a href="' + echap(c.lien) + '" target="_blank" rel="noopener">' + echap(c.auteur) + '</a>';
    }).join(', '));
  });

  essai(majLiensWa);
  essai(function () { var a = $('#annee'); if (a) a.textContent = new Date().getFullYear(); });

  /* Formulaire : prépare le message WhatsApp (aucune donnée n'est envoyée au site) */
  essai(function () {
    var form = $('#formulaire');
    if (!form) return;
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
  });

  /* Accueil : halo lumineux ambré qui suit la souris (ordinateur seulement, coupé si moins d'animations demandé) */
  essai(function () {
    var hero = $('.hero');
    if (!hero || !window.matchMedia) return;
    if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches ||
        window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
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
  });

  /* Section visible soulignée dans le menu */
  essai(function () {
    if (!nav || !('IntersectionObserver' in window)) return;
    var liens = {};
    var ajouter = function (a) { if (a && a.tagName === 'A') liens[a.getAttribute('href').slice(1)] = a; };
    for (var i = 0; i < nav.children.length; i++) {
      var el = nav.children[i];
      if (el.tagName === 'A') ajouter(el);
      else if (el.firstElementChild) ajouter(el.firstElementChild);
    }
    var obs = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (en) {
        if (!en.isIntersecting) return;
        Object.keys(liens).forEach(function (id) {
          if (id === en.target.id) liens[id].classList.add('actif'); else liens[id].classList.remove('actif');
        });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(liens).forEach(function (id) { var s = document.getElementById(id); if (s) obs.observe(s); });
  });
})();
