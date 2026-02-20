# 04 - Redirection réseaux sociaux footer

## Description de la faille

Le pied de page du site contient des liens de redirection basés sur un paramètre GET contrôlé par l’utilisateur :

```HTML
<ul class="icons">
	<li><a href="index.php?page=redirect&amp;site=facebook" class="icon fa-facebook"></a></li>
	<li><a href="index.php?page=redirect&amp;site=twitter" class="icon fa-twitter"></a></li>
	<li><a href="index.php?page=redirect&amp;site=instagram" class="icon fa-instagram"></a></li>
</ul>
```

L’application se base directement sur la valeur du paramètre `site` pour déterminer la destination (ou le comportement) côté serveur.
Aucune validation stricte n’est appliquée sur ce paramètre. En modifiant simplement `site` avec une valeur arbitraire, le serveur accepte la requête et retourne le flag.

Le problème vient du fait que la logique de contrôle (quelles valeurs sont autorisées) n’est pas correctement implémentée côté serveur.
Un paramètre fourni par l’utilisateur ne doit jamais piloter une action sensible sans être validé contre une liste de valeurs autorisées.

## Étapes de reproduction

1. Aller sur la page contenant le pied de page avec les icônes de réseaux sociaux.
2. Cliquer sur un lien ou copier l’URL de redirection (ex: `index.php?page=redirect&site=facebook`).
3. Modifier la valeur du paramètre `site` dans l’URL (ex: `site=whatever`).
4. Accéder à l’URL modifiée.
5. Observer que l’application accepte la valeur arbitraire et renvoie le flag.

## Bonus - Explications détaillé

Cette vulnérabilité est un cas de **Parameter Tampering** couplé à une **mauvaise validation des entrées côté serveur**.
Le serveur suppose que le paramètre `site` contiendra uniquement des valeurs prévues par l’application (facebook, twitter, instagram),  
mais ne met pas en place de contrôle effectif pour l’imposer.

Dans un environnement réel, ce type de faille peut mener à :
- Des redirections non prévues (open redirect) vers des sites malveillants.
- Des contournements de logique applicative.
- Des abus de fonctionnalités internes si le paramètre pilote d’autres comportements côté serveur.

Pour s’en protéger :
- Valider strictement les paramètres côté serveur (liste blanche de valeurs autorisées).
- Ne jamais faire confiance aux paramètres fournis par l’utilisateur pour décider d’actions sensibles.
- Éviter les redirections dynamiques basées sur des entrées utilisateur non contrôlées.
- Journaliser et monitorer les valeurs anormales reçues sur les endpoints sensibles.
- Ajouter des tests automatisés pour vérifier que seules les valeurs prévues sont acceptées.