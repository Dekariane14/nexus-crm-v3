# Blueprint technique | NEXUS CRM V3

## 1. Positionnement

NEXUS CRM V3 est un modèle de CRM commercial construit dans Notion depuis un workspace vierge. Claude assiste l'étudiant via le connecteur MCP Notion existant. GitHub héberge une bibliothèque publique de spécifications versionnées. Le dépôt ne contient pas de serveur MCP, de backend ou de moteur d'exécution.

## 2. Architecture canonique

Quatre bases sources uniques :

| Base | Fonction | Propriétés structurantes |
| --- | --- | --- |
| Entreprises | Portefeuille de comptes | Entreprise, secteur, site web, statut, relations, rollups |
| Contacts | Répertoire des interlocuteurs | Nom complet, entreprise, fonction, e-mail, téléphone, statut, relations |
| Opportunités | Suivi des affaires | Nom, entreprise, contact principal, montant, étape, probabilité, date cible, actions |
| Actions commerciales | Historique et prochaines étapes | Action, date, type, statut, priorité, entreprise, contact, opportunité, compte rendu, prochaine étape |

### Relations

1. Entreprises ↔ Contacts
2. Entreprises ↔ Opportunités
3. Entreprises ↔ Actions commerciales
4. Contacts ↔ Opportunités
5. Contacts ↔ Actions commerciales
6. Opportunités ↔ Actions commerciales

Les relations sont réciproques lorsque Notion et le connecteur le permettent. Les objets non encore qualifiés peuvent conserver des relations facultatives lorsque le manifeste l'autorise.

### Rollups cœur

- Nombre de contacts par entreprise : comptage des contacts reliés.
- Valeur cumulée des opportunités par entreprise : somme de tous les montants reliés, quel que soit le statut de l'opportunité.
- Dernière interaction par entreprise : date la plus récente parmi les actions reliées.

## 3. Pages fonctionnelles

- NEXUS CRM : page racine et navigation.
- Command Center : Actions à traiter et Pipeline actif.
- Comptes & Contacts : galerie Entreprises et Répertoire contacts.
- Data Hub : les quatre bases sources avec leur vue table.
- Guide express : saisie, mise à jour, qualité des données et MCP.

Le Command Center est une page Notion standard. Il ne dépend pas des dashboards natifs payants.

## 4. Vues fonctionnelles

| Vue | Base | Type | Emplacement |
| --- | --- | --- | --- |
| Actions à traiter | Actions commerciales | Table liée | Command Center |
| Pipeline actif | Opportunités | Kanban lié | Command Center |
| Entreprises | Entreprises | Galerie liée | Comptes & Contacts |
| Répertoire contacts | Contacts | Table liée | Comptes & Contacts |
| Calendrier commercial | Actions commerciales | Calendrier | Data Hub |

Les quatre bases conservent aussi leur vue table source. Cela représente cinq vues fonctionnelles supplémentaires, en plus des vues sources.

## 5. Données de démonstration

Le dataset contient 23 enregistrements : 4 entreprises, 6 contacts, 5 opportunités et 8 actions commerciales. Les identifiants pédagogiques sont stables et distincts des IDs de pages Notion. Toutes les données sont fictives.

## 6. Parcours de construction

1. Précontrôle du workspace, des permissions et des doublons.
2. Création de la page racine, des pages fonctionnelles et des quatre bases.
3. Création des propriétés non relationnelles.
4. Création et vérification des six paires de relations.
5. Création et vérification des trois rollups.
6. Création des enregistrements et des relations entre eux.
7. Création des cinq vues et mise en page.
8. Audit des comptages et test de bout en bout.

## 7. Contraintes et limites

- Cible : Notion Free et Claude Free.
- Les outils MCP et leurs permissions doivent être vérifiés au moment de l'exécution.
- Un prompt étudiant principal orchestre plusieurs opérations MCP.
- Le budget indicatif de 22 à 28 opérations MCP est une cible de conception, pas une mesure observée ni une garantie de quota. Les relations peuvent être créées progressivement dans le DDL des bases lorsque le connecteur le permet, afin de réduire les mises à jour séparées.
- Les modèles de saisie sont optionnels si le connecteur ne permet pas leur création.
- Aucune synchronisation d'e-mails, calendrier ou appels.
- Aucun serveur MCP personnalisé, backend propriétaire, scoring prédictif ou automatisation avancée.

## 8. Référence machine

La spécification détaillée et consolidée est dans [`releases/v3/manifest.json`](../releases/v3/manifest.json). Toute divergence entre cette synthèse humaine et le manifeste doit être résolue en faveur du manifeste après vérification de la version.

## 9. Stratégie de construction sobre

- Le prompt crée la page racine. L'étudiant ne la crée pas manuellement.
- Les bases sont créées dans un ordre qui permet de réutiliser les data source IDs déjà obtenus.
- Les relations réciproques sont ajoutées dans le DDL de création lorsque la version du connecteur le prend en charge. Sinon, seules les relations manquantes sont ajoutées ensuite.
- Les enregistrements sont créés en quatre lots dépendants : entreprises, contacts, opportunités, actions.
- Les cinq vues réutilisent les configurations DSL stockées dans le manifeste.
- Le parcours principal ne crée ni templates ni layouts avancés. Les relations restent visibles comme propriétés sans vues intégrées redondantes.
