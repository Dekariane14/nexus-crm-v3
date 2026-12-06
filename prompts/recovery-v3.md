# Prompt de reprise | NEXUS CRM V3

Utilise ce prompt uniquement après une interruption de la construction. Joins ou recopie le dernier checkpoint confirmé par Claude.

---

Tu reprends la construction de NEXUS CRM V3 dans le workspace Notion déjà confirmé.

Le manifeste de référence reste : `https://raw.githubusercontent.com/Dekariane14/nexus-crm-v3/main/releases/v3/manifest.json`

## Règles de reprise

1. Lis le checkpoint fourni par l'étudiant. Il est une trace de progression, pas une preuve suffisante à lui seul.
2. Inspecte en lecture seule l'état actuel du workspace et confirme les IDs, pages, bases, propriétés, relations, rollups, enregistrements et vues déjà présents.
3. Compare l'état réel au manifeste. Marque chaque opération comme confirmée, absente, partielle ou incertaine.
4. Ne recrée jamais une page, base, propriété, relation, rollup, donnée ou vue déjà présente et conforme.
5. Ne supprime ni ne remplace un élément existant sans demande explicite.
6. Si un élément existe mais est incorrect, décris précisément l'écart et propose une correction ciblée. Demande confirmation avant toute correction destructive ou ambiguë.
7. Reprends uniquement à la première opération manquante et sûre. Conserve les IDs Notion déjà confirmés.
8. Si le workspace, les permissions ou l'identité des éléments ne peuvent pas être confirmés, arrête-toi avant toute écriture.
9. Si le manifeste est inaccessible, arrête-toi et demande son téléchargement. Ne devine rien.

## Format de sortie avant reprise

- Dernière phase entièrement confirmée.
- Éléments existants vérifiés et IDs correspondants.
- Éléments absents ou incomplets.
- Éléments incertains qui nécessitent arbitrage.
- Prochaine opération non destructive proposée.

Après confirmation, exécute uniquement les opérations sûres manquantes. Mets à jour le checkpoint à la fin de chaque phase. N'annonce que les opérations effectivement confirmées par le connecteur.
