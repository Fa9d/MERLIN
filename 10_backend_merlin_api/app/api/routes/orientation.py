"""Routeur d'orientation MERLIN — endpoint /orientation (monte sous /api/v1)."""
from fastapi import APIRouter
from pydantic import BaseModel
from pathlib import Path
import json
from datetime import datetime, timezone

from app.services.orientation_engine import MoteurOrientation

router = APIRouter(prefix="/orientation", tags=["orientation"])

# YAML dans app/data/orientation/ (copies depuis _admin/orientation)
APP_DIR = Path(__file__).resolve().parents[2]  # .../app
BASE = APP_DIR / "data" / "orientation"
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
