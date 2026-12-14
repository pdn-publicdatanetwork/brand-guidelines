# DataParl’ — Brand guidelines

Proposition multisite v1.1 · 14 décembre 2026 · à valider.

![Identités](preview.svg)

## Principes

Conserver le monogramme Σ’ et les couleurs réelles des produits. Ne pas modifier les interfaces ni activer un sous-domaine depuis ce référentiel. Jobs : prune #4E2E53 et lavande #E4BDE9. Assistant : marque ponctuée à grande taille, pleine pour les favicons. WWW : marine #14295C, Presse : jaune et encre (proposition), Forms : or pâle et ocre (proposition). Admin et Webmail partagent le rouge ; Mail et Data partagent le marine profond. Le jaune reste la signature de la marque dans les interfaces. Aucun changement de production.

| Service | Fond | Monogramme | Statut | Provenance |
|---|---|---|---|---|
| www | `#14295C` | `#FFFFFF` | public | user choice |
| jobs | `#4E2E53` | `#E4BDE9` | public | confirmed colors |
| my | `#164DFF` | `#FFFFFF` | private | proposal |
| admin | `#C8102F` | `#FFFFFF` | private | existing favicon colors |
| presse | `#FFD23F` | `#071A41` | public | proposal based on Presse CSS and brand palette |
| media | `#FFFFFF` | `#071A41` | selective | existing favicon colors |
| api | `#FFFFFF` | `#164DFF` | paused | proposal |
| assistant | `#071A41` | `#FFD23F` | reserved | proposal |
| forms | `#F8E9B5` | `#795600` | selective | proposal based on Forms CSS |
| auth | `#E5EDFC` | `#164DFF` | private | proposal |
| webmail | `#C8102F` | `#FFFFFF` | private | user choice — same as admin |
| mail | `#050D1F` | `#A9B4CC` | technical | user choice — same as data |
| raw | `#F8FAFC` | `#4A5670` | technical | proposal |
| data | `#050D1F` | `#A9B4CC` | technical | proposal |
| link | `#4A5670` | `#FFFFFF` | redirect | proposal |

## Fichiers

- `tokens/services.json` : registre source des variantes et alias ; les statuts ne constituent pas une configuration robots.
- `tokens/colors.css` : variables CSS.
- `sources/` : géométrie vectorielle issue du SVG Assistant de webapp, et sources Assistant originales non modifiées.
- `logos/<service>/` : icône SVG pleine, monogrammes transparents et SVG maskable. Assistant : variantes en points supplémentaires.
- `preview.html` : planche interactive locale.
- `scripts/build.py` : export PNG et véritable ICO, manifestes optionnels.

## Génération

```sh
python -m pip install -r requirements.txt
python scripts/build.py
```

Les sorties sont dans dist/ ; les binaires ne sont pas inclus dans cette proposition GitHub. Les manifestes sont générés uniquement pour les services explicitement listés. Les services techniques et de redirection ne nécessitent pas de PWA.

## Sources

- webapp/app/globals.css : palette générale ; Spectral / DM Sans.
- webapp/jobs/app/globals.css : palette Jobs. Le dépôt jobs indépendant contient une ancienne palette divergente ; vérifier le déploiement effectif.
- webapp/presse/public/index.html : marine et jaune.
- webapp/app/(forms)/contact/contact.css : couleurs Forms.
- webapp/app/favicon.ico/route.ts : couleurs des anciens favicons.
- webapp/public/media/logos/assistant/sigma.svg : tracé de référence.

Les autres associations sont des propositions, non des couleurs actuellement vérifiées en production. Assistant est réservé, API reste en pause, data reste technique. Drive et survey réutilisent leurs identités de destination ; chat est un alias proposé à confirmer.

## Intégration

Copier les fichiers générés dans le service concerné ; vérifier MIME, statuts HTTP, balises link, cache, contraste et rendu 16/32 px. Ne pas écraser les logos textuels des interfaces. Le pack fournit des monogrammes, pas une refonte typographique des marques existantes. Ne pas déployer avant validation de la palette.
