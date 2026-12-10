/* =============================================================
   Contenu modifiable du site Topo Glonass.
   Tout ce qui est marqué « à confirmer » attend la validation du client
   (voir la liste « À demander au client » dans README.md).
   ============================================================= */

var SITE = {
  nom: 'Topo Glonass',
  ligne: 'Agence de topographie · forme juridique à confirmer',
  slogan: 'Mesurer juste, construire sereinement',
  /* Numéro WhatsApp au format international, sans + ni espaces (ex. '22890000000').
     Vide tant que le client ne l'a pas donné : les boutons ouvrent alors WhatsApp
     sans destinataire, avec le message prérempli. */
  whatsapp: '',
  telephone: 'à confirmer',
  email: 'à confirmer',
  adresse: 'Kpalimé, Togo (adresse à confirmer)',
  horaires: 'Du lundi au samedi (horaires à confirmer)'
};

/* Lien d'image Unsplash (hébergement Unsplash, recadrage à la volée).
   Photos sous licence Unsplash : usage commercial gratuit, crédit apprécié (voir CREDITS). */
function unsplash(id, largeur) {
  return 'https://images.unsplash.com/photo-' + id + '?auto=format&fit=crop&q=70&w=' + (largeur || 900);
}

var SERVICES = [
  {
    id: 'leve',
    titre: 'Levé topographique',
    texte: "Relevé précis de votre terrain : limites, altitudes, bâtiments, arbres, réseaux. Vous recevez un plan coté prêt pour l'architecte ou le bureau d'études.",
    pour: 'Achat de terrain, projet de construction, étude',
    photo: '1771068807150-2cab0734d25b',
    alt: 'Géomètre réglant un instrument de mesure dans un champ'
  },
  {
    id: 'bornage',
    titre: 'Bornage et délimitation',
    texte: "Pose ou recherche des bornes, en présence des voisins si besoin, pour savoir exactement où s'arrête votre parcelle et éviter les litiges.",
    pour: 'Vente, achat, conflit de limites',
    photo: '1628158088791-89567a8e84ec',
    alt: 'Technicien en gilet et casque tenant une canne de mesure'
  },
  {
    id: 'implantation',
    titre: 'Implantation de bâtiments',
    texte: "Report sur le terrain des axes et des niveaux du plan de l'architecte, pour que les fondations soient posées au bon endroit, à la bonne hauteur.",
    pour: 'Entreprises de BTP, maîtres d\'ouvrage',
    photo: '1682663810771-89d21838530f',
    alt: 'Instrument de topographie sur trépied devant un chantier'
  },
  {
    id: 'lotissement',
    titre: 'Lotissement et morcellement',
    texte: "Découpage d'un grand terrain en lots, tracé des voies et plan de lotissement à présenter aux services compétents.",
    pour: 'Propriétaires, promoteurs, collectivités',
    photo: '1773215023063-e662ea91a69c',
    alt: "Vue aérienne d'un nouveau lotissement en construction"
  },
  {
    id: 'drone',
    titre: 'Photogrammétrie par drone',
    texte: "Prise de vue aérienne pour cartographier vite un grand site : orthophoto, modèle de terrain, calcul de volumes de remblai ou de carrière.",
    pour: 'Grands terrains, carrières, suivi de chantier',
    photo: '1473968512647-3e447244af8f',
    alt: 'Drone en vol dans le ciel',
    aConfirmer: true
  },
  {
    id: 'gnss',
    titre: 'Mesures GNSS et calcul de surface',
    texte: "Positionnement par satellites (GPS, GLONASS, Galileo) pour rattacher votre terrain aux coordonnées officielles et calculer sa surface réelle.",
    pour: 'Dossier de titre foncier, vérification de surface',
    photo: '1778041582108-2e765e738c8a',
    alt: 'Récepteur de mesure jaune installé en extérieur'
  }
];

var ETAPES = [
  { titre: 'Vous nous écrivez', texte: 'Sur WhatsApp, dites-nous ce que vous voulez faire et où se trouve le terrain. Une photo ou un ancien plan aide beaucoup.' },
  { titre: 'Devis clair', texte: 'Nous vous envoyons le prix, le délai et la liste des papiers utiles avant de nous déplacer.' },
  { titre: 'Mesures sur le terrain', texte: "L'équipe vient avec le matériel (station totale, récepteur GNSS) et fait les relevés, en votre présence si vous le souhaitez." },
  { titre: 'Plan livré', texte: 'Vous recevez le plan signé, en papier et en fichier (PDF, DWG), avec les explications pour la suite de vos démarches.' }
];

var ATOUTS = [
  { chiffre: 'cm', texte: 'Précision centimétrique avec station totale et GNSS' },
  { chiffre: '48 h', texte: 'Délai de devis visé (à confirmer)' },
  { chiffre: 'PDF + DWG', texte: 'Plans livrés en papier et en fichier' }
];

var FAQ = [
  { q: "Pourquoi faire appel à un géomètre avant d'acheter un terrain ?", r: "Pour vérifier que la surface et les limites vendues correspondent à la réalité, et que le terrain n'empiète pas sur une voie ou une parcelle voisine. C'est la meilleure protection contre les litiges." },
  { q: 'Combien coûte un levé topographique ?', r: "Le prix dépend de la surface, de l'accès et du type de plan demandé. Envoyez-nous la localisation et la surface approximative sur WhatsApp pour recevoir un devis (tarifs à confirmer)." },
  { q: "Quels papiers faut-il préparer ?", r: "Une pièce d'identité, le reçu ou la convention de vente, et tout ancien plan du terrain si vous en avez un. Pour une demande de titre foncier, nous vous indiquons la liste complète." },
  { q: 'Intervenez-vous hors de Kpalimé ?', r: "Oui, sur demande, dans tout le pays. Les frais de déplacement sont indiqués dans le devis (zone d'intervention à confirmer)." },
  { q: 'Quelle est la différence entre bornage et levé topographique ?', r: "Le levé décrit le terrain (relief, constructions, limites existantes). Le bornage fixe les limites de la propriété avec des bornes posées au sol, souvent en présence des voisins." }
];

/* Crédits photos (licence Unsplash). Pinterest a servi d'inspiration pour l'ambiance uniquement :
   ses images appartiennent à leurs auteurs et ne sont pas reprises sur le site. */
var CREDITS = [
  { auteur: 'Agustín Pimentel', lien: 'https://unsplash.com/photos/man-in-orange-vest-uses-surveying-equipment-outdoors-l2_XkKXObm0', sujet: 'accueil' },
  { auteur: 'Nazmul ahsan Meraz', lien: 'https://unsplash.com/photos/man-using-a-surveying-instrument-in-a-field-F5VewOu-3Jo', sujet: 'levé topographique' },
  { auteur: 'Valerie V', lien: 'https://unsplash.com/photos/man-in-black-and-yellow-jacket-wearing-red-helmet-holding-black-and-white-stick-PDjpA1yeonw', sujet: 'bornage' },
  { auteur: 'Valerie V', lien: 'https://unsplash.com/photos/a-tripod-with-a-camera-attached-to-it-in-front-of-a-construction-site-OO4laKg2HS0', sujet: 'implantation' },
  { auteur: 'Iain', lien: 'https://unsplash.com/photos/aerial-view-of-a-new-housing-development-construction-site-nsevmnDU7FM', sujet: 'lotissement' },
  { auteur: 'Jason Mavrommatis', lien: 'https://unsplash.com/photos/drone-flying-in-sky-XYrjl3j7smo', sujet: 'drone' },
  { auteur: 'Nasim Uddin', lien: 'https://unsplash.com/photos/a-yellow-surveying-instrument-stands-outdoors-MK2ZSaI0W2k', sujet: 'GNSS' },
  { auteur: 'Nazmul ahsan Meraz', lien: 'https://unsplash.com/photos/surveyor-using-a-total-station-in-a-grassy-field-OIZPlqDEbPM', sujet: 'méthode' }
];
