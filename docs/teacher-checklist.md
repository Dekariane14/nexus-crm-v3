# Checklist enseignant | Préparation et recette NEXUS CRM V3

## Statut de départ

Le package de bibliothèque et ses données ont fait l'objet de contrôles structurels locaux. La compatibilité réelle avec Notion MCP, Claude Free et la consommation de quota n'est pas encore validée. Ne pas présenter le prototype comme certifié avant la recette sur un compte indépendant.

## Avant le cours

- [ ] Dépôt GitHub public accessible en lecture sans connexion.
- [ ] URL brute du manifeste accessible : `releases/v3/manifest.json`.
- [ ] Manifeste téléchargeable si Claude ne peut pas le récupérer.
- [ ] CSV et dataset JSON téléchargeables depuis GitHub. Classeur XLSX disponible dans le kit complet remis par l'enseignant.
- [ ] Workspace de test Notion vierge disponible.
- [ ] Vérifier que les étudiants ne créent pas manuellement la page `NEXUS CRM` : le prompt la crée.
- [ ] Compte Claude Free indépendant disponible.
- [ ] Connecteur Notion réellement disponible et permissions vérifiées.
- [ ] Réseau du campus compatible avec Notion, Claude et GitHub.
- [ ] Aucun compte ou jeu de données réel n'est utilisé pour la démonstration.

## Recette fonctionnelle

| ID | Contrôle | Attendu | Statut initial |
| --- | --- | --- | --- |
| T01 | Construction depuis un workspace vierge | Aucune duplication d'un CRM préfabriqué | À tester |
| T02 | Bases canoniques | 4 bases avec propriétés prévues | À tester |
| T03 | Relations | 6 paires réciproques fonctionnelles | À tester |
| T04 | Rollups | 3 agrégats cohérents | À tester |
| T05 | Vues | Table, Kanban et calendrier disponibles | À tester |
| T06 | Filtres et tris | Usages commerciaux couverts | À tester |
| T07 | Command Center | Vues liées et données dynamiques | À tester |
| T08 | Guide express | Séparé du CRM opérationnel | À tester |
| T09 | Mise à jour manuelle | Création et modification sans Claude | À tester |
| T10 | MCP | Requête de lecture simple possible | À tester |
| T11 | UX | Lisible sur ordinateur et exploitable sur mobile | À tester |
| T12 | Durée | Parcours de 6 heures effectives | À tester |
| T13 | Confidentialité | Aucune donnée personnelle réelle | Contrôle structurel du dataset effectué, contrôle du workspace à tester |

## Scénario de test de bout en bout

1. Créer une entreprise de test.
2. Lui rattacher un contact.
3. Créer une opportunité liée à cette entreprise et à ce contact.
4. Ajouter une action commerciale datée.
5. Modifier l'étape de l'opportunité.
6. Terminer l'action.
7. Vérifier les relations, rollups et vues sans recalcul manuel.

## Mesure de la consommation et du temps

Consigner séparément :

- modèle Claude Free effectivement utilisé et date du test ;
- nombre d'opérations MCP observées, sans les confondre avec le nombre de messages utilisateur ;
- opérations regroupées ou séparées ;
- éventuelles interruptions et reprise ;
- temps de construction ;
- fonctions indisponibles et contournements manuels nécessaires.

La cible de 22 à 28 opérations MCP est une hypothèse de conception, pas un résultat observé ni une garantie de quota. Un prompt utilisateur unique orchestre plusieurs opérations techniques. Le dépôt réduit les tokens de conception et les ambiguïtés, mais ne supprime pas les appels nécessaires à la création dans Notion.

Les templates et layouts avancés sont volontairement exclus du parcours principal. Le guide visuel avec captures annotées reste à produire après une recette sur les interfaces étudiantes réelles.

## Décision de diffusion

Ne marquer la release comme validée qu'après passage de tous les critères bloquants. Toute correction du schéma, du dataset ou des prompts doit être versionnée et inscrite dans le changelog.
