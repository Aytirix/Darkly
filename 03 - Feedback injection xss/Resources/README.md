# 03 - Feedback injection xss

## Description de la faille

La page de feedback contient un formulaire avec des champs `Name` et `Message` qui imposent une limite de caractères via l’attribut HTML `maxlength`.
Cette restriction est uniquement côté client et peut être modifiée ou supprimée via les outils de développement du navigateur.

L’application ne réalise aucune validation ni neutralisation des entrées côté serveur avant d’afficher le contenu soumis.
Il est donc possible d’injecter du code JavaScript dans les champs du formulaire. Le code injecté est ensuite interprété par le navigateur des utilisateurs qui consultent la page de feedback, ce qui correspond à une vulnérabilité **XSS (Cross-Site Scripting)**.

Dans ce challenge, un payload XSS obfusqué permet l’exécution de code. Le projet étant buggé, l’affichage du flag ne se déclenche pas avec un payload classique, mais fonctionne lorsque la chaîne "script" est soumise.

## Étapes de reproduction

1. Accéder à la page de feedback.
2. Ouvrir les outils de développement du navigateur (F12).
3. Modifier ou supprimer l’attribut `maxlength` des champs du formulaire.
4. Soumettre un payload XSS, par exemple :
   ```html
   <scr<script>ipt>alert('XSS')</scr<script>ipt>
   ```
5. Observer l’exécution du JavaScript lors de l’affichage du message.
6. Dans le cadre du projet (bug connu), soumettre simplement `script` pour faire apparaître le flag.

## Bonus - Explications détaillé

Les failles XSS apparaissent lorsque des données fournies par l’utilisateur sont réinjectées dans une page web sans être correctement échappées ou filtrées.
Le navigateur interprète alors ces données comme du code exécutable, ce qui permet à un attaquant d’exécuter du JavaScript dans le contexte du site vulnérable.

En conditions réelles, une XSS peut permettre :
- Le vol de cookies de session.
- L’usurpation de compte.
- L’injection de formulaires de phishing.
- La redirection vers des sites malveillants.

Pour se protéger :
- Ne jamais faire confiance aux données venant du client (même si des limites existent en HTML).
- Valider et nettoyer toutes les entrées côté serveur.
- Échapper correctement les sorties (output encoding) avant affichage dans le HTML.
- Mettre en place des en-têtes de sécurité comme `Content-Security-Policy (CSP)`.
- Éviter d’interpréter du contenu utilisateur comme du HTML ou du JavaScript.