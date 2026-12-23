from pathlib import Path
import re
p = Path("10_backend_merlin_api/app/main.py")
txt = p.read_text(encoding="utf-8")

if "localhost:8080" in txt:
    print("localhost:8080 deja autorise")
else:
    # trouver allow_origins=[...] et ajouter localhost:8080
    m = re.search(r'allow_origins\s*=\s*\[([^\]]*)\]', txt)
    if not m:
        print("Pas de allow_origins trouve - a faire manuellement")
    else:
        inner = m.group(1).strip()
        new_inner = inner + ', "http://localhost:8080"' if inner else '"http://localhost:8080"'
        txt = txt[:m.start(1)] + new_inner + txt[m.end(1):]
        p.write_text(txt, encoding="utf-8")
        print("OK - localhost:8080 ajoute a allow_origins")
