"""Routeur d'orientation MERLIN — a monter dans l app FastAPI existante."""
from fastapi import APIRouter
from pydantic import BaseModel
from pathlib import Path
import sys, json
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parent))
from orientation_engine import MoteurOrientation

router = APIRouter(prefix="/api/orientation", tags=["orientation"])

# chemin robuste : relatif a la racine du repo, pas au cwd
ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "_admin" / "orientation"
moteur = MoteurOrientation(BASE / "regles-triage.yaml", BASE / "services-orientation.yaml")
LOG = BASE / "journal_orientations.jsonl"
LOG.parent.mkdir(parents=True, exist_ok=True)

AVERTISSEMENT = ("Ceci est une orientation d'urgence, pas une evaluation clinique. "
                 "En cas de danger immediat, appelez le 911.")

class OrientationRequest(BaseModel):
    signaux: list[str]

@router.post("")
def orientation(req: OrientationRequest):
    res = moteur.orienter(req.signaux)
    if res is None:
        return {"bloque": False, "priorite": None,
                "message": "Aucune orientation automatique. Un praticien vous repondra."}
    bloque = res.priorite == "critique"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({
            "ts": datetime.now(timezone.utc).isoformat(),
            "regle_id": res.regle_id,
            "priorite": res.priorite,
            "bloque": bloque,
        }) + "\n")
    return {
        "bloque": bloque,
        "priorite": res.priorite,
        "regle_id": res.regle_id,
        "action": res.action_principale,
        "service_primaire": res.service_primaire,
        "services_secondaires": res.services_secondaires,
        "services_a_eviter": res.services_a_eviter,
        "message": res.message_court,
        "avertissement": AVERTISSEMENT,
    }
