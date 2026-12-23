from pathlib import Path

p = Path("_admin/strategie/SEUILS_PAR_PALIER.md")
lines = p.read_text(encoding="utf-8").splitlines(keepends=True)

start = next(i for i, l in enumerate(lines) if l.startswith("## 2. Les seuils praticien"))
end = next(i for i, l in enumerate(lines) if l.startswith("## 3. Les seuils client"))

new = """## 2. Les seuils praticien — le modele code

Le modele est celui de billing.py : 5 premieres seances live/mois gratuites,
puis frais fixes par seance, degressifs au volume.

| Seances/mois (1 h) | Payantes | Frais plein (30) | Frais -20 % | Frais -40 % | Total IVIA | Cout outil (0,055 $/seance) | Marge |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 5 | 25 $ | 0 | 0 | 25 $ | 0,55 $ | 97,8 % |
| 40 | 35 | 150 $ | 20 $ | 0 | 170 $ | 2,20 $ | 98,7 % |
| 100 | 95 | 150 $ | 200 $ | 45 $ | 395 $ | 5,50 $ | 98,6 % |
| 200 | 195 | 150 $ | 200 $ | 345 $ | 695 $ | 11,00 $ | 98,4 % |

Le seuil de 5 seances gratuites est le meme pour tous les praticiens.
La degression commence a la 30e seance payante (-20 %) et a la 80e (-40 %).
La marge reste au-dessus de 97 % dans tous les cas — le cout outil est de 0,055 $/seance.

Le plafond de capacite soutenable (50-60 clients actifs, ~200-240 seances/mois)
reste la limite naturelle — au-dela, le praticien sort de la zone de durabilite.

Le stockage : meme a 240 seances/mois, l'audio temporaire (13,9 Go) coute 0,35 $/mois —
negligeable. La transcription longue duree (14,4 Mo/mois) coute 0,0004 $/mois.

"""

lines = lines[:start] + [new] + lines[end:]
p.write_text("".join(lines), encoding="utf-8")
print("SEUILS_PAR_PALIER.md — section praticien remplacee")
