#!/usr/bin/env python3
"""Validate the static NEXUS CRM V3 release package. Standard library only."""
from pathlib import Path
import json, csv, sys, zipfile, re
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "releases/v3/manifest.json"
DATASET = ROOT / "data/demo-dataset.json"
EXPECTED = ROOT / "tests/expected-results.json"
CSV_FILE = ROOT / "data/Export_initial_etudiant.csv"
XLSX_FILE = ROOT / "data/NEXUS_CRM_V3_Jeu_de_donnees.xlsx"
errors=[]
def check(condition,message):
    if not condition: errors.append(message)
def load(path):
    try: return json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        errors.append(f"JSON illisible {path.relative_to(ROOT)}: {exc}")
        return {}

m=load(MANIFEST); d=load(DATASET); e=load(EXPECTED)
check(m.get('release')=='3.0.0','La release du manifeste doit être 3.0.0.')
check(m.get('decisions',{}).get('database_architecture')=='four_canonical_databases','Architecture quatre bases non confirmée.')
check(m.get('decisions',{}).get('github_strategy')=='progressive','Stratégie GitHub progressive non déclarée.')
check(m.get('decisions',{}).get('priority_profile')=='balanced','Priorité balanced non déclarée.')
check(m.get('context',{}).get('syllabus_hours')==6,'Le volume du syllabus doit être de six heures effectives.')
check(m.get('demo_dataset',{}).get('counts')==d.get('counts'),'Les comptages du dataset embarqué divergent.')
for key in ('companies','contacts','opportunities','actions'):
    check(m.get('demo_dataset',{}).get(key)==d.get(key),f"Le dataset embarqué diverge pour {key}.")

dbs=m.get('architecture',{}).get('canonical_databases',[])
check(len(dbs)==4,'Le manifeste doit contenir exactement quatre bases canoniques.')
db_by_key={x.get('key'):x for x in dbs}
check(len(db_by_key)==4,'Les clés de bases doivent être uniques.')
rel=m.get('architecture',{}).get('relationship_pairs',[])
check(len(rel)==6,'Le manifeste doit contenir six paires de relations.')
views=m.get('views',[])
check(len(views)==5,'Le manifeste doit contenir cinq vues fonctionnelles.')
check(len(m.get('acceptance_tests',[]))==13,'Le manifeste doit contenir 13 critères de recette.')

prop_maps={}
for db in dbs:
    props=db.get('properties',[])
    keys=[p.get('key') for p in props]
    names=[p.get('name') for p in props]
    check(len(keys)==len(set(keys)),f"Clés de propriétés dupliquées dans {db.get('key')}.")
    check(len(names)==len(set(names)),f"Noms de propriétés dupliquées dans {db.get('key')}.")
    prop_maps[db.get('key')]={p.get('key'):p for p in props}
for r in rel:
    a=db_by_key.get(r.get('from_database')); b=db_by_key.get(r.get('to_database'))
    check(a is not None and b is not None,f"Base inconnue dans {r.get('id')}.")
    if a and b:
        pa=prop_maps[a['key']].get(r.get('from_property'))
        pb=prop_maps[b['key']].get(r.get('to_property'))
        check(pa is not None,f"Propriété source absente pour {r.get('id')}.")
        check(pb is not None,f"Propriété réciproque absente pour {r.get('id')}.")
        if pa: check(pa.get('type')=='relation' and pa.get('target_database')==b['key'],f"Relation source incohérente pour {r.get('id')}.")
        if pb: check(pb.get('type')=='relation' and pb.get('target_database')==a['key'],f"Relation réciproque incohérente pour {r.get('id')}.")
        check(r.get('reciprocal') is True,f"Relation non réciproque non documentée : {r.get('id')}.")

company_props=prop_maps.get('companies',{})
expected_rollups={'contact_count':('contacts','name','count_all'),'opportunity_amount_total':('opportunities','amount','sum'),'last_interaction_date':('actions','date','latest_date')}
for key,(relation,target,aggregation) in expected_rollups.items():
    p=company_props.get(key,{})
    check(p.get('type')=='rollup',f"Rollup {key} absent.")
    check(p.get('relation_property')==relation and p.get('target_property')==target and p.get('aggregation')==aggregation,f"Configuration du rollup {key} incorrecte.")

page_keys={p.get('key') for p in m.get('workspace_layout',{}).get('pages',[])}
for v in views:
    check(v.get('database') in db_by_key,f"Base inconnue dans la vue {v.get('key')}.")
    check(v.get('placement') in page_keys,f"Emplacement inconnu dans la vue {v.get('key')}.")
    check(bool(v.get('configure_dsl')),f"DSL manquant pour {v.get('key')}.")
    dsl=v.get('configure_dsl','')
    check('relative_date_range' not in dsl,f"Opérateur de date non documenté dans {v.get('key')}.")
    if v.get('type')=='board': check('GROUP BY' in dsl,f"Vue board sans GROUP BY : {v.get('key')}.")
    if v.get('type')=='calendar': check('CALENDAR BY' in dsl,f"Vue calendrier sans CALENDAR BY : {v.get('key')}.")
    db=db_by_key.get(v.get('database'),{})
    props={x.get('key'):x for x in db.get('properties',[])}
    names={x.get('name') for x in db.get('properties',[])}
    for key in v.get('visible_properties',[]): check(key in props,f"Propriété visible inconnue {key} dans {v.get('key')}.")
    for match in re.findall(r'(?:FILTER|SORT BY|GROUP BY|CALENDAR BY|SHOW|WIDTH)\s+\"([^\"]+)\"',dsl,re.I): check(match in names,f"Libellé de propriété DSL inconnu '{match}' dans {v.get('key')}.")
check('notion://docs/view-dsl-spec' in m.get('notion_mcp_requirements',{}).get('read_resources_before_writes',[]),'La ressource DSL doit être déclarée.')

collections={k:d.get(k,[]) for k in ('companies','contacts','opportunities','actions')}
for key,records in collections.items():
    check(len(records)==d.get('counts',{}).get(key),f"Comptage incorrect pour {key}.")
    ids=[r.get('id') for r in records]
    check(len(ids)==len(set(ids)),f"Identifiants dupliqués dans {key}.")
company_ids={x['id'] for x in collections['companies']}; contact_ids={x['id'] for x in collections['contacts']}; opportunity_ids={x['id'] for x in collections['opportunities']}
for c in collections['contacts']:
    check(c.get('company_id') in company_ids,f"Clé entreprise invalide pour {c.get('id')}.")
    check((c.get('email') or '').endswith('@example.com'),f"E-mail non fictif pour {c.get('id')}.")
for o in collections['opportunities']:
    check(o.get('company_id') in company_ids,f"Clé entreprise invalide pour {o.get('id')}.")
    check(o.get('primary_contact_id') in contact_ids,f"Clé contact invalide pour {o.get('id')}.")
    check(isinstance(o.get('amount_eur'),(int,float)) and o['amount_eur']>=0,f"Montant invalide pour {o.get('id')}.")
    check(isinstance(o.get('probability_pct'),int) and 0<=o['probability_pct']<=100,f"Probabilité invalide pour {o.get('id')}.")
for a in collections['actions']:
    check(a.get('company_id') in company_ids,f"Clé entreprise invalide pour {a.get('id')}.")
    check(a.get('contact_id') in contact_ids,f"Clé contact invalide pour {a.get('id')}.")
    check(a.get('opportunity_id') in opportunity_ids,f"Clé opportunité invalide pour {a.get('id')}.")

try:
    with CSV_FILE.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f, delimiter=';'))
    check(len(rows)==e.get('dataset',{}).get('teaching_export_rows'),'Nombre de lignes inattendu dans le CSV.')
    check(len(rows)==len(collections['actions']),'Le CSV doit contenir une ligne par action.')
    check(rows and rows[0].get('action_id') is not None,'Le CSV ne contient pas les colonnes attendues.')
except Exception as exc: errors.append(f"CSV illisible: {exc}")

ref=e.get('reference_date')
for company in collections['companies']:
    cid=company['id']; c_contacts=[x for x in collections['contacts'] if x['company_id']==cid]; c_opps=[x for x in collections['opportunities'] if x['company_id']==cid]; c_actions=[x for x in collections['actions'] if x['company_id']==cid]
    actual={'company':company['name'],'contact_count':len(c_contacts),'opportunity_amount_total_eur':sum(x['amount_eur'] for x in c_opps),'last_interaction_date':max((x['date'] for x in c_actions),default=None)}
    check(actual==e.get('rollups',{}).get(cid),f"Rollup attendu incorrect pour {cid}: {actual}")
active=[x for x in collections['opportunities'] if x['stage'] not in ('Gagnée','Perdue')]
check(len(active)==e.get('active_pipeline',{}).get('count'),'Comptage pipeline actif incorrect.')
check(sum(x['amount_eur'] for x in active)==e.get('active_pipeline',{}).get('amount_total_eur'),'Montant du pipeline actif incorrect.')
if ref:
    from datetime import date,timedelta
    d0=date.fromisoformat(ref); d1=d0+timedelta(days=7)
    todo=[x for x in collections['actions'] if x['status'] in ('À faire','En cours') and d0<=date.fromisoformat(x['date'])<=d1]
    expected_ids=sorted(x['id'] for x in todo); actual_ids=sorted(e.get('actions_to_do_as_of_reference_date',{}).get('action_ids',[]))
    check(expected_ids==actual_ids,f"Actions à traiter attendues incorrectes : {expected_ids}.")

# XLSX is distributed in the complete local kit; the GitHub text-only source release can be validated without it.
if XLSX_FILE.exists():
    try:
        with zipfile.ZipFile(XLSX_FILE) as z:
            check(z.testzip() is None,'Archive XLSX corrompue.')
            wb=ET.fromstring(z.read('xl/workbook.xml')); ns={'a':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            sheets=[s.attrib.get('name') for s in wb.findall('.//a:sheets/a:sheet',ns)]
            for name in ('Export_initial','Entreprises','Contacts','Opportunites','Actions','Dictionnaire'): check(name in sheets,f"Onglet XLSX manquant : {name}.")
    except Exception as exc: errors.append(f"XLSX illisible: {exc}")

check(d.get('fictional') is True,'Le dataset doit être explicitement fictif.')
check(m.get('security',{}).get('no_secrets_in_github') is True,'La règle d’absence de secrets doit être activée.')
check(m.get('public_access',{}).get('student_github_account_required') is False,'Un compte GitHub ne doit pas être requis pour les étudiants.')
check(m.get('decisions',{}).get('root_page_creation','').startswith('created_by_build_prompt'),'La création de la page racine doit être faite par le prompt.')

if errors:
    print('ÉCHEC DE VALIDATION')
    for err in errors: print('- '+err)
    sys.exit(1)
print('VALIDATION STRUCTURELLE RENFORCÉE RÉUSSIE')
print(f"Bases : {len(dbs)} | Relations : {len(rel)} | Rollups : {len(expected_rollups)} | Vues : {len(views)}")
print(f"Enregistrements : {sum(len(v) for v in collections.values())} | CSV : {len(rows)} lignes | Classeur XLSX : vérifié s'il est présent")
print('Les intégrations réelles Notion MCP, Claude Free, le quota et l’UX sur les comptes étudiants restent à tester.')
