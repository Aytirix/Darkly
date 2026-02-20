## Comment trouver le drapeau

La vulnérabilité a été découverte dans un paramètre de page utilisé par l'application pour charger
des fichiers de manière dynamique.

En modifiant le paramètre « page » et en injectant des séquences de traversée telles que « ../../ »,

```
http://x.x.x.x/index.php?page=../../../../../../../etc/passwd
```

10.18.200.38/index.php?page=../../../../../../../etc/passwd

il était possible de s'échapper du répertoire prévu et d'accéder à des fichiers arbitraires sur le
serveur, y compris « /etc/passwd », ce qui menait au drapeau.

Il s'agit d'une vulnérabilité de type « Path Traversal », car les entrées contrôlées par l'utilisateur sont utilisées directement
pour accéder aux fichiers sans validation ni restriction appropriée.

## Comment éviter cette vulnérabilité

Cette vulnérabilité se produit parce que l'application s'appuie sur un paramètre contrôlé par l'utilisateur
pour déterminer quel fichier doit être chargé, sans valider ni nettoyer le chemin d'accès fourni
.

Un attaquant peut exploiter cette faille en utilisant des séquences de traversée de répertoires pour naviguer en dehors
du répertoire prévu et lire des fichiers système sensibles.

Dans les applications réelles, les vulnérabilités de type « Path Traversal » peuvent conduire à la divulgation de
fichiers de configuration, d'identifiants ou d'autres informations sensibles.

Pour éviter ce problème, les applications doivent restreindre l'accès aux fichiers à un répertoire spécifique,
normaliser et valider les chemins d'accès avant leur utilisation, et s'appuyer sur des listes d'autorisation strictes plutôt que sur les entrées directes
des utilisateurs.