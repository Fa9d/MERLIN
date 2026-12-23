# NOTE D'INVESTISSEMENT — IVIA

## 1. Resume executif

IVIA est une plateforme d'ecoute et d'analyse longitudinale pour l'accompagnement humain,
fondee sur une idee simple : le marche vend des outils pour gerer une pratique ;
IVIA vend un outil pour comprendre une relation.

Trois piliers :
- l'analyse de la relation praticien-client dans la duree
- la temporalite du recit (age, lieu, position narrative des evenements)
- un corpus conceptuel ancre dans les savoirs du Quebec

Ce que nous cherchons : un financement d'amorcage pour couvrir 18 mois de developpement
et de deploiement, avec pour jalon principal 10 praticiens installes et 300 clients actifs.

Le modele economique : des frais fixes par seance live (5 premieres gratuites/mois,
puis 3 $ / 5 $, degressifs au volume), une option Journal cote client (14,90-19,99 $/mois),
et une personnalisation facturee au praticien.
La marge brute du socle est superieure a 95 % ; le point mort infrastructure est atteint
des le premier praticien.

## 2. Le probleme

Le marche quebecois de la sante mentale est en tension :
- la demande a cru 3,4 fois plus vite que la population (2023)
- 40 % des personnes avec depression ou anxiete ont des besoins non combles
- 16 000 patients attendent sur les listes publiques (fevrier 2024)
- une seance privee coute 120-180 $

Les outils existants (Owl Practice, Jane App, Saula Psy, SimplePractice) sont des EHR :
ils gerent la facturation, les notes, les rendez-vous.
Les scribes IA (MH Scribe, Aegis, Upheal) ajoutent des resumes de patterns —
mais aucun ne fait l'analyse de la relation, ni la temporalite narrative,
ni le soutien direct au praticien. Le marche est vide de ce que nous proposons.

## 3. La solution

Trois couches, une plateforme :

| Couche | Ce que ca fait | Ce que ca change |
|---|---|---|
| Le socle praticien | Transcription (Whisper local), orientation (8 regles, 15 services), journal d'audit, salle d'attente | Le praticien gagne du temps et de la conformite (Loi 25) |
| Le Journal client | Depot libre (texte, audio, evenements dates), questionnement guide (1 a 3 questions/semaine), carte de vie | Le client devient co-auteur de son changement |
| L'analyse relationnelle | Marqueurs de discours (diachronie, Innovative Moments), trajectoire emotionnelle, croyances limitantes (distorsions, EMS, axiomes), synchronie dyadique | Ce que personne ne vend : la comprehension de ce qui se joue entre les deux personnes |

Le differenciateur defendable : le corpus conceptuel (11 concepts, 321 sources),
la temporalite a trois couches (evenement, position narrative, pattern agrege),
et le soutien au praticien — trois choses que ni les EHR, ni les scribes IA,
ni les outils de monitoring ne proposent.
## 4. Le marche

TAM / SAM / SOM (a valider avec vos donnees reelles) :

| Niveau | Definition | Estimation indicative |
|---|---|---|
| TAM | Outils d'analyse et d'accompagnement en sante mentale (Quebec + Canada) | a chiffrer |
| SAM | Praticiens quebecois non reglementes + reglementes ouverts a un outil d'analyse | a chiffrer |
| SOM | 10 praticiens en 18 mois, 50 praticiens a 36 mois | objectif |

Le segment d'entree : le praticien « accompagnant » non reglemente (coach, ecoutant, pair aidant) —
parce qu'il n'a pas les contraintes d'un ordre professionnel et qu'il cherche exactement
ce que IVIA offre : un outil pour comprendre sa pratique, pas pour la gerer.

## 5. Le modele d'affaires

| Source de revenu | Qui paie | Prix | Marge brute |
|---|---|---:|---:|
| Frais fixes par seance live | Praticien | 5 gratuites/mois, puis 3 $ (30 min) / 5 $ (1 h), degressif -20 % / -40 % | 99 % |
| Option Journal | Client | 14,90 $/mois (annuel) / 19,99 $/mois (mensuel) | 95-98 % |
| Analyse LLM a l'usage | Praticien | 0,125 $/analyse | 60 % |
| Personnalisation N1 | Praticien | 250 $ (forfait) | variable (temps de dev) |
| Add-ons (9 packs) | Praticien | 9,90-19,90 $/mois | 86-100 % |

Le point cle : le socle + la commission sont la colonne vertebrale —
previsibles, recurrents, ils ne dependent pas du volume de seances.
Le point mort infrastructure est atteint avec un seul praticien.
La marge brute du socle est superieure a 95 % dans tous les scenarios.

## 6. La concurrence

| Concurrent | Ce qu'il fait | Ce qu'il ne fait pas |
|---|---|---|
| Owl Practice / Jane App / Saula Psy | EHR : facturation, notes, rendez-vous | Pas d'analyse de la relation, pas de temporalite narrative |
| MH Scribe / Upheal / Aegis | Notes IA, resumes de patterns, suivi de symptomes | Pas de diachronie, pas de soutien au praticien |
| SNS / TTN / Innowell (recherche) | Monitoring d'echelles (PHQ-9, GAD-7) | Pas de recit, pas de relation |

Notre position : au-dessus du practice management (nous ne concourons pas sur la facturation),
a cote des scribes IA (nous ne vendons pas des notes),
en avance sur le monitoring (nous analysons le recit et la relation, pas seulement les symptomes).
## 6bis. Le positionnement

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

## 7. La traction et les jalons

Ce qui est deja fait :
- Moteur d'orientation valide 8/8 tests (8 regles, 15 services)
- Routeur branche dans le backend FastAPI (/api/v1/orientation)
- 11 fiches de concept (socle du modele d'analyse)
- Manifeste de 321 sources qualifiees
- Frontend d'arrivee (arrivee.html) avec bouton de crise fixe (911/988)

Ce que le financement achete :
- Jalon 1 (6 mois) : 3 praticiens pilotes, 50 clients actifs
- Jalon 2 (12 mois) : 10 praticiens, 300 clients actifs, NRR > 100 %
- Jalon 3 (18 mois) : 25 praticiens, 750 clients actifs, rentabilite operationnelle

## 8. L'equipe

Fondateur-praticien : vous etes a la fois le createur de l'outil et un praticien.
C'est un avantage rare — vous connaissez le probleme de l'interieur,
et vous pouvez valider le produit sur votre propre pratique avant de le vendre.
Le fondateur est le premier utilisateur, ce qui reduit le risque d'adequation produit-marche.

Ce qui manque a l'equipe (a recruter ou a advisory) :
- un responsable conformite / Loi 25 (ou un conseiller juridique)
- un responsable acquisition (le canal de vente aux praticiens)

## 9. La demande de financement

Montant recherche : a preciser — pour 18 mois de runway.

Utilisation des fonds :

| Poste | % | Ce que ca finance |
|---|---:|---|
| Developpement produit | 50 % | Analyse relationnelle, Journal, LLM local |
| Conformite et juridique | 15 % | EFVP, Loi 25, contrats praticiens |
| Acquisition praticiens | 25 % | Canal de vente, contenu, demonstrations |
| Infrastructure | 10 % | VPS Quebec, GPU a la demande, sauvegardes |

Le jalon que ce tour achete : 10 praticiens installes et 300 clients actifs —
le seuil a partir duquel le modele est prouve et le tour suivant (Serie A) devient possible.

## 10. ANNEXE — Couts, main-d'oeuvre et marges

### A. Couts d'infrastructure (par mois)

| Poste | Cout | Source |
|---|---:|---|
| VPS Quebec (application + Postgres + nginx) | 15-30 $ | Nebula Block / Evoxt Montreal |
| GPU a la demande (RTX 4090, 0,26 $/h) | ~0,80 $ (2-3 h/mois) | Nebula Block |
| Stockage long terme (transcriptions) | ~0,50 $ | S3 Montreal (0,025 $/Go-mois) |
| Total infrastructure | ~16-31 $/mois | |

### B. Cout de la main-d'oeuvre de maintenance

| Poste | Hypothese | Cout mensuel |
|---|---|---:|
| Maintenance et developpement (vous) | 20 h/mois x taux horaire | a valoriser |
| Support et onboarding praticien | 5 h/mois x taux horaire | a valoriser |
| Conformite et securite | 4 h/mois x taux horaire | a valoriser |
| Total main-d'oeuvre | 29 h/mois x taux | |

Note cash vs economique : au demarrage, le cout cash est de 0 $ — le fondateur
finance le developpement en temps (non remunere), l'electricite est incluse dans son loyer,
et l'infrastructure reste locale. Le premier cout reel est le VPS (15-30 $/mois), couvert
par le premier praticien (79 $). Le cout economique (1 450 $/mois) est la valeur du temps
du fondateur — il devient un cout reel au moment de l'embauche, autour de 10 praticiens.

Le point critique : si vous valorisez votre temps a 50 $/h,
la main-d'oeuvre de maintenance coute 1 450 $/mois.
C'est ce cout qui determine le vrai point mort — pas l'infrastructure (30 $/mois).
A ~170 $/praticien/mois (40 seances 1 h), il faut environ 9 praticiens pour couvrir la main-d'oeuvre.

### C. Marge globale et par secteur

| Scenario | Revenu/mois | Cout infrastructure | Cout main-d'oeuvre | Marge brute |
|---|---:|---:|---:|---:|
| 3 praticiens | 510 $ | 30 $ | 1 450 $ | -184 % (non rentable) |
| 10 praticiens | 1 700 $ | 46 $ | 1 450 $ | 12 % |
| 25 praticiens | 4 250 $ | 95 $ | 1 450 $ | 64 % |
| 50 praticiens | 8 500 $ | 150 $ | 1 450 $ | 81 % |

La marge brute depasse 75 % a partir de ~45 praticiens.
Le modele est structurellement en marge forte, mais seulement a l'echelle.
C'est pourquoi le financement d'amorcage doit couvrir la periode avant ce seuil.
