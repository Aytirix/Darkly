# 12 - Bypass de contrôle via `Referer` + `User-Agent`

## Description de la faille

La vulnérabilité a été découverte sur la page accessible en cliquant sur le **lien copyright** dans le pied de page.

Cette page contient une image et une redirection vers une vidéo YouTube.  
En inspectant le code source HTML, on trouve des **commentaires** indiquant que l’accès “correct” dépend de deux en-têtes HTTP :
- un **Referer** spécifique : `https://www.nsa.gov/`
- un **User-Agent** précis : `ft_bornToSec`

Le problème est que l’application utilise ces en-têtes comme mécanisme de “sécurité”. Or, ces headers sont **trivialement falsifiables** (spoofables) par n’importe quel client HTTP (curl, burp, etc.).  
Il est donc possible de contourner la restriction en forgeant une requête avec les bons headers, ce qui permet d’obtenir le flag.

## Étapes de reproduction

1. Aller sur la page via le lien copyright dans le footer.
2. Afficher le code source et repérer les commentaires indiquant les conditions sur `Referer` et `User-Agent`.
3. Envoyer une requête HTTP en forgeant les en-têtes attendus :
   ```bash
   curl 'http://x.x.x.x/?page=b7e44c7a40c5f80139f0a50f3650fb2bd8d00b0d24667c4c2ca32c88e13b758f'
   -H 'Referer: https://www.nsa.gov/'
   -H 'User-Agent: ft_bornToSec' | grep flag
   ```
4. Le serveur considère alors la requête “valide” et renvoie le flag.

## Bonus - Explications détaillé

Cette faille est un exemple classique de **contrôle d’accès cassé** basé sur des informations non fiables :
- `Referer` peut être absent, modifié, ou masqué (privacy settings, proxies) et il peut être défini arbitrairement.
- `User-Agent` est entièrement contrôlé par le client et peut être changé en une seconde.

En production, utiliser ces en-têtes comme “preuve” d’origine ou d’autorisation est une erreur : un attaquant peut les reproduire facilement.  
Au mieux, ces headers peuvent servir à de la statistique/compatibilité, mais **pas** à une sécurité.

Pour s’en protéger :
- Ne jamais baser une autorisation sur `Referer` / `User-Agent`.
- Mettre en place une vraie authentification (session, token signé, OAuth, etc.) et une autorisation côté serveur (roles/ACL).
- Éviter de laisser des informations sensibles dans les commentaires HTML (elles deviennent des indices exploitables).
- Si une origine doit être vérifiée, préférer des mécanismes robustes : tokens CSRF, signatures HMAC, short-lived tokens, vérification serveur à serveur, etc.