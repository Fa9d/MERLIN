from pathlib import Path

p = Path("_admin/strategie/STRUCTURE_PRATICIEN.md")
p.write_text("""# STRUCTURE PRATICIEN — IVIA

## 1. Le modele reel (celui qui est code)

Le modele praticien d'IVIA est un modele de frais fixes par seance live,
avec 5 seances gratuites par mois et une degression au volume.

| Element | Valeur |
|---|---|
| 5 premieres seances live/mois | Gratuites (0 $) |
| Seance live 30 min | 3 $ |
| Seance live 1 h | 5 $ |
| Degressif | 1-29 payantes : plein · 30-79 : -20 % · 80+ : -40 % |
| Offres client | enr_rappel 35 $ (async) · seance_live 75 $ (live 30 min / 1 h) |

Le praticien ne paie pas de socle mensuel. Il paie des frais fixes par seance,
apres les 5 premieres gratuites du mois.

## 2. Le calcul (platform_fee_cents)

La fonction platform_fee_cents(duration_min, prior_sessions_this_month) dans
billing.py applique :

- prior_sessions_this_month < 5 -> 0 $ (seance gratuite)
- sinon : base = 3 $ (30 min) ou 5 $ (1 h)
- payante_index = prior - 5 + 1 (1-based)
- facteur : >= 80 -> 0.60 ; >= 30 -> 0.80 ; sinon 1.0
- frais = round(base * facteur)

## 3. Le revenu praticien (exemples)

| Seances/mois (1 h) | Payantes | Frais plein | Frais -20 % | Frais -40 % | Total IVIA |
|---:|---:|---:|---:|---:|---:|
| 10 | 5 | 5 x 5 $ = 25 $ | 0 | 0 | 25 $ |
| 40 | 35 | 30 x 5 $ = 150 $ | 5 x 4 $ = 20 $ | 0 | 170 $ |
| 100 | 95 | 30 x 5 $ = 150 $ | 50 x 4 $ = 200 $ | 15 x 3 $ = 45 $ | 395 $ |
| 200 | 195 | 30 x 5 $ = 150 $ | 50 x 4 $ = 200 $ | 115 x 3 $ = 345 $ | 695 $ |

## 4. Les services rendus par seance

| Service | Cout IVIA | Ce que le praticien recoit |
|---|---:|---|
| Reservation | ~0 $ | Le client reserve sans friction |
| Transcription | 0,003 $/h | La seance est transcrite |
| Resume (compte rendu) | 0,05 $ | Le document structure : SOAP/DAP, evenements, temporalite, relance |
| Stockage + analyse | 0,0015 $ | La seance entre dans l'historique et alimente les patterns |
| Total | 0,055 $ | Trois livrables par seance |

Les frais fixes (3 $ / 5 $) correspondent a une repartition reelle des services
(art. 34 du Code de deontologie) — plus surs juridiquement qu'une commission en %.

## 5. Les deux regimes de praticiens

### 5.1 Praticien independant (non reglemente)

- Encadre par IVIA : charte, formation, assurance responsabilite civile
- Responsabilite partagee
- Contrat de collaboration
- IVIA verifie l'assurance

### 5.2 Praticien d'ordre (psychologue, TS, psychoeducateur...)

- Encadre par son ordre professionnel
- Responsabilite clinique exclusive du praticien
- Contrat de service (acces a l'outil)
- IVIA verifie le permis (tableau de l'ordre) et ne s'immisce pas dans la relation clinique
- Clause contractuelle : responsabilite clinique = praticien ; securite des donnees = plateforme

Lecon de la suspension Clic Sante (juillet 2026) : les plateformes qui melangent
praticiens reglementes et non reglementes sans cadre clair se font rattraper.
IVIA doit avoir deux regimes ecrits, deux contrats, deux assurances.

## 6. La ventilation (deja codee)

payment_orders porte deja :
- platform_fee_cents (frais plateforme IVIA)
- practitioner_share_cents (part reversee au praticien)
- practitioner_user_id

billing.py fournit revenue_breakdown() : ttc, ht, taxes, frais_stripe, cout_ia,
part_praticien, marge_ivia.

## 7. Les add-ons (voir ARCHITECTURE_PLUGINS.md)

Le modele par seance reste inchange. Les add-ons sont des couches optionnelles :

| Type | Exemple | Prix indicatif |
|---|---|---:|
| Pack de concepts | Distorsions cognitives, EMS, Innovative Moments | 9,90 $/mois |
| Pack de marqueurs | Trajectoire emotionnelle, synchronie dyadique | 14,90 $/mois |
| Pack de templates | SOAP, DAP, BIRP, custom | 4,90 $/mois |
| Pack de sources | Trauma, systemique, TCC | 9,90 $/mois |
| Integration | Cal.com, LiveKit, export EHR | 19,90 $/mois |

## 8. Les questions ouvertes

- Les offres client (sas 29/39, journal solo, journal+praticien, conservation) ne sont pas encore dans OFFERS — a ajouter.
- Le toggle admin is_offer_payant() permet de rendre une offre gratuite (mode test).
- La taxe : settings.tax_registered (False sous 30 000 $) — basculer quand inscrit.
""", encoding="utf-8")
print("STRUCTURE_PRATICIEN.md reecrit")
