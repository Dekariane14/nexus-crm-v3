# NEXUS CRM

**Version candidate V3.1.0-rc.3 · portail guidé (révision UI 2)** : [portail HTML autonome](index.html) (télécharger le fichier puis ouvrir dans Chrome/Edge), [guide](releases/v3.1/guide.md), [CSV étudiant](releases/v3.1/Export_initial_etudiant.csv), [recette et mesures](releases/v3.1/recette.md). Les briques techniques sont dans `releases/v3.1/`. Le portail affiche huit étapes successives, avec confirmations obligatoires, captures annotées, choix du modèle gratuit, copie du prompt, contrôle du CRM et reprise. Le prompt autonome est assemblé localement à partir des briques compilées ; aucun appel GitHub par Claude. Le fichier `prompts/build-v31.txt` est un exemple avec workspace fictif : adapter le nom via le portail. Cette version est candidate : la construction RC1 sur Claude Free a été rapportée complète, avec une correction de syntaxe intégrée en RC2. Les captures RC1 confirment les valeurs calculées et les vues principales. RC3 améliore uniquement le Guide express ; les liens générés, la saisie manuelle et la consommation restent à valider. Les anciens fichiers V3.0 sont conservés comme historique ci-dessous.

# NEXUS CRM V3

**Bibliothèque publique de spécifications et de composants pédagogiques pour construire un CRM commercial dans Notion.**

- Release : `3.0.0`
- Statut : prototype structuré, recette d'intégration à réaliser
- Date : 6 décembre 2026
- Établissement : Euridis Business School
- Programme : Bachelor BDHT, 3e année, Bloc 2, parcours marketing
- Module : Construire un CRM
- Durée : 6 heures effectives, dans une enveloppe de 7 heures de présence hors déjeuner

> NEXUS CRM V3 n'est pas une application CRM hébergée. Chaque étudiant construit son propre CRM dans son espace Notion. GitHub fournit les spécifications versionnées, les données fictives, les prompts et les procédures de contrôle.

## Accès rapide

- **[Manifeste V3](releases/v3/manifest.json)** : schéma machine de référence.
- **[Prompt de construction](prompts/build-v3.md)** : prompt étudiant principal.
- **[Guide étudiant](docs/guide-etudiant.md)** : préparation de Notion, Claude et mise à jour du CRM.
- **[Conducteur pédagogique 6 h](docs/plan-pedagogique-6h.md)** : déroulé et preuves d'apprentissage.
- **[Export initial CSV](data/Export_initial_etudiant.csv)** : données d'analyse avant modélisation.
- **[Dataset JSON](data/demo-dataset.json)** : données normalisées utilisées par le manifeste.
- **[Télécharger le dépôt complet en ZIP](https://github.com/Dekariane14/nexus-crm-v3/archive/refs/heads/main.zip)** : les fichiers publiés du projet : spécifications, guides, prompts, jeux de données CSV/JSON, tests et script de validation. Le cahier des charges complet et le classeur Excel sont inclus dans le kit complet fourni séparément.

## Démarrage étudiant

1. Disposer d'un compte Notion et d'un workspace vierge dédié à l'exercice.
2. Disposer d'un compte Claude et vérifier que le connecteur Notion est disponible sur ce compte.
3. Ne pas créer manuellement la page `NEXUS CRM` : le prompt la crée après le précontrôle.
4. Lire le guide étudiant, puis copier le prompt de construction une seule fois dans Claude.
5. Vérifier le workspace et confirmer avant la première écriture.
6. Laisser Claude construire le CRM par phases. Conserver les checkpoints en cas d'interruption.
7. Effectuer soi-même le test de création et de mise à jour dans Notion.

Les étudiants n'ont besoin ni d'un compte GitHub, ni d'un jeton GitHub, ni d'un connecteur GitHub, ni d'un serveur local, ni d'un serveur MCP personnalisé.

## La logique GitHub progressive

« Progressive » signifie ici une construction et une utilisation par étapes, avec une bibliothèque publique versionnée. Ce n'est pas un deuxième moteur d'exécution.

- Claude lit une seule fois le manifeste consolidé.
- Le manifeste contient le schéma, les relations, les vues, le dataset et l'ordre de construction.
- La construction Notion avance par phases avec des checkpoints.
- Les documents détaillés, le prompt de reprise et le prompt d'audit sont utilisés uniquement lorsqu'ils sont nécessaires.
- Le dépôt réduit les tokens de conception et les ambiguïtés. Il ne supprime pas les appels MCP nécessaires à la création des pages, bases, lignes et vues.

## Architecture fonctionnelle

```mermaid
flowchart TD
  A[NEXUS CRM] --> B[Command Center]
  A --> C[Comptes & Contacts]
  A --> D[Data Hub]
  A --> E[Guide express]
  D --> F[(Entreprises)]
  D --> G[(Contacts)]
  D --> H[(Opportunités)]
  D --> I[(Actions commerciales)]
  F <--> G
  F <--> H
  F <--> I
  G <--> H
  G <--> I
  H <--> I
  B --> J[Actions à traiter]
  B --> K[Pipeline actif]
```

Quatre bases sources uniques. Les pages fonctionnelles affichent des vues liées. Aucune copie de base ni table parallèle n'est créée.

## Principes non négociables

- Départ depuis un workspace vierge. Le prompt crée la page racine.
- Quatre bases canoniques : Entreprises, Contacts, Opportunités, Actions commerciales.
- Six paires de relations réciproques lorsque le connecteur le permet.
- Trois rollups essentiels sur Entreprises.
- Cinq vues fonctionnelles, en plus des vues table sources.
- Command Center construit avec une page Notion standard et des vues liées. Aucun dashboard natif payant requis.
- Templates et layouts avancés reportés hors du parcours principal pour préserver la sobriété technique.
- Données de démonstration entièrement fictives.
- Une opération MCP non disponible doit être signalée. Elle ne doit pas être remplacée silencieusement.
- Une interruption reprend au dernier checkpoint confirmé, sans reconstruire les éléments déjà créés.

## Validation et limites

Les contrôles locaux vérifient la structure du manifeste, les relations de données, les comptages, les agrégats attendus et les fichiers distribués. Le détail des contrôles est dans le kit complet.

Un contrôle structurel réussi ne prouve pas la compatibilité avec Notion MCP ou Claude Free. Avant diffusion comme version stable, un test doit être réalisé sur un compte Claude Free indépendant et un workspace Notion vierge. Il faut mesurer séparément les opérations MCP observées, les interruptions, la consommation, le temps de construction et les manipulations manuelles restantes.

La cible de 22 à 28 opérations MCP est une estimation de conception issue du cahier des charges, pas une mesure ni une garantie de quota.

## Version et licence

La référence est `3.0.0`. Le statut reste `prototype_validation_required` tant que la recette d'intégration n'est pas passée. Toute modification du schéma, du dataset ou des prompts doit être accompagnée d'une mise à jour du numéro de version et du `CHANGELOG.md`.

Aucune licence ouverte n'est attribuée dans cette release. La visibilité publique permet la lecture du dépôt, elle ne vaut pas autorisation générale de réutilisation ou de republication.
