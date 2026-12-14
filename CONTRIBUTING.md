# Contribuer à la charte graphique DataParl’

Ce référentiel est maintenu par l’équipe DataParl’. Les modifications de la marque sont soumises à la validation de l’équipe responsable. La consultation publique du dépôt n’implique pas une licence libre ; voir [LICENSE](LICENSE).

## Proposer une modification

1. Décrire le besoin dans une issue ou auprès de l’équipe, sans informations personnelles ni secrets.
2. Créer une branche dédiée et modifier le registre `tokens/services.json`, les SVG, les variables CSS et les planches de prévisualisation de façon cohérente.
3. Conserver la géométrie du monogramme de référence. Ne pas modifier les fichiers originaux de `sources/` sans justification et validation explicite.
4. Installer les dépendances avec `python -m pip install -r requirements.txt`, puis exécuter `python scripts/build.py`.
5. Vérifier les SVG, les couleurs, la lisibilité à 16, 32 et 48 pixels, le rendu clair/sombre et la zone de sécurité des icônes maskable. Contrôler les dimensions et le format ICO réel.
6. Ouvrir une pull request avec la justification, les services concernés, les captures avant/après et les résultats des tests. Ne pas versionner `dist/` ni les secrets.

## Règles de validation

- Ne pas introduire une nouvelle couleur sans expliquer sa provenance et son usage.
- Ne pas confondre l’identité graphique avec l’état de déploiement ou la politique d’indexation d’un service.
- Conserver Jobs en prune/lavande, le jaune signature et la variante ponctuée Assistant ; respecter les familles de services validées.
- Toute évolution significative du monogramme, des couleurs ou des usages doit être validée par l’équipe DataParl’ et documentée dans le registre.
- Les mises en production des sites sont distinctes de la fusion d’une PR dans ce dépôt.

Respecter la [charte typographique](docs/typography.md) lors de toute modification des familles, tailles ou graisses.

Respecter le [code de conduite](CODE_OF_CONDUCT.md). Pour une vulnérabilité, suivre [SECURITY.md](SECURITY.md), et non une issue publique.
