# Parcours V3.1 (candidate)

Ouvre le fichier index.html téléchargé depuis GitHub dans Chrome ou Edge, ou le site GitHub Pages lorsqu'il a été activé. Le portail contient les briques compilées de cette version. Il n'appelle pas Claude ni Notion ; tu déclenches la construction dans Claude après avoir connecté ton workspace gratuit dédié. Saisis son nom et confirme le périmètre, copie le prompt unique, puis colle-le dans Claude. N'ajoute aucun connecteur GitHub. En cas d'interruption, utilise la reprise de la même conversation. 

Le CRM s'ouvre directement sur Sales Command Center (racine NEXUS CRM). Trois pages enfants : Comptes & Contacts, Data Hub, Guide express. Les quatre bases sont uniques, les cinq vues liées sont dynamiques. Un seul graphique numérique facultatif est réservé au pipeline actif. Les 3 rollups sont calculés depuis les relations ; Date réalisée sert à l'historique, Date à la planification. Pour les nouvelles fiches, laisse Réf. démo vide. Le jeu initial dénormalisé est dans releases/v3.1/Export_initial_etudiant.csv. Ne mélange pas les fichiers V3 et V3.1.

Les séquences 6 h du conducteur V3 restent applicables : analyser l'export, modéliser les quatre objets, construire puis manipuler, reporting, MCP, restitution. Les références et les résultats attendus sont actualisés dans la recette V3.1. Le portail contient une capture réelle annotée du menu Plug-ins et de l'état connecté, recadrée sans identité. Les écrans d'ajout et d'autorisation restent à vérifier pendant la recette.

RC2 : correction du rollup de comptage. Un premier test RC1 a produit le CRM complet selon le compte rendu de Claude ; les vérifications visuelles et métier restent nécessaires.

RC3 : dans Notion, le Guide express devient le parcours de prise en main. Il contient l'ordre de saisie, les champs à renseigner, les liens vers les bases et le suivi quotidien. Le guide est créé après les bases pour résoudre les URL propres à chaque étudiant.

## Portail guidé (révision UI 2)

Télécharge index.html et ouvre-le dans Chrome ou Edge. Suis les huit étapes : espace Notion, nom exact, connexion, modèle IA, construction, vérification, prise en main manuelle, lecture MCP. Les validations sont déclaratives et bloquent la progression. Le nom et le lien facultatif du CRM sont stockés localement si le navigateur l'autorise. En cas d'interruption, utilise le prompt de reprise dans la même conversation. Ne relance pas le prompt maître. Le CSV est accessible via Options pour l'analyse pédagogique. Aucune API ni clé nécessaire.
