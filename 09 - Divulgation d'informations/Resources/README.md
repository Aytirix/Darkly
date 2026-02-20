# 09 - Divulgation d'informations

## Description de la faille

La vulnérabilité a été découverte grâce à **l’énumération des répertoires**. Le serveur expose publiquement des ressources qui révèlent des chemins sensibles, notamment via `robots.txt`.

Après énumération, on trouve :
- `http://x.x.x.x/admin`
- `http://x.x.x.x/robots.txt`

Le fichier `robots.txt` contient :
```txt
User-agent: *
Disallow: /whatever
Disallow: /.hidden
```

`robots.txt` n’est pas un mécanisme de sécurité : il sert uniquement à indiquer aux moteurs de recherche quoi ne pas indexer.  
Dans ce cas, il **révèle directement** l’existence d’un répertoire caché (`/.hidden`).

En allant sur `/.hidden`, on découvre une arborescence contenant de nombreux sous-dossiers et des fichiers `README`.  
En automatisant la collecte et la lecture de ces `README`, on finit par récupérer le flag.

Image (aperçu du début du répertoire) :  
![hidden](image.png)

## Étapes de reproduction

1. Lancer une énumération des répertoires avec dirsearch :
   ```bash
   python3 dirsearch.py -e php -u http://x.x.x.x --exclude-status 403,401
   ```
   Résultat (exemple) :  
   ![dirsearch](dirsearch.png)

2. Ouvrir `http://x.x.x.x/robots.txt` et repérer les entrées :
   ```txt
   Disallow: /.hidden
   ```

3. Accéder à `http://x.x.x.x/.hidden` et constater l’existence de nombreux sous-dossiers contenant des `README`.

4. Utiliser le script pour parcourir récursivement les dossiers et récupérer le contenu des `README` (en cherchant “flag”) :

5. Le script affiche le flag lorsqu’il le trouve dans un des `README` :

## Bonus - Explications détaillé

Ce problème correspond principalement à une **divulgation d’informations** (Information Disclosure) et à une **mauvaise configuration** (Security Misconfiguration).  
L’application (ou le serveur) rend accessible une arborescence qui n’aurait jamais dû être publique. En plus, `robots.txt` agit comme un “panneau indicateur” pour les attaquants en listant les emplacements intéressants.

Même si `/.hidden` n’exécute pas de code à lui seul, l’exposition de fichiers (README, notes, indices, configs, chemins internes) est souvent suffisante pour :
- comprendre la structure de l’application,
- identifier des endpoints cachés,
- récupérer des informations sensibles,
- préparer des attaques plus avancées.

Pour se protéger :
- Ne jamais compter sur `robots.txt` pour cacher/sécuriser des ressources (tout ce qui est listé sera découvert).
- Désactiver le **directory listing** et contrôler précisément ce qui est servi publiquement.
- Séparer strictement les fichiers publics (webroot) des fichiers internes (docs, notes, backups, configs).
- Mettre des contrôles d’accès sur les répertoires non publics (auth/autorisation).
- Ajouter des vérifications avant déploiement (audit des fichiers exposés, scans de secrets, revue de configuration).