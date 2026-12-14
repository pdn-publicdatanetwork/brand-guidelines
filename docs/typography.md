# Typographie DataParl’

Ce document distingue les familles constatées dans les sources GitHub des conventions recommandées pour les prochaines intégrations. Il ne modifie pas les applications.

## Familles et usages

| Service | Titres / marque | Interface / texte courant | État |
|---|---|---|---|
| www.dataparl.fr | Spectral, 600 et 700 ; marque et titres en 700 | DM Sans, 400, 600 et 700 | Constaté dans webapp |
| jobs.dataparl.fr | Playfair Display | Inter | Constaté dans webapp/jobs |
| presse.dataparl.fr | Spectral 700 pour le logotype ; Georgia en repli | Arial, sans-serif ; titres d’articles héritant de l’interface sauf surcharge | Constaté dans le HTML de la newsroom |
| forms.dataparl.fr | Police système dans les composants du formulaire v5 | -apple-system, BlinkMacSystemFont, Segoe UI, system-ui | Constaté dans contact.css |
| my, admin, auth, webmail | Spectral pour la marque ou les titres éditoriaux | DM Sans ou pile système selon l’interface | Base commune recommandée ; vérifier les surcharges et déploiements propres à chaque service |
| media, api, data, raw, mail, link | Spectral pour une marque textuelle éventuelle | DM Sans / système ; monospace pour les contenus techniques | Recommandation, non audit exhaustif de chaque hôte |
| assistant.dataparl.fr (réservé) | Logotype vectoriel Assistant ; Spectral pour les titres éditoriaux si nécessaire | DM Sans pour la conversation et les contrôles | Recommandation ; ne présume pas d’un déploiement |

La newsroom ne charge actuellement pas Gelasio dans le HTML inspecté ; ne pas la présenter comme police en production. Jobs possède un dépôt historique distinct dont les styles divergent : la référence retenue est le module violet de webapp/jobs.

## Règles de composition

- Spectral : marque DataParl’, titres éditoriaux H1 à H3 et chiffres éditoriaux mis en avant ; graisse 700 pour les titres principaux.
- DM Sans : lecture courante, navigation, filtres, formulaires, tableaux et boutons ; 400 pour le texte, 600 pour les actions, 700 pour les emphases.
- Playfair Display et Inter : conserver la personnalité de Jobs et sa palette prune/lavande ; privilégier les graisses normales et semi-grasses selon le composant, sans présumer des fichiers chargés.
- Police système : conserver l’interface Forms v5 et son rendu natif.
- Monospace : extraits de code, identifiants techniques, OTP et clés API (ne jamais afficher une clé secrète dans les exemples).
- Chiffres de données : utiliser `font-variant-numeric: tabular-nums` lorsque des valeurs doivent s’aligner dans un tableau.
- Pas de capitales imposées par CSS sur les libellés, titres, menus ou noms de services ; conserver la casse naturelle.
- Le logo Sigma-apostrophe est vectoriel : ne pas le reconstruire avec un caractère de police. La planche SVG utilise une police de repli locale pour rester lisible dans GitHub ; les applications utilisent leurs polices propres.

## Échelle et interlignage

La base existante du site principal est un corps de 16 px / 1,55, des titres à 1,2 et un H1 responsive. Les valeurs ci-dessous sont une référence d’intégration (pas une obligation de réécrire tous les composants).

| Niveau | Taille | Graisse | Interlignage |
|---|---|---|---|
| H1 | clamp(1.8rem, 4vw, 2.6rem) | 700 | 1.2 |
| H2 | 1.4rem | 700 | 1.2 |
| H3 | 1.1rem | 700 | 1.2 |
| Corps | 1rem | 400 | 1.55 |
| Navigation / contrôles | .95rem à 1rem | 400–600 | 1.5 |
| Métadonnées | .88rem | 400 | 1.5 |
| Chiffres | Selon le contexte | 600–700 | 1.2–1.5 |

Préserver le zoom utilisateur, les retours à la ligne et la lisibilité en mode sombre. Éviter les tailles fixes sur les conteneurs de texte et ne pas utiliser la couleur seule pour transmettre une information.

## Chargement

Le site principal utilise next/font/google avec les sous-ensembles latin et display: swap ; Spectral 600/700 et DM Sans 400/600/700. Jobs utilise next/font/google pour Inter et Playfair Display. La newsroom charge Spectral 700 via Google Fonts ; une migration vers un hébergement local peut être étudiée séparément.

Utiliser les variables CSS de [tokens/typography.css](../tokens/typography.css) avec les polices réellement chargées par chaque application. Ne pas copier de binaires de police dans ce dépôt sans contrôle de licence. Toute redistribution de fichiers de police doit conserver les notices de licence applicables.

## Sources

- [webapp/app/layout.tsx](https://github.com/pdn-publicdatanetwork/webapp/blob/main/app/layout.tsx)
- [webapp/app/globals.css](https://github.com/pdn-publicdatanetwork/webapp/blob/main/app/globals.css)
- [webapp/jobs/app/layout.tsx](https://github.com/pdn-publicdatanetwork/webapp/blob/main/jobs/app/layout.tsx)
- [webapp/jobs/app/globals.css](https://github.com/pdn-publicdatanetwork/webapp/blob/main/jobs/app/globals.css)
- [webapp/presse/public/index.html](https://github.com/pdn-publicdatanetwork/webapp/blob/main/presse/public/index.html)
- [webapp/app/(forms)/contact/contact.css](https://github.com/pdn-publicdatanetwork/webapp/blob/main/app/%28forms%29/contact/contact.css)

Sources consultées le 14 décembre 2026 ; état du code, non contrôle des déploiements.
