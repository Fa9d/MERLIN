"""Corrige l'import du moteur dans l'API (sys.path vers tools/)."""
from pathlib import Path

p = Path("tools/merlin_orientation_api.py")
txt = p.read_text(encoding="utf-8")

if "sys.path.insert" not in txt:
    # ajouter sys.path après les imports standard
    txt = txt.replace(
        "from pathlib import Path\n",
        "from pathlib import Path\nimport sys\n"
    )
    txt = txt.replace(
        "from orientation_engine import MoteurOrientation",
        "sys.path.insert(0, str(Path(__file__).resolve().parent))\nfrom orientation_engine import MoteurOrientation"
    )
    p.write_text(txt, encoding="utf-8")
    print("Import corrige")
else:
    print("Deja corrige")
