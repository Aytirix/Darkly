# 07 - Accès admin via énumération + fuite `.htpasswd` + crack de hash

## Description de la faille

La vulnérabilité a été identifiée via **l’énumération des répertoires**.  
Le serveur laisse accessibles des ressources qui ne devraient pas l’être publiquement, notamment :

- Un `robots.txt` révélant des chemins sensibles (`/whatever`, `/.hidden`).
- Un fichier `htpasswd` accessible depuis `/whatever`, contenant un **hash de mot de passe**.
- Une page `/admin` atteignable, protégée uniquement par ces identifiants.

L’enchaînement de ces éléments mène à une compromission :
1) découverte des endpoints sensibles → 2) récupération du hash → 3) crack du hash → 4) authentification admin → flag.

## Étapes de reproduction

1. Lancer une énumération de répertoires avec **dirsearch** :
   ```bash
   python3 dirsearch.py -e php -u http://x.x.x.x
   ```
   Résultat (exemple) :  
   ![dirsearch](dirsearch.png)

2. Repérer dans la liste des endpoints intéressants, notamment :
   - `http://x.x.x.x/admin`
   - `http://x.x.x.x/robots.txt`

3. Ouvrir `robots.txt` et récupérer les chemins listés :
   ```txt
   User-agent: *
   Disallow: /whatever
   Disallow: /.hidden
   ```

4. Aller sur `/whatever` et constater la présence d’un fichier `htpasswd` :  
   ![htpasswd](htpasswd.png)

5. Ouvrir le fichier `htpasswd` et récupérer le hash :
   ```txt
   root:437394baff5aa33daa618be47b75cb49
   ```

6. Craquer le hash via un service en ligne (ou un outil local).  
   Exemple : `hashes.com` → résultat :
   ```txt
   qwerty123@
   ```

7. Aller sur `/admin` et se connecter avec :
   - user : `root`
   - password : `qwerty123@`

8. Le flag est affiché après authentification.

## Bonus - Explications détaillé

Cette attaque n’est pas une “faille unique”, mais un **enchaînement de mauvaises pratiques** (security misconfiguration + information disclosure).  
Chaque étape seule peut sembler anodine, mais ensemble elles permettent une compromission complète.

Pourquoi ça arrive :
- L’énumération fonctionne car des répertoires/fichiers sensibles existent et sont accessibles.
- `robots.txt` est utilisé pour indiquer aux robots ce qu’ils ne doivent pas indexer, **pas** pour sécuriser.  
  Mettre des chemins sensibles dedans revient souvent à donner des “pistes” aux attaquants.
- Un fichier `htpasswd` ne devrait **jamais** être accessible depuis le webroot (ou doit être protégé).  
  S’il contient des hashes faibles ou déjà connus, il devient trivial de retrouver le mot de passe.
- L’interface `/admin` s’appuie ensuite sur ces identifiants, ce qui complète la chaîne d’exploitation.

Comment s’en protéger :
- Ne pas exposer de répertoires/fichiers sensibles : désactiver le listing, limiter les fichiers accessibles, vérifier le webroot.
- Ne jamais stocker `.htpasswd`, backups, logs ou fichiers de config dans un répertoire servi publiquement.
- Utiliser des hashes modernes et lents (**bcrypt, scrypt, Argon2**) avec un sel, et imposer des mots de passe forts.
- Éviter de révéler des endpoints sensibles dans `robots.txt` (ou considérer que tout chemin listé sera découvert).
- Ajouter de la défense en profondeur sur l’admin : rate limit, MFA, logs, verrouillage après tentatives, IP allowlist si possible.
- Mettre en place des scans de sécurité avant déploiement (audit de fichiers exposés + détection de secrets).
