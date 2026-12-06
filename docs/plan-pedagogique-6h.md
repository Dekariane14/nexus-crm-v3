# Conducteur pédagogique | Construire un CRM

**Euridis Business School · Bachelor BDHT, 3e année · Bloc 2 · Parcours marketing**  
**Mardi 8 décembre 2026 · Présentiel · Français**  
**Durée : 6 heures effectives. Enveloppe : 7 heures de présence hors déjeuner, avec 60 minutes de pauses et marges.**

## 1. Finalité de la séance

À partir d'un export commercial fictif, les étudiants comprennent pourquoi les données d'un CRM doivent être structurées, séparées par objets puis reliées. Ils construisent dans Notion un CRM individuel comportant quatre bases, des relations, des rollups, des vues métiers et une page d'accueil. Ils testent ensuite une mise à jour manuelle et découvrent le rôle d'une connexion MCP existante.

Le module ne comporte pas de note de contrôle continu. Les preuves ci-dessous sont formatives. L'évaluation certificative est commune aux modules du bloc et intervient en fin de bloc.

## 2. Objectifs du syllabus et preuves observables

| Objectif du syllabus | Activité | Preuve formative |
| --- | --- | --- |
| Construire un CRM fonctionnel avec Notion | Construire depuis un workspace vierge. | Le CRM comporte les quatre bases et les pages d'usage. |
| Créer et structurer plusieurs bases interconnectées | Créer Entreprises, Contacts, Opportunités et Actions. | Les propriétés essentielles sont présentes et compréhensibles. |
| Comprendre la modélisation des données | Classer les colonnes de l'export et distinguer les objets. | L'étudiant explique pourquoi une entreprise, un contact, une opportunité et une action ne sont pas le même objet. |
| Organiser les informations dans un environnement unique | Organiser les bases dans Data Hub et les vues liées dans les pages métier. | L'étudiant retrouve la source de vérité et sait où consulter chaque information. |
| Définir les données à stocker et historiser | Distinguer données de compte, de contact, d'affaire et d'interaction. | Les champs sont affectés à la bonne base. |
| Exploiter les relations et rollups | Relier les bases et consulter les agrégats. | Un contact est relié à son entreprise et les rollups se mettent à jour. |
| Construire des vues adaptées aux usages commerciaux | Créer table, Kanban, calendrier, filtres et tris. | L'étudiant retrouve les opportunités actives et les actions à traiter. |
| Préparer tableaux de bord et reportings | Assembler le Command Center avec des vues liées dynamiques. | La page d'accueil reflète les données des bases, sans KPI statique. |
| Comprendre le principe MCP | Expliquer le connecteur et réaliser une requête de lecture. | L'étudiant formule une demande à Claude et identifie que les données proviennent de Notion. |

## 3. Fil rouge et données

Une entreprise fictive de services IT suit un portefeuille B2B. Le même jeu de données sert à l'analyse initiale, à la construction, au reporting et à l'initiation MCP.

- 4 entreprises ;
- 6 contacts ;
- 5 opportunités ;
- 8 actions commerciales ;
- 23 enregistrements au total.

Toutes les données sont fictives. L'export initial est volontairement dénormalisé : une ligne par action, avec répétition des informations de compte, contact et opportunité. Cette répétition sert à faire apparaître les problèmes de redondance et de mise à jour.

**Question d'ouverture :** « Quelles informations décrivent une entreprise, une personne, une affaire ou une interaction ? Quelles données faut-il relier ? Quelles données faut-il historiser ? Que doit voir un commercial pour décider de sa prochaine action ? »

## 4. Déroulé minuté

| Horaire | Durée effective | Séquence et activité | Trace / preuve |
| --- | ---: | --- | --- |
| 09:30–09:50 | 20 min | Accroche, rôle du CRM, situation commerciale et objectifs. | L'étudiant formule l'utilité d'un CRM pour agir. |
| 09:50–10:30 | 40 min | Analyse de l'export : colonnes, répétitions, objets, informations à historiser. | Classification des champs et questions de reporting. |
| 10:30–11:00 | 30 min | Modélisation : quatre objets, propriétés et relations. | Schéma simple des quatre bases. |
| 11:00–11:15 | Pause | Pause. | Marge opérationnelle. |
| 11:15–12:15 | 60 min | Création des quatre bases et paramétrage des propriétés avec Claude. | Quatre bases présentes et lisibles. |
| 12:15–12:45 | 30 min | Relations et premiers rollups. | Un contact relié à une entreprise ; un rollup visible. |
| 12:45–13:00 | Marge | Assistance technique et sauvegarde des checkpoints. | Les blocages sont localisés. |
| 13:00–14:00 | Déjeuner | Hors volume effectif. | Pause déjeuner. |
| 14:00–14:20 | 20 min | Finalisation des relations et rollups. | Navigation entre fiches. |
| 14:20–15:05 | 45 min | Vues tableau, Kanban, calendrier, filtres et tris. | L'étudiant retrouve les affaires et actions utiles. |
| 15:05–15:20 | Pause | Pause. | Marge opérationnelle. |
| 15:20–15:55 | 35 min | Command Center et préparation du reporting. | Page d'accueil avec vues liées dynamiques. |
| 15:55–16:35 | 40 min | Introduction IA/MCP : connexion existante, principe et cas d'usage CRM. | Une requête de lecture et une analyse simple. |
| 16:35–17:00 | 25 min | Test de mise à jour : ajouter une action, changer une étape, vérifier l'affichage. | L'étudiant sait maintenir le CRM. |
| 17:00–17:15 | 15 min | Restitution collective et synthèse. | Présentation d'un choix de conception et d'un usage métier. |
| 17:15–17:30 | Marge | Assistance finale et clôture. | Les difficultés restantes sont recensées. |

**Contrôle du temps :** 360 minutes d'apprentissage effectif. 60 minutes de pauses et marges techniques. Une heure de déjeuner s'ajoute à l'enveloppe de présence. Le syllabus officiel fixe 6 heures de cours en présentiel.

## 5. Architecture minimale bien faite

- Quatre bases canoniques : Entreprises, Contacts, Opportunités, Actions commerciales.
- Six relations réciproques : Entreprises-Contacts, Entreprises-Opportunités, Entreprises-Actions, Contacts-Opportunités, Contacts-Actions, Opportunités-Actions.
- Trois rollups sur Entreprises : nombre de contacts, valeur cumulée de toutes les opportunités, dernière interaction.
- Cinq vues fonctionnelles : Actions à traiter, Pipeline actif, galerie Entreprises, Répertoire contacts, Calendrier commercial.
- Quatre vues table sources dans Data Hub.
- Un Command Center en page Notion standard avec vues liées. Aucun Dashboard view natif payant.
- Les modèles de saisie et layouts avancés restent optionnels. Ils ne doivent pas retarder la construction du CRM cœur.

## 6. Séquence IA et MCP

Le syllabus demande de comprendre le principe MCP, ses cas d'usage et la configuration simple d'une connexion existante dans Notion. Il ne demande pas de développer un serveur MCP.

Requête de lecture proposée :

> À partir de mon CRM, liste les actions à traiter dans les sept prochains jours. Pour chacune, indique l'entreprise, le contact, l'opportunité et la prochaine étape. Ne modifie aucune donnée.

Cette activité permet de distinguer le CRM (les données et vues Notion), le connecteur (l'accès à l'outil) et le protocole MCP (la manière dont l'application IA échange avec l'outil).

## 7. Organisation et modalités

- Construction individuelle dans l'espace Notion de chaque étudiant.
- Analyse initiale et restitution collective possibles en binôme ou petit groupe.
- Apport théorique bref, exercices oraux et écrits applicatifs, exemple concret fictif, construction guidée et transfert individuel.
- Pas de note de contrôle continu créée pour ce module.
- Les difficultés d'accès à Claude Free, Notion Free, au connecteur MCP ou au réseau doivent être identifiées avant la séance. Ne jamais annoncer une compatibilité non testée.

## 8. Conditions de réussite et points de vigilance

1. Tester le parcours complet sur un compte Claude Free indépendant et un workspace Notion vierge.
2. Vérifier que les étudiants peuvent connecter Notion et autoriser uniquement l'espace de travail de l'exercice.
3. Vérifier l'accès public au manifeste GitHub depuis Claude Free. Prévoir le téléchargement manuel du manifeste si la récupération échoue.
4. Mesurer les opérations MCP réellement utilisées et les interruptions. Le budget 22 à 28 opérations reste une estimation, pas une garantie de quota.
5. Garder un prompt de reprise ciblé. Ne jamais relancer le prompt de construction complet après une interruption.
6. Ajouter les captures d'écran annotées du parcours de connexion seulement après test sur les interfaces réellement utilisées, sans données personnelles visibles.

## 9. Référence

Euridis Business School, « Syllabus - Construire un CRM », programme BDHT, Bachelor 3e année, Bloc 2, parcours marketing, 6 heures en présentiel, dernière mise à jour 25/05/2026.
