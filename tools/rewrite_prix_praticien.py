from pathlib import Path

p = Path("_admin/strategie/PRIX_ET_FORFAITS.md")
lines = p.read_text(encoding="utf-8").splitlines(keepends=True)

start = next(i for i, l in enumerate(lines) if l.startswith("## 1. Cote praticien"))
end = next(i for i, l in enumerate(lines) if l.startswith("## 2. Le sas"))

new = """## 1. Cote praticien — le modele code

| Element | Valeur |
|---|---|
| 5 premieres seances live/mois | Gratuites |
| Seance live 30 min | 3 $ |
| Seance live 1 h | 5 $ |
| Degressif | 1-29 payantes : plein · 30-79 : -20 % · 80+ : -40 % |

Le praticien paie des frais fixes par seance, apres les 5 premieres gratuites.
Pas de socle mensuel. Voir STRUCTURE_PRATICIEN.md pour le detail du calcul.

"""

lines = lines[:start] + [new] + lines[end:]
p.write_text("".join(lines), encoding="utf-8")
print("PRIX_ET_FORFAITS.md — section praticien remplacee")
