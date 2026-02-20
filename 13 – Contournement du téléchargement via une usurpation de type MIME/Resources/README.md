# 13 - Upload bypass via spoofing du type MIME (Content-Type)

## Description de la faille

La vulnérabilité a été découverte sur la **page de téléchargement d’images**.

Le serveur oblige l’envoi d’un fichier de type image via les en-têtes envoyés par le navigateur (ex: `Accept` inclut des types images).  
Mais surtout, la validation côté serveur repose sur le **type MIME fourni par le client** (`Content-Type`) pour décider si le fichier est autorisé.

Or, ce type MIME est contrôlable : un attaquant peut envoyer un fichier non-image (ex: `script.php`) tout en déclarant un `Content-Type` d’image (`image/jpeg`).  
Si le serveur ne vérifie pas le contenu réel du fichier et accepte l’upload, on contourne la restriction et on obtient le flag.

## Étapes de reproduction

1. Préparer un fichier PHP (ex: `script.php`).
2. Envoyer le fichier en forçant un type MIME image (spoofing) :
   ```bash
   curl -X POST "http://10.18.200.38/?page=upload"      -F "Upload=Upload"      -F "uploaded=@script.php;type=image/jpeg" | grep flag
   ```
3. Le serveur accepte le fichier car il fait confiance au type MIME déclaré, et renvoie le flag.

## Bonus - Explications détaillé

En conditions réelles, c’est dangereux car cela peut permettre :
- le dépôt de fichiers exécutables (PHP, JSP, ASP…),
- l’exécution de code à distance si le fichier est accessible et interprété par le serveur,
- ou au minimum l’hébergement de contenu malveillant (phishing, malware).

Pour s’en protéger, il faut appliquer plusieurs protections côté serveur :
- Ne jamais se fier au `Content-Type` envoyé par le client : vérifier le **magic bytes** / signature du fichier (librairies de type `fileinfo`, `libmagic`).
- Imposer une **liste blanche** de formats (jpeg/png/gif) et refuser le reste.
- Renommer les fichiers uploadés (nom aléatoire) et supprimer toute extension dangereuse.
- Stocker les uploads **hors du webroot** ou servir les fichiers via un handler qui ne les exécute jamais.
- Désactiver l’exécution dans le répertoire d’upload (ex: config nginx/apache, `php_admin_flag engine off`, etc.).
- Ajouter des limites (taille, dimensions, taux de requêtes) + logs/monitoring.