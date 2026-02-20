# 00 - Récupération du mot de passe

## Description de la faille

La page de récupération de mot de passe contient un champ caché (`input type="hidden"`) avec une adresse e-mail sensible.  

```html
<form action="#" method="POST">
	<input type="hidden" name="mail" value="webmaster@borntosec.com" maxlength="15">
	<input type="submit" name="Submit" value="Submit">
</form>
```

Cette information est exposée côté client et peut être modifiée par l’utilisateur avant l’envoi du formulaire.  
Le serveur fait confiance à cette valeur sans vérification côté serveur, ce qui permet de contourner la logique prévue et d’obtenir le flag.

Cette faille provient d’une mauvaise conception de la logique applicative : des données sensibles sont placées dans le HTML et utilisées telles quelles par le backend.  
Tout contenu côté client est contrôlable par l’utilisateur (DevTools, interception HTTP), ce qui rend ce type d’implémentation vulnérable par design.

## Étapes de reproduction

1. Ouvrir la page de récupération de mot de passe.  
2. Ouvrir les outils de développement du navigateur (F12).  
3. Modifier la valeur du champ caché `mail`.  
4. Soumettre le formulaire.  
5. Le serveur traite la valeur modifiée et renvoie le flag.

## Bonus - Explications détaillé

Ce type de vulnérabilité apparaît lorsque la logique de sécurité est partiellement ou totalement déléguée au client.  
Le serveur ne doit jamais faire confiance à des paramètres envoyés par le navigateur pour prendre des décisions sensibles (identité d’un compte, rôle, e-mail de récupération, etc.).

Dans un contexte réel, ce genre d’erreur peut conduire à des abus bien plus graves, comme la réinitialisation du mot de passe d’un compte administrateur,  
la prise de contrôle de comptes utilisateurs ou l’accès à des fonctionnalités réservées.

Pour s’en protéger, il est indispensable de :
- Ne jamais inclure de données sensibles dans le HTML ou le JavaScript côté client.  
- Recalculer et valider toutes les informations critiques côté serveur.  
- Mettre en place des contrôles stricts sur les paramètres reçus (validation, vérification de cohérence).  
- Tester régulièrement l’application avec des outils de sécurité (revue de code, audits, tests d’intrusion).

