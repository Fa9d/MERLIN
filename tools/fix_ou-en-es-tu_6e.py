"""Corrige la 6e phrase skippee (apostrophe en escape JS \\u2019)."""
from pathlib import Path

p = Path("ivia_site_v2/ou-en-es-tu.html")
txt = p.read_text(encoding="utf-8")

# raw string : \u2019 reste les 6 chars litteraux, pas l'apostrophe
old = r"Chez IVIA, une vraie personne t\u2019écoute — sans diagnostic, sans dossier, sans jugement."
new = r"Chez IVIA, une vraie personne t\u2019écoute — sans diagnostic, sans dossier."

if old in txt:
    txt = txt.replace(old, new)
    p.write_text(txt, encoding="utf-8")
    print("OK - 6e phrase corrigee")
else:
    print("Toujours pas trouve - diagnostic :")
    for i, line in enumerate(txt.splitlines(), 1):
        if "sans jugement" in line:
            print(f"  ligne {i}: {line!r}")
