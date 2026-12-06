# Recette V3.1.0-rc.3

Statut : RC2 candidate. Le 6 décembre 2026, la RC1 a été construite dans un espace dédié lors d'un test enseignant rapporté par Claude : 4 bases, 6 relations, 3 rollups, 23 lignes, 5 vues cœur et 1 graphique facultatif, sans reprise signalée. Un appel de rollup a été refusé puis corrigé (`count_all` → `count`). RC2 intègre cette correction. Captures enseignant du 6 décembre : graphique 177 k€, quatre affaires actives, trois actions prévues et quatre cartes entreprises avec les valeurs de rollup attendues. Navigation vers les quatre espaces visible. Le calendrier affiche les actions de décembre. Le test de modification manuelle, le filtre en retard à partir du 8/12 et le quota restant ne sont pas encore vérifiés. Le Guide express RC1 est trop succinct pour un débutant ; RC3 le transforme en parcours de saisie avec liens.

- Ancien volume prompt + manifeste : 46989 caractères.
- Prompt assemblé pour « Espace V3.1 » : 14782 caractères (réduction 68.5 %). Caractères, pas tokens ni quota.
- 4 bases / 6 couples / 3 rollups / 5 vues cœur / 23 lignes / 1 graphique numérique facultatif.
- 4 DDL, 4 lots, 1 update rollups, 5 créations de vues, 3 lots de pages (racine, P+D, G avec liens). Précontrôles et fetch obligatoires + lecture de recette. Estimation nominale : 26 à 31 appels Notion selon outils, hors erreurs/approbations. Le graphique ajoute 1 appel.
- Contrôles effectués à la génération : {"counts":true,"ids":true,"foreignKeys":true,"pipeline":true,"overdue":true,"completedDates":true,"compact":true,"views":true}.
- Test réel : espace vierge + Claude Free, un prompt, pas de relance. Noter modèle, temps, appels visibles, interruptions et autorisations natives. Vérifier 23 lignes, les 6 couples, les 3 rollups, les 5 vues, l'absence de doublons et les mises à jour manuelles. Puis interroger en lecture seule. Refaire sur deux autres parcours indépendants sans contourner les quotas.
- Données attendues au 8/12 : {"counts":[4,6,5,8],"pipeline":177000,"won":12000,"total":189000,"reference":"2026-12-08","todo":["ACT-003","ACT-004","ACT-006"],"overdue":["ACT-003"],"rollups":[["ENT-001",2,60000,"2026-12-04"],["ENT-002",1,65000,null],["ENT-003",2,52000,"2026-12-03"],["ENT-004",1,12000,"2026-12-02"]]}.
- Les dates réalisées sont désormais distinctes des dates prévues. ACT-003 passe au 7/12 pour démontrer le retard. Les numéros fictifs non réservés ont été retirés. Les champs téléphone restent disponibles.
- Capture réelle annotée du menu Plug-ins et de l'état connecté intégrée au HTML, sans identité. Vérifier les autres écrans de connexion avant diffusion. Tester le rendu du portail, le presse-papiers et le comportement de la vue numérique gratuite. Le HTML est autonome et ne demande aucune clé.
- Aucune mise en production certifiée avant passage des critères T01–T13 du dossier V3 et validation visuelle par l'enseignant.

- RC3 : aucun changement de données, schéma ou vues. Un seul appel de création de page supplémentaire pour produire le guide avec les URL réelles. Tester les sept liens et la saisie manuelle ; aucune URL privée d'un étudiant dans le dépôt.

## Recette portail guidé (révision UI 2)

Le 6/12, parcours complet, validations bloquantes, injection du nom avec guillemets, copie simulée, URL Notion et rejet d'un domaine externe, restauration de l'état, réinitialisation et largeur mobile ont passé des tests Chromium sur HTML rendu avec stockage et presse-papiers simulés. Aucune erreur JavaScript observée. La charge utile RC3 correspond exactement au fichier antérieur. L'accès aux services externes et le presse-papiers natif du navigateur de l'étudiant restent à vérifier.
