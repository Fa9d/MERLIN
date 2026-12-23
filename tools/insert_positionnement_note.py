from pathlib import Path

p = Path("_admin/strategie/NOTE_INVESTISSEUR.md")
txt = p.read_text(encoding="utf-8")

# 1. Section positionnement avant "## 7. La traction et les jalons"
if "6bis. Le positionnement" not in txt:
    anchor = "## 7. La traction et les jalons"
    section = """## 6bis. Le positionnement

a16z (mai 2026) distingue la Yellow Brick Road (problemes horizontaux ou la capacite brute du modele suffit) du reste d'Oz (problemes verticaux, complexes, ou la valeur vient de l'echafaudage autour du modele).

IVIA est dans le reste d'Oz, pas sur la Yellow Brick Road :
- Le probleme est vertical : accompagner une relation dans la duree, au Quebec, sous Loi 25.
- La valeur ne vient pas d'un meilleur modele — elle vient du corpus, de la temporalite, du Journal, de la relation.
- Le praticien ne branche pas IVIA sur son travail : il travaille DANS IVIA.

Le test decisif (a16z) : construis-tu un systeme que le client utilise pour faire son travail, ou un outil qui s'ajoute a un systeme qu'il a deja ? IVIA est un systeme.

Quatre fosses (moats) :

| Fasse | Ce que ca donne pour IVIA |
|---|---|
| Data flywheel | 321 sources, 11 concepts, temporalite 3 couches, marqueurs, Journal |
| Flexibilite multi-modeles | Whisper, Claude, GPT, local — sans reecriture |
| Cout par routage | Analyse simple != analyse profonde |
| Gouvernance | Loi 25, hebergement Quebec, deux regimes |

Preuve : Harvey, 15,6 G$ sans avoir construit un modele (400 M$ ARR, 80 % des Am Law 100). Le modele n'est pas le differenciateur, le workflow l'est.

MCP : un canal, pas un produit. Un serveur MCP IVIA rend le produit trouvable — mais la valeur reste dans le corpus et le workflow.

Infrastructure souveraine : Nebula Block (Montreal, 0,26 $/h, pas de Cloud Act), PINQ² (Sherbrooke), TELUS AI Factory (Rimouski). Le Quebec presente sa vision de souverainete numerique en fevrier 2026.

Phrase pour les investisseurs : les labs americains construiront le modele ; IVIA construira le systeme de travail vertical — avec la donnee, le workflow et la conformite souveraine que les labs ne peuvent pas offrir au Quebec.

Voir POSITIONNEMENT_ET_SOUVERAINETE.md pour le detail.

"""
    if anchor not in txt:
        raise SystemExit("Ancre '## 7. La traction' non trouvee")
    txt = txt.replace(anchor, section + anchor, 1)
    print("OK - section positionnement inseree")
else:
    print("SKIP - positionnement deja present")

# 2. Note cash vs economique avant le point critique
if "cout cash est de 0" not in txt:
    anchor2 = "Le point critique : si vous valorisez votre temps a 50 $/h,"
    note = """Note cash vs economique : au demarrage, le cout cash est de 0 $ — le fondateur
finance le developpement en temps (non remunere), l'electricite est incluse dans son loyer,
et l'infrastructure reste locale. Le premier cout reel est le VPS (15-30 $/mois), couvert
par le premier praticien (79 $). Le cout economique (1 450 $/mois) est la valeur du temps
du fondateur — il devient un cout reel au moment de l'embauche, autour de 10 praticiens.

"""
    if anchor2 not in txt:
        print("SKIP - ancre main-d'oeuvre non trouvee")
    else:
        txt = txt.replace(anchor2, note + anchor2, 1)
        print("OK - note cash vs economique ajoutee")
else:
    print("SKIP - note cash deja presente")

p.write_text(txt, encoding="utf-8")
print("Fichier mis a jour")
