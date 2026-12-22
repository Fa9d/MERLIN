"""Moteur d'orientation MERLIN — evalue les regles de triage, route vers un service."""
import yaml
from pathlib import Path
from dataclasses import dataclass
from typing import List, Set, Optional

PRIORITES = {"critique": 4, "haute": 3, "moyenne": 2, "basse": 1}

@dataclass
class Resultat:
    regle_id: str
    priorite: str
    service_primaire: Optional[str]
    services_secondaires: List[str]
    services_a_eviter: List[str]
    action_principale: str
    message_court: str
    regles_declenchees: List[str]

class MoteurOrientation:
    def __init__(self, regles_path, services_path):
        self.regles = yaml.safe_load(Path(regles_path).read_text(encoding="utf-8"))
        self.services = yaml.safe_load(Path(services_path).read_text(encoding="utf-8"))
        self._par_service = {s["id"]: s for s in self.services.get("services", [])}
        self._valider()

    def _valider(self):
        ids = set(self._par_service)
        for r in self.regles.get("regles", []):
            any_d = r.get("declencheurs_any") or []
            all_d = r.get("declencheurs_all") or []
            if not any_d and not all_d:
                raise ValueError(f"Regle {r['id']}: aucun declencheur")
            for sid in (r.get("services_cibles") or []) + (r.get("services_a_eviter") or []):
                if sid not in ids:
                    raise ValueError(f"Regle {r['id']}: service inconnu {sid}")

    def _matche(self, regle, signaux: Set[str]) -> bool:
        any_d = set(regle.get("declencheurs_any") or [])
        all_d = set(regle.get("declencheurs_all") or [])
        if any_d and not (any_d & signaux):
            return False
        if all_d and not all_d.issubset(signaux):
            return False
        return True

    def orienter(self, signaux: List[str]) -> Optional[Resultat]:
        s = set(signaux)
        declenchees = [r for r in self.regles.get("regles", []) if self._matche(r, s)]
        if not declenchees:
            return None
        declenchees.sort(key=lambda r: PRIORITES.get(r.get("priorite"), 0), reverse=True)
        top = declenchees[0]
        cibles = top.get("services_cibles") or []
        a_eviter = set()
        for r in declenchees:
            a_eviter.update(r.get("services_a_eviter") or [])
        return Resultat(
            regle_id=top["id"],
            priorite=top.get("priorite", ""),
            service_primaire=cibles[0] if cibles else None,
            services_secondaires=cibles[1:] if len(cibles) > 1 else [],
            services_a_eviter=sorted(a_eviter),
            action_principale=top.get("action_principale", ""),
            message_court=top.get("message_court", ""),
            regles_declenchees=[r["id"] for r in declenchees],
        )
