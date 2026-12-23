# STRUCTURE PRATICIEN — IVIA

## 1. Le modele hybride

| Composante | Prix | Ce qu'elle couvre |
|---|---:|---|
| Socle (abonnement mensuel) | 79 $/mois | Outil en continu : Journal, plateforme, conservation |
| Commission degressive | 10 % -> 5 % -> 2,5 % | Traitement par seance : reservation, transcription, resume, stockage |

Le socle garantit un revenu plancher. La commission remunere le service par seance.

## 2. La commission degressive

| Palier | Seances/mois | Taux | Commission (a 120 $/seance) |
|---|---:|---:|---:|
| Decouverte | 1-10 | 10 % | 12,00 $/seance |
| Croissance | 11-15 | 5 % | 6,00 $/seance |
| Volume | 16+ | 2,5 % | 3,00 $/seance |

Taux moyen a 40 seances/mois : 5,6 %.
Taux effectif (commission + socle) : 7,6 %.
Comparaison marche : Shespace 20 %, Divan bleu 15 %, Headway ~10 %.

## 3. Les trois services rendus par seance

| Service | Cout IVIA | Ce que le praticien recoit |
|---|---:|---|
| Reservation | ~0 $ | Le client reserve sans friction |
| Transcription | 0,003 $/h | La seance est transcrite |
| Resume (compte rendu) | 0,05 $ | Le document structure : SOAP/DAP, evenements, temporalite, relance |
| Stockage + analyse | 0,0015 $ | La seance entre dans l'historique et alimente les patterns |
| Total | 0,055 $ | Trois livrables par seance |

La commission correspond a une repartition reelle des services (art. 34 du Code de deontologie).

## 4. Les deux regimes de praticiens

### 4.1 Praticien independant (non reglemente)

- Encadre par IVIA : charte, formation, assurance responsabilite civile
- Responsabilite partagee
- Contrat de collaboration
- IVIA verifie l'assurance

### 4.2 Praticien d'ordre (psychologue, TS, psychoeducateur...)

- Encadre par son ordre professionnel
- Responsabilite clinique exclusive du praticien
- Contrat de service (acces a l'outil)
- IVIA verifie le permis (tableau de l'ordre) et ne s'immisce pas dans la relation clinique
- Clause contractuelle : responsabilite clinique = praticien ; securite des donnees = plateforme

Lecon de la suspension Clic Sante (juillet 2026) : les plateformes qui melangent
praticiens reglementes et non reglementes sans cadre clair se font rattraper.
IVIA doit avoir deux regimes ecrits, deux contrats, deux assurances.

## 5. La rentabilite

| Poste | Montant (40 seances/mois) |
|---|---:|
| Revenu commission | 225,00 $ |
| Revenu socle | 79,00 $ |
| Revenu total | 304,00 $ |
| Cout outil | 2,20 $ |
| Marge | 301,80 $ (99,3 %) |

Ce que le praticien paie : 304 $ pour 40 seances, soit 7,60 $ par seance
(contre 24 $ chez Shespace, 18 $ chez Divan bleu).

## 6. Les add-ons (voir ARCHITECTURE_PLUGINS.md)

Le socle reste a 79 $ + commission. Les add-ons sont des couches optionnelles :

| Type | Exemple | Prix indicatif |
|---|---|---:|
| Pack de concepts | Distorsions cognitives, EMS, Innovative Moments | 9,90 $/mois |
| Pack de marqueurs | Trajectoire emotionnelle, synchronie dyadique | 14,90 $/mois |
| Pack de templates | SOAP, DAP, BIRP, custom | 4,90 $/mois |
| Pack de sources | Trauma, systemique, TCC | 9,90 $/mois |
| Integration | Cal.com, LiveKit, export EHR | 19,90 $/mois |

Marge sur les add-ons : > 90 %.

## 7. Les questions ouvertes

- Le socle de 79 $ est-il obligatoire ou optionnel ?
- La commission demarre-t-elle a la 1re seance ou apres un seuil ?
- Les add-ons sont-ils factures mensuellement ou annuellement ?
- La marketplace d'add-ons : maintenant ou plus tard ?
