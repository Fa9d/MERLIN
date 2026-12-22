"""Corrige case_004 pour attendre la regle jeunesse."""
import yaml
from pathlib import Path

p = Path("_admin/orientation/cas-triage.yaml")
tests = yaml.safe_load(p.read_text(encoding="utf-8"))

for c in tests["cas_tests"]:
    if c["id"] == "case_004":
        c["regles_attendues"] = ["triage_comportement_jeunesse_qc"]
        c["service_attendu_primaire"] = "svc_psychoeducateur_qc"

p.write_text(yaml.safe_dump(tests, allow_unicode=True, sort_keys=False), encoding="utf-8")
print("case_004 corrige")
