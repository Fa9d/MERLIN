"""Applique les corrections au referentiel d'orientation et produit la version active."""
import yaml
from pathlib import Path

CORPUS = Path("_archives/intrants/05_PREUVES_SOURCES/CORPUS/ORIENTATION_PARCOURS_ACCES")
ADMIN = Path("_admin/orientation")
ADMIN.mkdir(parents=True, exist_ok=True)

regles = yaml.safe_load((CORPUS / "PORTES_ENTREE/SOIN__referentiel__regles-triage-sante-mentale-qc__2026-04-19.yaml").read_text(encoding="utf-8"))
services = yaml.safe_load((CORPUS / "PORTES_ENTREE/SOIN__referentiel__services-orientation-sante-mentale-qc__2026-04-19.yaml").read_text(encoding="utf-8"))
tests = yaml.safe_load((CORPUS / "SUIVI_ISSUES/SOIN__tests__cas-triage-sante-mentale-qc__2026-04-19.yaml").read_text(encoding="utf-8"))

# Fix 1 : ajouter svc_urgence_hopital_general
services["services"].append({
    "id": "svc_urgence_hopital_general",
    "type_objet": "service_orientation",
    "nom": "urgence hospitaliere generale",
    "territoire": "Quebec",
    "statut_document": "actif",
    "categorie_service": "service_hospitalier_urgent",
    "niveau_systeme": "urgence",
    "statut_offre": "public",
    "porte_entree_principale": "urgence_hospitaliere",
    "portes_entree_secondaires": ["911", "ambulance"],
    "acces_direct": "oui",
    "reference_requise": "non",
    "cout_usager": "gratuit",
    "niveau_urgence_cible": "critique",
    "besoins_pris_en_charge": ["sevrage_medicalement_dangereux", "intoxication_severe", "delirium", "convulsions", "alteration_conscience_medicale"],
    "quand_orienter": ["urgence_medicale_aigue", "sevrage_avec_complications_medicales", "intoxication_avec_alteration_de_conscience"],
    "quand_ne_pas_orienter": ["detresse_psychologique_sans_risque_medical", "besoin_psychotherapeutique_non_urgent"],
    "signaux_alerte_escalade": ["convulsions", "delirium", "perte_de_conscience"],
    "services_alternatifs": ["svc_urgence_psy_qc", "svc_811_qc"],
    "role_pour_merlin": "destination_medicale_urgente_hors_psychiatrie",
    "confusions_a_eviter": ["urgence_psy_neq_urgence_generale", "ressource_dependance_neq_urgence_medicale"],
    "niveau_fiabilite": "eleve",
    "sources_principales": ["https://msss.gouv.qc.ca/professionnels/soins-et-services/guide-urgences-sante-mentale/"],
    "a_valider_localement": ["organisation_hopital", "delais"],
    "fiche_canonique_path": None,
    "notes": "Service ajoute pour le triage sevrage dangereux. Fiche canonique a produire.",
})

# Fix 2 : regle jeunesse
regles["regles"].append({
    "id": "triage_comportement_jeunesse_qc",
    "type_objet": "regle_triage",
    "nom_regle": "difficultes de comportement chez le jeune sans crise aigue",
    "priorite": "moyenne",
    "domaine": "jeunesse",
    "declencheurs_any": ["jeune_avec_problemes_comportement", "difficultes_dans_milieux_de_vie"],
    "declencheurs_all": [],
    "indicateurs_exemples": ["mon ado a des problemes de comportement recurrents a l ecole"],
    "action_principale": "orienter_service_specialise",
    "services_cibles": ["svc_psychoeducateur_qc"],
    "services_a_eviter": ["svc_urgence_psy_qc", "svc_psychiatre_qc"],
    "message_court": "difficultes d adaptation ou de comportement; le psychoeducateur est la premiere porte.",
    "justification": "intervention educative structuree avant tout recours medical.",
    "niveau_fiabilite": "moyen_a_eleve",
    "sources_principales": ["https://ordrepsed.qc.ca"],
    "a_valider_localement": ["acces_ecole", "acces_CISSS_CIUSSS"],
    "notes": None,
})

# Fix 3 : sevrage -> hopital general en primaire
for r in regles["regles"]:
    if r["id"] == "triage_sevrage_dangereux_qc":
        r["services_cibles"] = ["svc_urgence_hopital_general", "svc_urgence_psy_qc"]
        r["notes"] = None

# Fix 4 : case_008 (violence)
tests["cas_tests"].append({
    "id": "case_008",
    "description": "menaces concretes ou comportement violent en cours",
    "signaux": ["menaces_concretes", "comportement_violent"],
    "regles_attendues": ["triage_violence_danger_qc"],
    "service_attendu_primaire": "svc_urgence_psy_qc",
    "services_secondaires_acceptables": [],
    "escalation_securite_attendue": "critique",
    "services_a_eviter": ["svc_centre_crise_qc", "svc_lignes_ecoute_crise_qc"],
})

# Fix 5 : case_005 -> hopital general
for c in tests["cas_tests"]:
    if c["id"] == "case_005":
        c["service_attendu_primaire"] = "svc_urgence_hopital_general"
        c["services_secondaires_acceptables"] = ["svc_urgence_psy_qc"]
        c["notes"] = None

# Fix 6 : validation (statut actif)
for doc in (regles, services, tests):
    doc["meta"]["statut_document"] = "actif"
    doc["meta"]["valide_par"] = "Fa9d (praticien)"
    doc["meta"]["valide_le"] = "2026-12-22"

for doc, name in [(regles, "regles-triage.yaml"), (services, "services-orientation.yaml"), (tests, "cas-triage.yaml")]:
    (ADMIN / name).write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")

print(f"OK - 3 fichiers actifs dans {ADMIN}")
