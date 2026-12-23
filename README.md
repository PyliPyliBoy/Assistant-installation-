# Assistant Installation

Assistant Installation est un site statique en français qui aide une personne à trouver le bon guide selon son appareil. Il sépare les télévisions, les ordinateurs, les mobiles et les tablettes, puis affiche uniquement les applications et les méthodes compatibles avec le choix effectué.

Le projet fonctionne avec des fichiers HTML, CSS, JavaScript et JSON. Il ne demande ni base de données, ni serveur applicatif, ni compte utilisateur.

## Ce que le site propose

- Une sélection de l’appareil avant l’affichage du catalogue.
- Des applications classées par support et par catégorie.
- Des fiches d’installation, de configuration et de dépannage.
- Des étapes numérotées avec images, liens et sources identifiées.
- Des liens partageables qui rouvrent la bonne fiche et la bonne étape.
- Un affichage adapté au téléphone, à la tablette, à l’ordinateur et à la TV.
- Une navigation au clavier avec des états de focus visibles.
- Une reprise du dernier parcours enregistré localement dans le navigateur.
- Une distinction entre éditeur officiel, boutique, projet tiers et miroir administrateur.

## Structure du projet

```text
.
├── index.html                         Page principale
├── src/
│   ├── app.js                          Logique interactive et navigation
│   └── styles.css                      Design, responsive et accessibilité
├── data/
│   └── site-data.json                  Catalogue public et guides
├── assets/
│   ├── app-icons/                      Icônes des applications
│   ├── guides/                         Captures des tutoriels
│   ├── methods/                        Images des méthodes spéciales
│   └── store-icons/                    Icônes des boutiques et sources
├── tools/
│   └── update_nuvio_releases.py        Synchronisation des releases GitHub
├── tests/                              Tests de qualité du catalogue
└── .github/workflows/
    └── update-catalog-releases.yml     Mise à jour automatique quotidienne
```

## Mise en ligne sur GitHub Pages, étape par étape

### 1. Créer un compte GitHub

1. Ouvre [github.com](https://github.com/).
2. Clique sur **Sign up**.
3. Confirme ton adresse e-mail.
4. Connecte-toi à ton compte.

### 2. Créer le dépôt

1. Ouvre la page [github.com/new](https://github.com/new).
2. Choisis un nom simple, par exemple `assistant-installation`.
3. Choisis **Public** si le site doit être accessible à tout le monde.
4. Ne coche pas l’option qui crée automatiquement un README si tu utilises déjà celui fourni dans ce projet.
5. Clique sur **Create repository**.

Le dépôt doit rester public pour un hébergement GitHub Pages gratuit classique. Ne place jamais de mot de passe, de clé privée, de token, d’adresse IPTV personnelle ou de fichier confidentiel dans ce dépôt.

### 3. Envoyer les fichiers sans utiliser la ligne de commande

Cette méthode convient si tu débutes.

1. Ouvre ton nouveau dépôt.
2. Clique sur **Add file**, puis **Upload files**.
3. Décompresse l’archive du projet sur ton ordinateur.
4. Sélectionne tous les fichiers et dossiers décompressés.
5. Vérifie que `index.html` se trouve à la racine du dépôt.
6. Vérifie aussi que les dossiers `src`, `data`, `assets`, `tools`, `tests` et `.github` sont bien présents.
7. En bas de la page, écris un message comme `Mise en ligne initiale`.
8. Clique sur **Commit changes**.

Le dossier `.github` peut être masqué par certains explorateurs de fichiers. Il est indispensable : il contient l’automatisation des versions.

### 4. Envoyer les fichiers avec Git, si Git est installé

Ouvre un terminal dans le dossier du projet :

```bash
git init
git branch -M main
git add .
git commit -m "Mise en ligne initiale"
git remote add origin https://github.com/TON-COMPTE/assistant-installation.git
git push -u origin main
```

Remplace `TON-COMPTE` par ton identifiant GitHub et adapte le nom du dépôt si nécessaire.

Si Git demande un mot de passe, GitHub demande généralement un Personal Access Token à la place du mot de passe. La méthode la plus simple pour débuter reste l’envoi par **Upload files** dans l’interface GitHub.

### 5. Activer GitHub Pages

1. Dans le dépôt, ouvre **Settings**.
2. Dans le menu de gauche, ouvre **Pages**.
3. Dans **Build and deployment**, choisis **Deploy from a branch**.
4. Sélectionne la branche `main`.
5. Sélectionne le dossier `/ (root)`.
6. Clique sur **Save**.
7. Attends quelques instants, puis recharge la page **Settings → Pages**.
8. GitHub affiche l’adresse publique du site.

Pour un dépôt nommé `assistant-installation`, l’adresse ressemble à :

```text
https://TON-COMPTE.github.io/assistant-installation/
```

Le chemin `/assistant-installation/` est normal pour un dépôt de projet. Les liens relatifs du projet sont prévus pour fonctionner avec ce chemin.

La documentation GitHub officielle est disponible dans [le guide GitHub Pages](https://docs.github.com/en/pages/quickstart) et dans la page sur [la source de publication](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

### 6. Vérifier la première publication

1. Ouvre **Settings → Pages**.
2. Clique sur le lien public affiché par GitHub.
3. Vérifie que la page d’accueil apparaît.
4. Choisis un appareil.
5. Ouvre une fiche.
6. Passe entre **Présentation**, **Installer**, **Configurer** et **Dépannage**.
7. Copie le lien d’une étape et ouvre-le dans une fenêtre privée.
8. Vérifie que les images, les icônes et les liens s’ouvrent correctement.

Si le site affiche l’ancien contenu, attends quelques minutes puis recharge avec `Ctrl + F5` sur Windows/Linux ou `Cmd + Shift + R` sur macOS.

## Activer l’actualisation automatique des versions

Le fichier `.github/workflows/update-catalog-releases.yml` vérifie chaque jour les dernières releases GitHub des applications qui possèdent une source officielle exploitable.

L’action couvre notamment :

- Nuvio TV ;
- Nuvio Mobile ;
- Nuvio Desktop ;
- NuvioWeb / NuvioTVSmart ;
- Nuvio Plus TV et Mobile ;
- Alder ;
- IPVIO Stream ;
- Nyx Player.

Elle récupère la version, la date, le lien de release et les fichiers publiés. Elle actualise `data/site-data.json`, lance les tests, puis crée un commit seulement si quelque chose a changé.

### Vérifier les permissions de l’action

1. Ouvre **Settings → Actions → General**.
2. Dans **Workflow permissions**, choisis **Read and write permissions**.
3. Enregistre.
4. Ouvre l’onglet **Actions** du dépôt.
5. Sélectionne **Actualiser les releases du catalogue**.
6. Clique sur **Run workflow**.
7. Choisis la branche `main`, puis confirme avec **Run workflow**.

Le workflow utilise uniquement le `GITHUB_TOKEN` fourni par GitHub Actions. Aucun token personnel ne doit être ajouté dans le code.

### Comprendre le rythme des mises à jour

L’action est planifiée tous les jours à 06:17 UTC. Elle peut aussi être lancée manuellement.

Une nouvelle version détectée modifie le JSON, puis le push déclenche la publication GitHub Pages si Pages utilise la branche `main`. La mise à jour n’est donc pas affichée dans le navigateur avant la fin du workflow et de la publication Pages.

Stremio, KDTIVI et Fjord Player utilisent leurs boutiques ou leurs sites officiels pour leurs mises à jour. Le projet ne fabrique pas de numéro de version lorsqu’une source automatique fiable n’est pas disponible.

## Tester le projet avant de publier

Le site peut être ouvert directement, mais un petit serveur local est préférable car le navigateur bloque parfois les modules JavaScript ouverts avec `file://`.

Depuis la racine du projet :

```bash
python3 -m http.server 8080
```

Ouvre ensuite :

```text
http://localhost:8080/
```

Arrête le serveur avec `Ctrl + C`.

### Vérifications rapides

```bash
node --check src/app.js
python3 -m json.tool data/site-data.json >/dev/null
python3 -m unittest discover -s tests -q
```

Si Python affiche que `unittest` ne trouve aucun test, vérifie que la commande est exécutée depuis la racine du projet.

Pour actualiser les versions localement :

```bash
python3 tools/update_nuvio_releases.py
```

Le script peut contacter l’API GitHub. Une connexion Internet est nécessaire. Il ne doit pas créer de modification si les versions n’ont pas changé.

## Modifier le catalogue sans casser les parcours

Les données publiques sont dans `data/site-data.json`. Chaque application contient notamment :

- `devices` : appareils compatibles dans le catalogue ;
- `install` : méthodes d’installation par appareil ;
- `configure` : méthodes de configuration par appareil ;
- `troubleshooting` : problèmes et solutions par appareil ;
- `distribution_links` : redirections visibles dans la fiche ;
- `platform_support` : niveau de compatibilité et source consultée ;
- `media` : images et captures associées au guide.

Pour ajouter une étape :

1. Choisis l’application dans `data/site-data.json`.
2. Choisis l’appareil exact dans `install` ou `configure`.
3. Ajoute un objet dans `steps`.
4. Donne un titre court et une explication simple.
5. Ajoute un lien `url` ou un tableau `links` seulement si la source est connue.
6. Ajoute une image locale dans `assets` si elle aide réellement l’utilisateur.
7. Ajoute un texte alternatif avec `image_alt` pour une capture.
8. Lance les tests avant de publier.

Une méthode Android ne doit pas être proposée sur Vega OS, webOS, Tizen ou Apple TV. Une application tierce doit rester identifiée comme tierce. Les identifiants privés ne doivent jamais être demandés à Assistant Installation.

## Ajouter une image de tutoriel

1. Place l’image dans le dossier correspondant de `assets/guides` ou `assets/methods`.
2. Utilise un nom court sans espace, par exemple `step-01-settings.jpg`.
3. Référence le chemin depuis la racine du projet :

```json
{
  "title": "Ouvre les paramètres",
  "body": "Ouvre les paramètres de ton appareil, puis sélectionne la rubrique indiquée.",
  "image": "assets/guides/android_tv/step-01-settings.jpg",
  "image_alt": "Écran des paramètres avec la rubrique Applications visible",
  "links": []
}
```

Ne mets pas de capture contenant un mot de passe, une adresse privée, un code de connexion ou une adresse IPTV personnelle.

## Ajouter une nouvelle application

Une fiche complète doit avoir :

1. un identifiant stable, par exemple `mon_application` ;
2. un nom lisible en français ;
3. une source officielle ;
4. un éditeur clairement classé ;
5. au moins un appareil compatible vérifié ;
6. un parcours d’installation par appareil ;
7. un parcours de configuration par appareil ;
8. une rubrique de dépannage par appareil ;
9. des prérequis compréhensibles ;
10. des liens HTTPS et une distinction claire entre officiel et tiers.

Ajoute ensuite une icône dans `assets/app-icons` et déclare-la dans `LOCAL_APP_ICONS` dans `src/app.js` si nécessaire.

## Ajouter une source GitHub à la synchronisation automatique

Le script `tools/update_nuvio_releases.py` contient le dictionnaire `SOURCES`.

Ajoute une ligne avec l’identifiant de l’application et le dépôt GitHub :

```python
"mon_application": "Organisation/NomDuDepot",
```

L’application doit posséder une release GitHub publique avec un `tag_name`. Après la modification :

```bash
python3 tools/update_nuvio_releases.py
python3 -m unittest discover -s tests -q
```

Si le projet n’a pas de release GitHub, utilise plutôt son site officiel ou sa boutique et conserve une explication dans `update_policy`.

## Utiliser un domaine personnalisé

1. Achète ou utilise un domaine que tu contrôles.
2. Dans GitHub, ouvre **Settings → Pages**.
3. Renseigne le domaine dans **Custom domain**.
4. Ajoute les entrées DNS indiquées par GitHub chez ton registrar.
5. Active **Enforce HTTPS** après la validation DNS.
6. Attends la génération du certificat.

Ne partage pas de clé DNS ou de données de registrar dans le dépôt.

## Dépannage GitHub Pages

### La page affiche une erreur 404

Vérifie que `index.html` est à la racine du dossier publié. Vérifie aussi que Pages utilise la bonne branche et `/ (root)`.

### Les styles ou les images ne s’affichent pas

Les chemins doivent rester relatifs : `./src/styles.css` ou `./assets/...`. Ne remplace pas ces chemins par un chemin commençant par `/`, car cela casse souvent les dépôts de projet GitHub Pages.

### L’action échoue sur les permissions

Ouvre **Settings → Actions → General**, active les permissions d’écriture pour les workflows, puis relance l’action manuellement.

### L’action échoue sur un test

Ouvre l’exécution dans l’onglet **Actions**. Lis la première erreur. Corrige d’abord `data/site-data.json`, puis relance les commandes locales de validation.

### Une release n’est pas actualisée

Vérifie que le dépôt possède une release publiée, et non seulement un tag ou une branche. Vérifie aussi que le dépôt n’a pas dépassé le quota API GitHub. Le workflow utilise `GITHUB_TOKEN` pour réduire ce risque.

### Le site conserve une ancienne version

Attends la fin de GitHub Pages, puis recharge sans cache. Vérifie aussi le champ `generated_at` dans `data/site-data.json`.

## Principes de maintenance

- Préserver les identifiants d’applications et d’appareils déjà utilisés dans les URL.
- Ajouter une étape plutôt que supprimer une explication utile.
- Ne jamais présenter une compatibilité non vérifiée comme certaine.
- Garder une source officielle près de chaque affirmation importante.
- Écrire pour une personne qui ne connaît pas les termes techniques.
- Tester sur petit écran, clavier et TV avant publication.
- Ne jamais publier de secrets, d’identifiants ou de sources privées.
- Faire un commit par amélioration cohérente.

## Licence

Consulte le fichier `LICENSE` fourni avec le projet avant toute redistribution ou modification importante.
