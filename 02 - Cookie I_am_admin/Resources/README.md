# 02 - Cookie I_am_admin

## Description de la faille

Le site utilise un cookie nommé `I_am_admin` pour déterminer si un utilisateur possède des droits administrateur.
La valeur de ce cookie est basée sur un hash MD5 d’un booléen (`true` / `false`).

![cookie](cookie.png)

Cette implémentation est vulnérable pour deux raisons :
- Le cookie est entièrement contrôlable par le client.
- Le mécanisme de “sécurité” repose sur du MD5, un algorithme de hachage rapide et cassé pour des valeurs simples et prévisibles.

Un attaquant peut donc déduire la valeur réelle du cookie, forger une nouvelle valeur valide côté client, et se faire passer pour administrateur sans authentification réelle.

## Étapes de reproduction

1. Ouvrir les outils de développement du navigateur (F12) et repérer le cookie `I_am_admin`.  
2. Copier sa valeur :
   ```
   68934a3e9455fa72420237eb05902327
   ```
3. Vérifier le hash sur un site de décryptage MD5 (ex: hashes.com) pour constater que la valeur correspond à `false`.  
4. Générer le MD5 de la chaîne `true` (ex: md5decrypt.net) :
   ```
   b326b5062b2f0e69046810717534cb09
   ```
5. Remplacer la valeur du cookie par :
   ```
   b326b5062b2f0e69046810717534cb09
   ```
6. Actualiser la page.  
7. Le site reconnaît l’utilisateur comme administrateur et retourne le flag.

## Bonus - Explications détaillé

Cette vulnérabilité est un cas classique de ([**client-side trust**](https://capec.mitre.org/data/definitions/22.html)) combiné à une mauvaise utilisation du hachage.
Le serveur fait confiance à une information stockée dans un cookie côté navigateur pour déterminer un privilège critique (admin / non-admin).  
Or, un cookie peut être modifié librement par l’utilisateur : il ne constitue en aucun cas une preuve d’authenticité.

De plus, utiliser MD5 pour “protéger” une valeur binaire (`true` / `false`) n’apporte aucune sécurité :
- Les entrées possibles sont triviales.
- Les hash MD5 correspondants sont connus ou trouvables instantanément.
- Il n’y a aucune signature ni secret côté serveur pour garantir l’intégrité de la valeur.

En conditions réelles, ce type de faille peut mener à :
- Une élévation de privilèges (accès admin).
- La compromission complète de l’application.
- L’accès ou la modification de données sensibles.

Pour s’en protéger :
- Ne jamais baser des autorisations sur des données modifiables côté client (cookies, localStorage, paramètres GET/POST).  
- Gérer les rôles et permissions exclusivement côté serveur.  
- Utiliser des mécanismes d’authentification robustes (sessions serveur, cookies signés avec HMAC, JWT correctement signés et vérifiés).  
- Éviter MD5 pour toute logique de sécurité ; préférer des mécanismes cryptographiques adaptés avec secret serveur.  
- Vérifier l’intégrité des cookies (signature, expiration, association à une session serveur).
