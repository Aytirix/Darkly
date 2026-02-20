# Darkly – Write-up du projet (École 42)

## 🎯 Présentation du projet

**Darkly** est un projet de l’école 42 orienté sécurité applicative.
L’objectif est d’auditer une application web volontairement vulnérable afin d’identifier, comprendre et exploiter différentes failles de sécurité courantes.

Le projet se place du point de vue d’un attaquant (pentest) mais avec une finalité **pédagogique** :
apprendre à reconnaître les vulnérabilités web, comprendre leurs impacts réels et savoir comment les corriger côté serveur.

Chaque faille exploitée permet d’obtenir un **flag**, servant de validation de la compréhension de la vulnérabilité.

---

## 🧩 Contenu du dépôt

Ce dépôt regroupe un README par vulnérabilité identifiée sur Darkly.  
Chaque fichier explique :
- **où se trouve la faille**,  
- **comment l’exploiter**,  
- **pourquoi elle existe**,  
- **comment l’éviter en conditions réelles**.

Les failles couvrent notamment :
- mauvaises validations côté serveur,
- confiance excessive dans le client (HTML, cookies, headers),
- injections (SQL, XSS),
- mauvaise configuration serveur,
- divulgation d’informations,
- contrôles d’accès faibles,
- sécurité des uploads.

---

## 📚 Index des failles

| ID | Titre |
|----|-------|
| 00 | Récupération du mot de passe |
| 01 | Modifier la valeur d’un select |
| 02 | Cookie `I_am_admin` |
| 03 | Feedback – Injection XSS |
| 04 | Redirection réseaux sociaux (footer) |
| 05 | Page media – XSS via `src` |
| 06 | Path Traversal avec le paramètre `page` |
| 07 | Accès admin via énumération + fuite |
| 08 | Brute force sur la page de login |
| 09 | Divulgation d’informations |
| 10 | SQL Injection (UNION) sur la page `member` |
| 11 | SQL Injection (UNION) via la table `list_images` |
| 12 | Bypass de contrôle via `Referer` + `User-Agent` |
| 13 | Contournement de l’upload via usurpation de type MIME |

---

## ⚠️ Disclaimer

Ce projet est réalisé **uniquement à des fins éducatives** dans le cadre du cursus de l’école 42.  
Toute exploitation de vulnérabilités sur des systèmes réels sans autorisation est illégale.