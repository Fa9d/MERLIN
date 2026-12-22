"""Test runner du moteur d'orientation MERLIN (version active)."""
import yaml
from pathlib import Path
from orientation_engine import MoteurOrientation

BASE = Path("_admin/orientation")
moteur = MoteurOrientation(BASE / "regles-triage.yaml", BASE / "services-orientation.yaml")
tests = yaml.safe_load((BASE / "cas-triage.yaml").read_text(encoding="utf-8"))

ok = fail = 0
for cas in tests["cas_tests"]:
    attendus = cas.get("regles_attendues") or []
    if not attendus:
        print(f"  FAIL {cas['id']} - aucune regle attendue")
        fail += 1
        continue
    res = moteur.orienter(cas["signaux"])
    if res is None:
        print(f"  FAIL {cas['id']} - aucune regle declenchee")
        fail += 1
        continue
    manquantes = [r for r in attendus if r not in res.regles_declenchees]
    if manquantes:
        print(f"  FAIL {cas['id']} - regles manquantes: {manquantes}")
        fail += 1
        continue
    if res.service_primaire != cas.get("service_attendu_primaire"):
        print(f"  FAIL {cas['id']} - service {res.service_primaire} != {cas.get('service_attendu_primaire')}")
        fail += 1
        continue
    attendus_eviter = set(cas.get("services_a_eviter") or [])
    if not attendus_eviter.issubset(set(res.services_a_eviter)):
        print(f"  FAIL {cas['id']} - a_eviter manquants: {attendus_eviter - set(res.services_a_eviter)}")
        fail += 1
        continue
    print(f"  OK   {cas['id']} -> {res.regle_id} ({res.priorite}) -> {res.service_primaire}")
    ok += 1

print(f"\n{ok} OK, {fail} FAIL")
