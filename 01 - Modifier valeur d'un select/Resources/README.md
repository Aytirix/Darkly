# 01 - Modifier valeur d'un select

## Description de la faille

La page de sondage envoie la valeur sélectionnée depuis un formulaire HTML vers le serveur.  
Les options du `<select>` contiennent des valeurs numériques qui sont utilisées directement par le backend pour traiter la requête.

```	HTML
<form action="#" method="post">
	<input type="hidden" name="sujet" value="2">
	<select name="valeur" onchange="javascript:this.form.submit();">
		<option value="1">1</option>
		<option value="2">2</option>
		...
	</select>
</form>
```

Comme ces valeurs sont définies côté client, elles peuvent être modifiées par l’utilisateur avant l’envoi du formulaire (via les DevTools du navigateur ou en interceptant la requête HTTP).  
Le serveur ne valide pas correctement les entrées reçues et accepte des valeurs inattendues, ce qui permet de détourner la logique du sondage et d’obtenir le flag.

## Étapes de reproduction

1. Aller sur la page de sondage (survey).  
2. Ouvrir les outils de développement du navigateur (F12 / Inspecter).  
3. Modifier la valeur (`value`) d’une option du `<select>` (par exemple mettre une valeur hors des choix prévus).  
4. Sélectionner l’option (ou soumettre le formulaire).  
5. Observer que le serveur accepte la valeur modifiée et renvoie le flag.

## Bonus - Explications détaillé

Cette vulnérabilité correspond à une **manipulation de paramètres** : l’application suppose que les valeurs envoyées par le formulaire correspondent forcément aux options affichées.
En réalité, un attaquant peut forger n’importe quelle valeur et forcer des comportements inattendus du serveur.

Dans un contexte réel, ce type de faille peut permettre :
- De contourner des règles métiers (votes multiples, scores truqués, accès à des options cachées).
- D’atteindre des états applicatifs non testés, pouvant révéler des informations sensibles.
- D’exploiter des traitements internes qui n’étaient pas destinés à être accessibles depuis l’interface utilisateur.

Pour s’en protéger, il faut :
- Valider strictement côté serveur les valeurs reçues (liste blanche des valeurs autorisées).
- Ne jamais se baser uniquement sur les options HTML pour garantir l’intégrité des données.
- Implémenter des contrôles de cohérence (vérifier que la valeur reçue appartient bien aux choix attendus).
- Journaliser et surveiller les entrées anormales pour détecter des tentatives d’abus.
- Tester l’application avec des valeurs inattendues lors des phases de QA et de sécurité.