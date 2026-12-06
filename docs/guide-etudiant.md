# Guide étudiant | Construire NEXUS CRM V3

## Ce que tu vas construire

Tu vas créer ton propre CRM commercial dans Notion. Tu pars d'un espace vierge. Tu ne copies pas un CRM déjà construit.

Le CRM s'organise autour de quatre objets :

- **Entreprise** : l'organisation que tu prospectes ou qui est cliente.
- **Contact** : la personne avec laquelle tu échanges.
- **Opportunité** : une affaire commerciale potentielle ou gagnée/perdue.
- **Action commerciale** : une interaction ou une prochaine étape à réaliser.

Une entreprise peut avoir plusieurs contacts, plusieurs opportunités et plusieurs actions. Un contact peut être rattaché à plusieurs affaires ou interactions. Une opportunité peut être suivie par plusieurs actions.

```mermaid
erDiagram
  ENTREPRISES ||--o{ CONTACTS : regroupe
  ENTREPRISES ||--o{ OPPORTUNITES : porte
  ENTREPRISES ||--o{ ACTIONS : historise
  CONTACTS ||--o{ OPPORTUNITES : intervient
  CONTACTS ||--o{ ACTIONS : participe
  OPPORTUNITES ||--o{ ACTIONS : declenche
```

## Avant de commencer

- Un compte Notion Free.
- Un compte Claude Free.
- Le connecteur Notion existant, s'il est proposé sur le compte utilisé.
- Un espace Notion de cours vierge ou dédié à cet exercice.
- Aucun fichier ou donnée personnelle ou professionnelle sensible dans cet espace.

Tu n'as pas besoin de compte GitHub, de jeton GitHub, de serveur local ou d'installation logicielle.

## Étape 1 | Préparer Notion

1. Ouvre Notion.
2. Crée un espace de travail dédié à l'exercice ou utilise un espace de cours vide.
3. Laisse le workspace vierge : ne crée pas encore la page `NEXUS CRM`. Le prompt de construction la créera après le précontrôle.
4. N'autorise pas Claude à accéder à un espace contenant des données professionnelles ou personnelles sensibles.
5. Vérifie le nom du workspace avant de confirmer toute écriture.

## Étape 2 | Préparer Claude

1. Ouvre Claude Free.
2. Vérifie le modèle effectivement disponible sur ton compte.
3. Vérifie que le connecteur Notion est présent et connecté.
4. Lis les permissions demandées avant de les accepter.
5. N'ajoute aucun connecteur GitHub. Le dépôt sert uniquement à fournir le manifeste et les fichiers publics.

## Étape 3 | Lancer la construction

1. Ouvre le fichier [Prompt de construction](../prompts/build-v3.md).
2. Copie son contenu dans Claude.
3. Claude doit d'abord lire le manifeste public et les deux ressources techniques MCP nécessaires :

   `https://raw.githubusercontent.com/Dekariane14/nexus-crm-v3/main/releases/v3/manifest.json`

4. Claude doit confirmer le workspace, les permissions, l'absence de doublons et les outils MCP disponibles.
5. Ne confirme l'écriture que lorsque le bon espace est affiché.
6. Claude crée la page racine et les pages enfants. Il construit ensuite le CRM phase par phase. Garde le dernier checkpoint communiqué.

**Important :** si Claude ne parvient pas à lire le manifeste, la construction doit s'arrêter avant toute écriture. Télécharge alors le fichier [manifest.json](../releases/v3/manifest.json) et joins-le à la conversation. Aucun schéma ne doit être deviné.

## Étape 4 | Comprendre les pages

```mermaid
flowchart TD
  A[NEXUS CRM] --> B[Command Center]
  A --> C[Comptes & Contacts]
  A --> D[Data Hub]
  A --> E[Guide express]
  B --> F[Actions à traiter]
  B --> G[Pipeline actif]
  C --> H[Galerie Entreprises]
  C --> I[Répertoire contacts]
  D --> J[4 bases sources]
  D --> K[Calendrier commercial]
```

- **Command Center** : ce que tu dois traiter et les affaires en cours.
- **Comptes & Contacts** : ton portefeuille et les interlocuteurs.
- **Data Hub** : les quatre bases sources. C'est la source de vérité.
- **Guide express** : les règles d'utilisation.

Les pages fonctionnelles affichent des vues liées des mêmes bases. Il ne faut pas créer de bases en double.

## Étape 5 | Vérifier les quatre bases

| Base | Ce qu'elle contient |
| --- | --- |
| Entreprises | Secteur, site web, statut, contacts, opportunités et actions reliés. |
| Contacts | Fonction, coordonnées, statut, entreprise et interactions. |
| Opportunités | Besoin, montant, étape, probabilité, date cible et contact principal. |
| Actions commerciales | Date, type, statut, priorité, compte rendu et prochaine étape. |

Vérifie que les relations sont accessibles depuis les deux bases liées. Les trois rollups de la base Entreprises doivent calculer le nombre de contacts, la valeur cumulée des opportunités et la dernière interaction.

## Étape 6 | Faire le test de mise à jour

1. Crée une nouvelle entreprise de test.
2. Ajoute un contact et rattache-le à cette entreprise.
3. Crée une opportunité reliée à l'entreprise et au contact.
4. Ajoute une action commerciale datée et relie-la aux objets concernés.
5. Modifie l'étape de l'opportunité.
6. Termine l'action.
7. Vérifie que les vues et les rollups reflètent les changements.

Cette manipulation doit pouvoir être faite directement dans Notion, sans demander à Claude de créer chaque fiche.

## Données de démonstration

Le jeu de données est entièrement fictif : 4 entreprises, 6 contacts, 5 opportunités et 8 actions. Les noms, e-mails, sites et numéros sont des données de démonstration. Ne les remplace pas par des données réelles de clients ou de camarades.

- [Export initial étudiant CSV](../data/Export_initial_etudiant.csv)
- Le classeur Excel facultatif est inclus dans le kit complet fourni séparément par l'enseignant. Le dépôt GitHub publie le CSV et le JSON.
- [Dataset normalisé JSON](../data/demo-dataset.json)

L'export initial est volontairement dénormalisé. Plusieurs lignes répètent les informations d'une même entreprise ou d'un même contact. Cette répétition sert à comprendre pourquoi un CRM doit séparer les objets puis les relier.

## Si la construction s'interrompt

Ne relance pas le prompt principal. Copie le dernier checkpoint et utilise le [Prompt de reprise](../prompts/recovery-v3.md). Claude doit inspecter ce qui existe déjà et reprendre uniquement les opérations manquantes.

## Tester la connexion MCP

Une fois le CRM construit, demande à Claude une lecture simple, sans modification :

> À partir de mon CRM, liste les actions à traiter dans les sept prochains jours. Pour chacune, indique l'entreprise, le contact, l'opportunité et la prochaine étape. Ne modifie aucune donnée.

Cette requête permet de vérifier que Claude lit les données Notion via la connexion MCP. Elle sert aussi à discuter de la différence entre une base de données, un connecteur et un protocole.

## Pour contrôler le résultat

Tu peux utiliser le [Prompt d'audit](../prompts/audit-v3.md). Il est en lecture seule et ne doit modifier aucune donnée.

## Sécurité et bonnes pratiques

- Utilise un espace dédié et des données fictives.
- Vérifie les permissions avant d'autoriser le connecteur Notion.
- Ne colle jamais de mot de passe, clé API ou jeton dans le dépôt ou dans un prompt public.
- Ne publie aucune donnée d'étudiant ou de contact réel.
- Ne laisse pas Claude modifier une base si tu ne comprends pas l'opération demandée.
- Les écritures et corrections doivent être confirmées par toi.

## Comprendre MCP

MCP est un protocole qui permet à une application d'IA d'utiliser des outils ou des données externes via un serveur compatible. Dans cet exercice, Claude utilise la connexion Notion existante pour interagir avec ton workspace. GitHub ne sert qu'à héberger les spécifications publiques. Il n'est ni un connecteur MCP supplémentaire ni le moteur du CRM.

## Limite du guide visuel

Cette version est un guide textuel. Les captures d'écran annotées de l'interface Claude et de la connexion Notion seront ajoutées après une recette sur les interfaces réellement utilisées par les étudiants. Les intitulés de menus peuvent évoluer. Ne pas publier de capture contenant un compte, un workspace ou des données personnelles réels.
