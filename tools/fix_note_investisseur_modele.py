from pathlib import Path
import re

p = Path("_admin/strategie/NOTE_INVESTISSEUR.md")
txt = p.read_text(encoding="utf-8")
changes = 0

# 1. Section 1 — resume executif
old1 = "Le modele economique : un socle praticien (79 $/mois) + une commission degressive\n(10 % -> 5 % -> 2,5 %), une option Journal cote client (14,90-19,99 $/mois),\net une personnalisation facturee au praticien."
new1 = "Le modele economique : des frais fixes par seance live (5 premieres gratuites/mois,\npuis 3 $ / 5 $, degressifs au volume), une option Journal cote client (14,90-19,99 $/mois),\net une personnalisation facturee au praticien."
if old1 in txt:
    txt = txt.replace(old1, new1, 1); changes += 1
else:
    # fallback regex
    txt2 = re.sub(r"Le modele economique :.*?personnalisation facturee au praticien\.",
                  new1, txt, count=1, flags=re.DOTALL)
    if txt2 != txt: txt = txt2; changes += 1

# 2. Section 5 — table modele d'affaires
old2 = "| Socle praticien | Praticien | 79 $/mois | 99 % |\n| Commission degressive | Praticien | 10/5/2,5 % (5,6 % moyen) | 99 % |"
new2 = "| Frais fixes par seance live | Praticien | 5 gratuites/mois, puis 3 $ (30 min) / 5 $ (1 h), degressif -20 % / -40 % | 99 % |"
if old2 in txt:
    txt = txt.replace(old2, new2, 1); changes += 1

# 3. Annexe B — point mort main d'oeuvre
old3 = "A 79 $ + commission, il faut environ 10 praticiens pour couvrir la main-d'oeuvre."
new3 = "A ~170 $/praticien/mois (40 seances 1 h), il faut environ 9 praticiens pour couvrir la main-d'oeuvre."
if old3 in txt:
    txt = txt.replace(old3, new3, 1); changes += 1

# 4. Annexe C — marge globale (nombres bases sur 150 $/praticien)
old4 = """| 3 praticiens | 450 $ | 30 $ | 1 450 $ | -229 % (non rentable) |
| 10 praticiens | 1 500 $ | 46 $ | 1 450 $ | 0 % (point mort) |
| 25 praticiens | 3 750 $ | 95 $ | 1 450 $ | 59 % |
| 50 praticiens | 7 500 $ | 150 $ | 1 450 $ | 79 % |"""
new4 = """| 3 praticiens | 510 $ | 30 $ | 1 450 $ | -184 % (non rentable) |
| 10 praticiens | 1 700 $ | 46 $ | 1 450 $ | 12 % |
| 25 praticiens | 4 250 $ | 95 $ | 1 450 $ | 64 % |
| 50 praticiens | 8 500 $ | 150 $ | 1 450 $ | 81 % |"""
if old4 in txt:
    txt = txt.replace(old4, new4, 1); changes += 1

p.write_text(txt, encoding="utf-8")
print(f"{changes} blocs corriges dans NOTE_INVESTISSEUR.md")
