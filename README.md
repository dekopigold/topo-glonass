# Topo Glonass · Mesurer juste, construire sereinement

Site vitrine de **Topo Glonass**, agence de topographie (Kpalimé, Togo).

**En ligne : [dekopigold.github.io/topo-glonass](https://dekopigold.github.io/topo-glonass/)**

> Version maquette : les informations encore à valider avec le client portent la mention « à confirmer » sur le site.

## Ce que fait le site

- Présente l'agence et ses atouts (précision centimétrique, délais, formats livrés)
- Détaille six services : levé topographique, bornage, implantation, lotissement, drone, GNSS ; chacun a son bouton « Demander un devis » qui ouvre WhatsApp avec un message prérempli
- Explique la méthode en quatre étapes
- Répond aux questions fréquentes (prix, papiers, zone d'intervention, bornage ou levé)
- Formulaire de contact qui prépare le message WhatsApp (service, lieu, surface) ; rien n'est envoyé ni stocké par le site

## Modifier le contenu

Presque tout se change dans **`js/data.js`** :

| Pour… | Modifier |
|---|---|
| Numéro WhatsApp | `SITE.whatsapp` (format `228XXXXXXXX`, sans + ni espaces) |
| Téléphone, e-mail, adresse, horaires | `SITE` |
| Ajouter ou changer un service | `SERVICES` (`photo` = identifiant Unsplash, ou remplacer par une photo locale) |
| Étapes de la méthode | `ETAPES` |
| Chiffres clés | `ATOUTS` |
| Questions fréquentes | `FAQ` (penser à reporter les changements dans les données structurées de `index.html`) |
| Crédits photos | `CREDITS` |

Les textes fixes (accueil, à propos) sont dans `index.html`.

## À demander au client

- [x] Numéro WhatsApp et téléphone : +228 93 00 94 99 (donné le 10/12/2026)
- [ ] Adresse précise du bureau, horaires, e-mail
- [ ] Forme juridique (SARL, SARLU, entreprise individuelle…), RCCM, NIF
- [ ] Nom et qualification du géomètre responsable, agrément ou inscription à l'ordre des géomètres
- [ ] Histoire de l'agence (année de création, nombre de projets, clients références)
- [ ] Liste réelle des services : le service drone est marqué « à confirmer »
- [ ] Délai de devis (le site dit « 48 h, à confirmer ») et fourchettes de prix si le client veut les afficher
- [ ] Zone d'intervention (Kpalimé seulement, région des Plateaux, tout le Togo ?)
- [ ] Faire valider le logo et la charte graphique par le client (`img/logo.svg`, `img/logo-clair.svg` et `img/favicon.svg` viennent de la charte)
- [ ] Vraies photos de l'équipe, du matériel et de chantiers, pour remplacer les photos Unsplash
- [ ] Réseaux sociaux (Facebook, TikTok, LinkedIn)

## Charte graphique

Le site suit la charte de l'identité visuelle : bleu nuit `#14283F`, crème `#F7F4EC`, ocre `#B88B54` pour les filets et courbes de niveau, orange `#E8602C` réservé aux boutons et aux repères. Titres en Jost, texte en Inter. Le texte sur les boutons orange est en encre `#1B1F24` (contraste 4,84 : 1) ; l'orange et l'ocre ne servent jamais de couleur de texte sur fond clair. Les couleurs sont dans les variables en tête de `css/style.css`.

## Images

- Photos libres de droits d'**Unsplash** (licence Unsplash : usage commercial gratuit), chargées depuis `images.unsplash.com` avec la taille adaptée à l'écran, et créditées dans le pied de page.
- **Pinterest** a servi d'inspiration pour l'ambiance (couleurs, mise en page). Ses images ne sont pas reprises : elles appartiennent à leurs auteurs et Pinterest n'accorde aucun droit de réutilisation.

## Technique

- HTML, CSS et JavaScript sans dépendance ni compilation, pensé d'abord pour le téléphone
- Animations (`js/animations-pme.js` + `css/animations-pme.css`) : bouton magnétique, halo, cartes inclinées, apparition au défilement, menu collant qui se resserre, retour au survol et à l'appui, menu déroulant des services, curseur, défilement doux, bouton retour en haut. Les effets liés à la souris ne tournent que sur ordinateur ; tout s'arrête si le visiteur demande moins d'animations
- Sécurité : politique CSP en balise `<meta>` (aucun script en ligne, images limitées au site et à Unsplash)
- GitHub Pages : « Deploy from a branch » (`main`, racine), mise en ligne à chaque push

## Référencement Google

Déjà en place : titre et description avec « géomètre », « topographe », « Kpalimé », « levé », « bornage » ; URL canonique ; aperçu de partage (WhatsApp, Facebook) ; données structurées (agence, site, FAQ) ; `sitemap.xml` et `robots.txt`.

À faire une fois :

1. **Search Console** : ajouter la propriété « Préfixe de l'URL » `https://dekopigold.github.io/topo-glonass/`, validation par balise HTML à coller dans `<head>` de `index.html`.
2. Envoyer `sitemap.xml`, puis « Inspection de l'URL » → « Demander l'indexation ».
3. **Google Business Profile** créé par le client (catégorie « Géomètre »), avec le lien vers le site.

```
index.html          la page
css/style.css       la mise en forme
js/data.js          le contenu modifiable
js/main.js          l'affichage, le menu et le formulaire WhatsApp
js/animations-pme.js / css/animations-pme.css   les 10 animations
img/                logo provisoire, favicon, logo DEKOPI GOLD
```
