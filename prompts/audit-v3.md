# Prompt d'audit en lecture seule | NEXUS CRM V3

Tu dois auditer un CRM NEXUS CRM V3 existant dans Notion. Cet audit est strictement en lecture seule.

Manifeste de référence : `https://raw.githubusercontent.com/Dekariane14/nexus-crm-v3/main/releases/v3/manifest.json`

## Interdictions

- Ne crée, ne modifie, ne supprime, ne déplace et ne renomme aucun élément.
- Ne corrige rien automatiquement.
- N'écris aucune donnée dans Notion.
- Ne déduis pas qu'une fonction existe à partir de son seul nom. Inspecte sa configuration.

## Contrôles

1. Confirme le workspace et la page racine `NEXUS CRM`.
2. Vérifie les quatre bases canoniques et leurs propriétés.
3. Vérifie les six paires de relations dans les deux sens.
4. Vérifie les trois rollups et leurs paramètres d'agrégation.
5. Vérifie les comptages attendus : 4 entreprises, 6 contacts, 5 opportunités, 8 actions.
6. Vérifie les cinq vues fonctionnelles, leurs emplacements, filtres, tris et propriétés visibles.
7. Vérifie que les pages fonctionnelles utilisent des vues liées des bases canoniques, sans bases copiées.
8. Vérifie que le Command Center est une page standard et non un dashboard payant.
9. Vérifie que le Guide express est séparé du CRM opérationnel.
10. Vérifie qu'un utilisateur peut créer et mettre à jour une fiche manuellement, sans passer par Claude.
11. Vérifie la lisibilité sur ordinateur et sur mobile si l'outil permet de l'observer.
12. Vérifie la présence de données réelles ou personnelles. Si tu en détectes, ne les reproduis pas dans le rapport. Signale uniquement leur emplacement et recommande leur retrait par le propriétaire.

## Rapport

Pour chaque critère T01 à T13 du manifeste, indique : `Conforme`, `Partiel`, `Non conforme` ou `Non vérifiable`.

Pour chaque constat, cite l'élément Notion observé et son ID si disponible. Distingue clairement les preuves observées, les déductions et les limites du connecteur.

Termine par :
- nombre de critères bloquants conformes ;
- blocages à traiter ;
- éléments non vérifiables ;
- recommandations de correction, sans les appliquer.
