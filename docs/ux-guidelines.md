# NEXUS CRM V3 | Règles UX/UI

## Intention

L'étudiant doit comprendre en quelques secondes où saisir une information, où suivre une affaire et où consulter l'historique. Le CRM doit rester agréable à utiliser après la séance, sans transformer le tableau de bord en écran de reporting surchargé.

## Navigation

Quatre entrées principales, dans cet ordre :

1. **Command Center** : point d'entrée quotidien, centré sur les actions à traiter et le pipeline actif.
2. **Comptes & Contacts** : accès au portefeuille et aux interlocuteurs.
3. **Data Hub** : accès aux quatre bases sources uniques.
4. **Guide express** : règles de saisie, procédure de mise à jour et bonnes pratiques MCP.

## Architecture des données

- Conserver exactement quatre bases canoniques : Entreprises, Contacts, Opportunités, Actions commerciales.
- Les pages fonctionnelles affichent des vues liées de ces bases.
- Ne jamais créer une copie de base pour alimenter une page fonctionnelle.
- Chaque base conserve une vue table source dans Data Hub.
- Les relations doivent être compréhensibles depuis les deux bases concernées.

## Hiérarchie visuelle

- Titres courts et explicites.
- Une phrase d'introduction maximum par page fonctionnelle.
- Sections séparées par des titres, pas par une accumulation d'emojis.
- Afficher en premier les informations qui aident à décider de la prochaine action.
- Éviter les tableaux monolithiques dans le Command Center.
- Limiter chaque vue aux propriétés utiles à son usage.

## Palette

Palette recommandée :

- Bleu nuit pour les titres et repères principaux.
- Bleu moyen pour les éléments de navigation.
- Vert ou teal pour les statuts positifs et les éléments actifs.
- Ambre uniquement pour les alertes et priorités à surveiller.

Trois couleurs d'accent maximum sur une même page. La couleur ne doit jamais être le seul moyen de comprendre un statut.

## Vues fonctionnelles

### Command Center

- **Actions à traiter** : statut `À faire` ou `En cours`, date dans les sept prochains jours, tri croissant par date. Afficher la priorité, l'entreprise, le contact, l'opportunité et le statut.
- **Pipeline actif** : vue Kanban groupée par étape. Exclure les étapes `Gagnée` et `Perdue`. Afficher entreprise, montant, probabilité, date cible et contact principal.

### Comptes & Contacts

- **Entreprises** : galerie compacte. Afficher secteur, statut du compte, nombre de contacts, valeur cumulée des opportunités et dernière interaction.
- **Répertoire contacts** : table triée par entreprise puis par nom. Afficher nom, entreprise, fonction, e-mail et statut.

### Data Hub

- **Calendrier commercial** : calendrier basé sur la date des actions. Masquer les actions annulées lorsque le filtre est disponible.
- Conserver les quatre vues table sources dans les bases canoniques.

## Fiches et modèles

Chaque fiche doit être courte et orientée vers l'usage :

- **Entreprise** : synthèse du compte, contacts clés, opportunités, historique.
- **Contact** : rôle et influence, rattachement, opportunités, interactions.
- **Opportunité** : besoin, montant, étape, interlocuteurs, prochaine étape.
- **Action commerciale** : date, type, statut, compte rendu, prochaine étape.

Les modèles de saisie sont optionnels si le connecteur ne sait pas les créer. Les relations ne doivent jamais être préremplies avec des valeurs fictives.

## Données et indicateurs

- Aucun KPI statique saisi à la main.
- Les nombres et montants affichés proviennent des bases et des rollups.
- Le rollup `Valeur cumulée des opportunités` inclut les opportunités liées, quel que soit leur statut. Le libellé ne doit pas laisser penser qu'il s'agit uniquement du pipeline ouvert.
- Les montants sont en euros.
- Les dates doivent être lisibles et cohérentes.

## Compatibilité gratuite

- Utiliser une page Notion standard pour le Command Center.
- Utiliser des vues liées des bases canoniques.
- Ne pas exiger de Dashboard view native, de graphique payant ou de fonctionnalité réservée à Business/Enterprise.
- Le CRM doit rester utilisable même si une fonction de présentation optionnelle n'est pas disponible.

## Ordinateur et mobile

L'ordinateur est le support prioritaire de construction. Les pages doivent néanmoins rester consultables sur mobile : titres courts, vues non excessivement larges, informations essentielles visibles en premier.

## Règle de validation

Un choix UX n'est accepté que s'il facilite la saisie, la lecture, le suivi ou la décision commerciale. Les éléments décoratifs sans utilité opérationnelle sont écartés.

## Configuration exacte des vues

Les configurations sont stockées dans `configure_dsl` pour chaque vue du manifeste. Le prompt doit les réutiliser sans les réinventer et lire `notion://docs/view-dsl-spec` avant la création.

- **Actions à traiter** : statuts `À faire` ou `En cours`, dates comprises entre aujourd'hui et `one_week_from_now`, tri par date croissante.
- **Pipeline actif** : étapes `Gagnée` et `Perdue` exclues, regroupement par `Étape`.
- **Calendrier commercial** : calendrier sur `Date`, actions `Annulée` exclues.
- **Entreprises** : galerie compacte, avec secteur, statut et trois rollups utiles.
- **Répertoire contacts** : table triée par entreprise puis nom.

Le prompt de construction ne crée pas de vues relationnelles dans les fiches des enregistrements. Les relations sont conservées comme propriétés afin d'éviter les doublons visuels. Les layouts avancés et les templates sont hors du parcours principal.
