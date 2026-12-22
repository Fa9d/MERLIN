"""Insere l import et l include_router du routeur d orientation dans main.py."""
from pathlib import Path

p = Path("10_backend_merlin_api/app/main.py")
txt = p.read_text(encoding="utf-8")

if "orientation_router" in txt:
    print("Deja present - rien a faire")
else:
    # 1. ajouter l import apres le dernier import de routeur
    lines = txt.splitlines()
    last_import_idx = None
    for i, line in enumerate(lines):
        if line.startswith("from app.api.routes.") and " import router as " in line:
            last_import_idx = i
    if last_import_idx is None:
        raise SystemExit("Pas trouve d import de routeur - abandon")
    lines.insert(last_import_idx + 1,
                 "from app.api.routes.orientation import router as orientation_router")
    txt = "\n".join(lines)

    # 2. ajouter l include_router apres le dernier app.include_router existant
    lines = txt.splitlines()
    last_include_idx = None
    for i, line in enumerate(lines):
        if "app.include_router(" in line:
            last_include_idx = i
    if last_include_idx is None:
        raise SystemExit("Pas trouve d include_router - abandon")
    lines.insert(last_include_idx + 1,
                 "app.include_router(orientation_router, prefix=settings.api_v1_prefix)")
    txt = "\n".join(lines)

    p.write_text(txt, encoding="utf-8")
    print("OK - import et include_router ajoutes dans main.py")
    print(f"  import a la ligne {last_import_idx + 2}")
    print(f"  include_router a la ligne {last_include_idx + 2}")
