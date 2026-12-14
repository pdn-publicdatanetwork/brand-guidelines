# Politique de sécurité

Ce dépôt public contient les ressources graphiques et les scripts de génération de DataParl’. Il ne doit contenir ni identifiants, ni données personnelles, ni configuration de production sensible.

## Versions concernées

La branche `main` et la dernière version validée du référentiel sont les références maintenues. Les branches de proposition ne sont pas des versions de production.

## Signaler une vulnérabilité

Ne pas ouvrir d’issue publique contenant une vulnérabilité exploitable, un secret, des données personnelles ou des preuves d’accès non autorisé.

Utiliser le [formulaire de contact DataParl’](https://forms.dataparl.fr/contact) pour demander un canal confidentiel auprès de Public Data Network, en indiquant le dépôt brand-guidelines. Si la fonction de signalement privé de GitHub est disponible, elle peut également être utilisée.

Fournir le fichier ou la version concernés, une description du risque et des étapes de reproduction minimales et non destructives. Ne jamais transmettre de jeton actif, de clé privée, ni de données personnelles dans un signalement initial.

## Principes de traitement

L’équipe évalue les signalements, détermine les mesures appropriées et coordonne la divulgation lorsque nécessaire. Aucun délai contractuel de réponse ou de correction n’est annoncé par ce document.

Les SVG et autres ressources intégrées doivent être contrôlés avant publication : pas de scripts embarqués, de références externes non autorisées ni de contenus actifs inattendus. Les dépendances de génération doivent être maintenues et les sorties vérifiées avant intégration.

En cas de secret exposé, le révoquer ou le renouveler immédiatement ; le supprimer d’un fichier ne suffit pas à l’effacer de l’historique Git.
