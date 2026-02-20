# 06 - Path Traversal avec le paramètre `page`

## Description de la faille

L’application utilise un paramètre `page` dans l’URL pour déterminer quelle page afficher, par exemple :

- `index.php?page=survey`

Le problème est que la valeur de `page` est interprétée comme un chemin (ou utilisée pour inclure un fichier) **sans validation stricte**.  
En injectant des séquences de traversal (`../`), un attaquant peut tenter de sortir du répertoire prévu et inclure/lire des fichiers arbitraires du serveur.

En utilisant un chemin pointant vers un fichier système comme `/etc/passwd`, on déclenche une inclusion/lecture non autorisée et on obtient le flag.

## Étapes de reproduction

1. Ouvrir l’URL normale du site :
   - `x.x.x.x/index.php?page=survey`
2. Remplacer la valeur de `page` par un chemin de traversal :
   - `x.x.x.x/index.php?page=../../../../../../../../../../etc/passwd`
3. Valider la requête.
4. Observer que le serveur accepte le chemin fourni et retourne le flag.

## Bonus - Explications détaillé

Cette vulnérabilité est une **LFI (Local File Inclusion)** / **Path Traversal**.  
Elle apparaît quand une application construit un chemin de fichier à partir d’une entrée utilisateur (ici `page`) et l’utilise ensuite pour inclure ou lire un fichier, sans contrôles solides.

Pourquoi ça arrive :
- Le backend fait quelque chose de type : “prendre `page` et inclure `page + '.php'`” ou “ouvrir le fichier correspondant”.
- Si `page` n’est pas limité à une liste de pages autorisées, `../` permet de remonter dans l’arborescence et d’atteindre des fichiers sensibles.

Dans un contexte réel, l’impact peut être très grave :
- Lecture de fichiers sensibles (`/etc/passwd`, configs, clés, `.env`, logs…).
- Récupération d’identifiants de base de données.

Pour s’en protéger :
- **Ne jamais** inclure un fichier directement depuis un paramètre utilisateur.
- Utiliser une **liste blanche** : `page` doit être un identifiant (ex: `home`, `about`) mappé côté serveur vers un fichier connu.
- Normaliser et valider les chemins (refuser toute occurrence de `..`, `/`, `\`, encodages équivalents).
- Définir un répertoire racine fixe (chroot logique) et vérifier que le chemin final résolu reste dedans.
- Éviter d’exposer des fichiers sensibles dans l’arborescence servie, et séparer configuration/secrets du webroot.