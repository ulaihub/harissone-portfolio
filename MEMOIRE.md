# Mémoire du projet : portfolio de Harissone

À lire au début de chaque nouvelle conversation sur ce site.

## Le porteur

- Il n'est pas technique : répondre en **français simple**, avec des captures pour montrer.
- Il décide : je propose avec une recommandation, puis j'attends son accord.
- Il fusionne sur `main` seulement quand il écrit « ouvre et fusionne ».
- Commits et PR : pas de nom de modèle d'IA.

## Le site

- `index.html` : le site entier (FR et EN, bouton en haut à droite). `assets/` : images.
- `_source/body.html` : la source d'origine. `_source/build.py`, `globe2.py`, `meta.py` et `opt.py`
  fabriquent `index.html`. `build.py` lit le modèle du skill `cinematic-portfolio` et un dossier de
  travail temporaire (variable `SP`). Si ce n'est plus disponible, **modifier directement `index.html`**
  (même contenu que `body.html`, une fois construit).
- `_source/tests/*.cjs` : tests Playwright (serveur local `python3 -m http.server 8765` dans le dossier
  du site). `check.cjs` vérifie qu'il n'y a ni débordement ni erreur sur ordinateur et téléphone.
- `_source/images/` : scripts qui ont flouté et monté les captures de Tara.
- Copie de travail sur claude.ai : artefact `4a865ce7-dead-44d7-b3b4-bd5d6955a311`. Le mettre à jour
  après chaque changement, avec la balise `<meta name="claude:search" content="off">` ajoutée après `</title>`.
  Dire « mis à jour », jamais « publié ».

## Ce qu'il y a sur le site

- **Récit narratif** : 9 grandes phrases entre les parties, et un fil de 9 chapitres dans la marge
  (Prologue, Parcours, Projets, Savoir-faire, Outils, Métier, Ils en parlent, Votre chapitre,
  Rencontrons-nous).
- **8 dossiers clients**, dans l'ordre : Tara, NFM Avocats, Intel HRC, Longstar, Bytes-Corp, Eureka,
  Thrust Techno, Speed High-Tech.
  - Chaque dossier s'ouvre sur une phrase (champ `tell`).
  - Chaque dossier se termine par une transition vers le suivant (champ `bridge`).
  - Entre deux projets d'une même entreprise, la transition est « Ensuite : » + la phrase du projet suivant.
- **Tara** : son produit (plateforme de livraison). Pas de mention d'Ulai Hub pour l'instant.
  - Les deux apps sont dans deux téléphones côte à côte qu'on fait glisser (5 écrans chacune).
  - Le back-office est dans un écran d'ordinateur qu'on fait glisser (5 écrans).
  - Numéros de téléphone, course d'essai, frais et références techniques sont floutés.
  - Ne jamais montrer : tarifs, part du livreur ou de Tara, agences, finances, recettes.
- **Le téléphone qui défile tout seul** sur NFM, BytesDesk et Longstar. Mode léger sur les petits
  téléphones.
- **Atome des outils**, avec les liens vers les projets : Flutter, Dart, Kotlin, Swift (iOS),
  TypeScript, PostgreSQL (avec PL/pgSQL), Shell · Bash, Python, etc.
- **Terminal** (Ctrl K) : `work` liste les 8 dossiers, `open 1` à `open 8`.
- **Fiche « L'essentiel en 30 s »** : texte court sur téléphone. Projets clés et « Ils m'ont fait
  confiance », sans dates ni postes.

## Règles décidées avec lui

- Le site parle **aux clients**, dans l'esprit freelance : « Disponible pour vos projets ».
  - Le chapitre « Aujourd'hui » ne cite pas d'employeur.
  - Les projets faits avec Bytes-Corp disent « Avec Bytes-Corp » (BytesDesk : « Pour Bytes-Corp »).
  - Ne jamais présenter Bytes-Corp comme un client.
- **Ne jamais dire s'il a travaillé seul ou en équipe** : décrire seulement ce qu'il a fait.
- **Ne jamais inventer** de fait sur lui.
- Intel HRC : ne publier **aucun** montant, volume, liste de pays ni nombre de types de contrats.
- Pas de bouton « Voir le code » pour Tara : le code est sous licence fermée.
- Le téléphone et l'adresse du CV ne vont pas sur le site. Seuls le WhatsApp et la ligne d'appel publiés
  sont autorisés.
- Couleur de chaque dossier = image de marque du client.
- Les informations de son contrat de travail ne vont **jamais** dans le dépôt ni sur le site.

## En attente de son signal

1. **Noms de domaine** harissone.com et harissonefares.com, puis l'hébergement (avec la compression
   des fichiers).
2. **GoatCounter** (compteur de visites). Ne jamais lui demander son mot de passe.
3. **IA du portfolio** : transformer `ask` du terminal en vraie IA, via **Cloudflare Workers** (pas sur
   le serveur de Tara), avec un plafond de dépenses, une limite de questions et des réponses tirées du
   site seulement. Il collera lui-même la clé dans Cloudflare, jamais dans la conversation.
4. **Modèle de devis** au style du portfolio (PDF A4), puis un brouillon de devis préparé
   automatiquement à partir du formulaire « Lancer un projet ». Lui le relit avant de l'envoyer.
   Questions à lui poser :
   - le nom sur le devis (le sien, conseillé) ;
   - son NIU ;
   - l'acompte (50/50 ou 40/30/30) ;
   - les moyens de paiement ;
   - la durée de validité (30 jours ?) ;
   - le nombre de retouches.
5. **Longstar** : une capture d'accueil plus nette (envoyée en fichier), puis une capture du vrai site
   en ligne.
6. Ensuite, si il le souhaite : un message type pour démarcher des clients, une liste de cibles à Douala.

## Rappels pour lui

- Montrer les articles 9 (secret) et 10 (exclusivité) de son contrat à un avocat.
- Ne jamais prendre un client de Bytes-Corp. Ne pas travailler pour ses clients pendant ses heures ni
  sur le matériel de Bytes-Corp. Ne pas réutiliser leur code.
- Démissionner proprement, avec le préavis, le jour venu.
- Si Bytes-Corp ou un de ses clients demande de retirer un dossier : le faire (5 minutes).
