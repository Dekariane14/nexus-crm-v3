# Portail V3.1 · révision UI 2 (2026-12-06)

- Parcours étudiant à huit écrans successifs, inspiré du portail ABM : contrôles bloquants, progression locale, choix du modèle, copie conditionnée, reprise ciblée et retour au CRM.
- Captures réelles annotées et recadrées : menu des espaces Notion, nom de l'espace, connecteur Claude et choix du modèle.
- Aucun changement au moteur RC3, aux données, aux vues ni aux appels MCP prévus.
- Tests Chromium sur interface rendue avec stockage et presse-papiers simulés ; ouverture externe et usage réel à vérifier.

# V3.1.0-rc.3 (2026-12-06)

- Guide express opérationnel dans Notion : parcours de saisie, champs, liens directs et suivi quotidien. Création après les bases, un appel supplémentaire. Aucune modification du schéma, des données ou des vues.
- Recette visuelle RC1 documentée.

# V3.1.0-rc.2 (2026-12-06)

- Correction du rollup Nombre de contacts : `count` au lieu de `count_all`, conformément au résultat du test RC1.
- Journal de recette mis à jour. Aucun ajout de fonctionnalité ni changement de données.

# Changelog V3.1.0-rc.1 (2026-12-06)

- Portail autonome, prompt compact préassemblé, aucun appel GitHub par Claude.
- Accueil fusionné, 3 enfants, 5 vues cœur, graphique unique facultatif.
- Réf. démo stable ; Date réalisée pour historique ; actions en retard et sans date visibles ; données V3.1 synchronisées.
- 4 DDL préconfigurés, lots, 3 rollups groupés ; précontrôle dans le prompt autorisé.
- Capture annotée de l'état connecté intégrée ; recette live et autres écrans à vérifier. Historique V3.0 préservé.

# Changelog | NEXUS CRM V3

Toutes les modifications notables de la bibliothèque sont consignées ici.

## [3.0.0] - 2026-12-06

### Ajouté

- Clarification du parcours étudiant : le workspace reste vierge et le prompt crée la page racine.
- Configurations DSL exactes des cinq vues, notamment le filtre de dates relatives compatible avec la documentation MCP.
- Conducteur pédagogique de 6 heures effectives et version Markdown du cahier des charges.
- Stratégie de construction allégée : relations réciproques ajoutées dans le DDL lorsque le connecteur le permet, lots de données par base, templates et layouts avancés reportés.

- Manifeste consolidé dans `releases/v3/manifest.json`.
- Quatre bases canoniques et six paires de relations réciproques.
- Trois rollups cœur sur la base Entreprises.
- Cinq vues fonctionnelles et quatre vues table sources.
- Dataset fictif embarqué dans le manifeste et distribué séparément en JSON.
- Export initial CSV et classeur étudiant XLSX.
- Prompt de construction principal, prompt de reprise et prompt d'audit en lecture seule.
- Guide étudiant, blueprint technique, règles UX/UI et checklist enseignant.
- Résultats attendus et script de validation structurelle.

### À valider avant diffusion comme version stable

- Construction complète sur un workspace Notion vierge.
- Compatibilité des opérations avec le connecteur MCP Notion réellement disponible.
- Relations, rollups, vues, filtres, tris et mise en page.
- Connexion Claude Free et récupération du manifeste public.
- Consommation, temps de construction et procédure de reprise sur compte indépendant.

### Limites connues

- Les modèles de saisie restent optionnels si le connecteur ne permet pas leur création.
- Les captures d'écran finales devront être produites après la recette sur les interfaces réellement utilisées.
- La cible de 22 à 28 opérations MCP est une estimation de conception, pas une mesure de quota.
