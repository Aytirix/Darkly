# Darkly

<p align="center">
  <img src="https://img.shields.io/badge/42-Darkly-111111?style=for-the-badge" alt="42 Darkly">
  <img src="https://img.shields.io/badge/Status-14%2F14%20labs%20documented-2ea44f?style=for-the-badge" alt="Status 14/14">
  <img src="https://img.shields.io/badge/Focus-Web%20Application%20Security-0366d6?style=for-the-badge" alt="Web Application Security">
</p>

<p align="center">
  A practical security notebook for the 42 <code>Darkly</code> project.<br>
  Each lab captures how the flag was found and how the vulnerability should be fixed.
</p>

---

## Project overview

This repository contains **14 web security labs** (from `00` to `13`), each focused on one vulnerability class.

For every lab, you will find:
- a step-by-step write-up in `Resources/README.md`
- supporting artifacts (screenshots, scripts, payloads)
- the final `flag`

The documentation style is consistent: **how to exploit** and **how to prevent**.

---

## Lab index

| # | Vulnerability |
|---|---|
| 00 | Récupération du mot de passe
| 01 | Modifier valeur d'un select
| 02 | Cookie I_am_admin
| 03 | Feedback injection xss
| 04 | Redirection réseaux sociaux footer
| 05 | Page media XSS via `src`
| 06 | Path Traversal avec le paramètre `page`
| 07 | Accès admin via énumération + fuite
| 08 | Brute force sur la page de login
| 09 | Divulgation d'informations
| 10 | SQL Injection (UNION) sur la page `member`
| 11 | 11 - SQL Injection (UNION) via table `list_images`
| 12 | 12 - Bypass de contrôle via `Referer` + `User-Agent`
| 13 | 13 – Contournement du téléchargement via une usurpation de type MIME

---

## Repository layout

```text
darkly/
├── 00-information-disclosure/
│   ├── Resources/
│   │   ├── README.md
│   │   └── ...
│   └── flag
├── ...
└── 13-insecure-file-upload-MIME/
    ├── Resources/
    │   ├── README.md
    │   └── script.php
    └── flag
```

---

## How to use this repository

1. Start from lab `00` and progress in order.
2. Read `Resources/README.md` for exploitation steps and reasoning.
3. Review the **how to avoid** section to map each issue to defensive practices.
4. Reproduce only in authorized environments (CTF/lab setups).

---

## Security themes covered

- Trust boundaries (never trust client input)
- Access control weaknesses
- Injection vulnerabilities (XSS, SQLi)
- File system exposure (path traversal, hidden resources)
- Authentication hardening (brute-force resistance)
- Upload validation and execution safety

---

## Disclaimer

This repository is for **educational use** and defensive security training.
Do not apply these techniques against systems without explicit permission.
