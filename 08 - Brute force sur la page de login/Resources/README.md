# 08 - Brute force sur la page de login

## Description de la faille

La page de connexion permet de tester un grand nombre de couples identifiant/mot de passe sans mécanisme de protection efficace.  
En l’absence de contre-mesures (rate limiting, verrouillage, délais progressifs, CAPTCHA, etc.), un attaquant peut automatiser des tentatives et finir par trouver des identifiants valides.

Dans mon cas, en testant systématiquement des combinaisons issues de listes `username.txt` et `password.txt`, plusieurs couples fonctionnent.

Exemples de couples valides observés :
![ResultBruteForce](image.png)

## Étapes de reproduction

1. Accéder à la page de login.
2. Automatiser des tentatives d’authentification à partir de listes de usernames et mots de passe.
3. Observer que le serveur renvoie 2084 bytes pour les tentatives réussies, ce qui indique que le couple est valide.
4. Se connecter avec un couple valide découvert.
5. Le flag est obtenu après authentification.

> Note : j’ai utilisé un script Python qui teste, pour chaque username, l’ensemble des mots de passe disponibles.

## Bonus - Explications détaillé

Une attaque par brute force devient possible lorsque l’application :
- n’impose pas de limite de tentatives par IP/compte,
- n’ajoute pas de délai progressif après échecs,
- ne bloque pas temporairement un compte après N essais,
- ne détecte pas les comportements anormaux (pics de tentatives),
- et/ou utilise des mots de passe faibles ou réutilisés.

Dans un contexte réel, ce type de vulnérabilité peut mener à :
- compromission de comptes utilisateurs et administrateurs,
- escalade de privilèges,
- exfiltration de données.

Pour s’en protéger, on met en place une défense en profondeur :
- **Rate limiting** (par IP et par compte) sur l’endpoint de login.
- **Délais progressifs** (ex: backoff exponentiel) après échecs.
- **Verrouillage temporaire** après un nombre d’essais (avec procédure de déverrouillage sûre).
- **Mots de passe robustes** + politique de complexité + interdiction des mots de passe communs.
- **MFA** (2FA) surtout pour les comptes privilégiés.
- **Monitoring & alerting** : logs, détection d’anomalies, blocage automatique.
- Optionnel : **CAPTCHA** après comportement suspect.
