from pathlib import Path

p = Path("_admin/strategie/NOTE_INVESTISSEUR.md")
txt = p.read_text(encoding="utf-8")

old = "La marge brute du socle est superieure a 95 % ; le point mort infrastructure est atteint"
new = "La marge brute est superieure a 95 % ; le point mort infrastructure est atteint"

if old in txt:
    txt = txt.replace(old, new, 1)
    p.write_text(txt, encoding="utf-8")
    print("OK - ligne 20 corrigee")
else:
    print("SKIP - deja corrigee ou texte different")
