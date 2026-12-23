"""Aligne ou-en-es-tu.html sur la charte de contenu."""
from pathlib import Path

p = Path("ivia_site_v2/ou-en-es-tu.html")
txt = p.read_text(encoding="utf-8")

def rep(old, new):
    """Remplace en tolérant apostrophe droite ou courbe."""
    global txt
    for o in {old, old.replace("'", "\u2019"), old.replace("\u2019", "'")}:
        if o in txt:
            txt = txt.replace(o, new)
            print(f"OK   {old[:60]}")
            return
    print(f"SKIP {old[:60]}")

rep('<p class="text-xs font-semibold uppercase tracking-widest text-sage mb-4">Un moment pour toi</p>',
    '<p class="text-xs font-semibold uppercase tracking-widest text-sage mb-4">Où en es-tu ?</p>')

rep("Quelques questions douces, dans tes mots à toi, pour trouver la porte qui te convient chez IVIA. Sans score, sans étiquette.",
    "Quelques questions, dans tes mots. Pour trouver la porte qui te convient chez IVIA. Sans score, sans étiquette.")

rep("Quelques questions douces, dans tes mots à toi. Pas de score, pas d'étiquette,",
    "Quelques questions, dans tes mots. Pas de score, pas d'étiquette,")

rep("Prendre rendez-vous",
    "Réserver une première écoute")

rep("Et quand la tempête sera passée, la porte d'IVIA restera ouverte. Sans jugement.",
    "Et quand la tempête sera passée, la porte d'IVIA restera ouverte.")

rep("Chez IVIA, une vraie personne t'écoute — sans diagnostic, sans dossier, sans jugement.",
    "Chez IVIA, une vraie personne t'écoute — sans diagnostic, sans dossier.")

p.write_text(txt, encoding="utf-8")
print("\n— fin —")
