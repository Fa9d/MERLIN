# PARTITION SOCLE / ADD-ONS — IVIA

## 1. L'inventaire (etat reel)

| Element | Etat |
|---|---|
| 11 concepts (JSON) | code |
| 321 sources (manifeste) | code |
| 8 regles + 15 services (YAML) | code, teste 8/8 |
| Moteur + routeur orientation | code |
| Bouton crise | code |
| Page de prix | code (non branchee) |
| Vues client/praticien/admin | HTML existe (non connectees) |
| Routes backend (payments, entitlements...) | existent |
| Migrations (payment_orders, entitlements) | existent |
| Temporalite 3 couches | concu, documente |
| Journal (3 espaces) | concu |
| Marqueurs (distorsions, EMS, IM...) | concu |
| Whisper local | a construire |

Le constat : les briques existent presque toutes, mais elles ne se parlent pas encore.
Le chantier n'est pas « developper des vues », mais cabler les dependances.
## 2. SOCLE (79 $/mois + commission)

Ce que tous les praticiens ont, inclus dans le socle :

- Reservation
- Transcription (Whisper local)
- Resume standard (SOAP/DAP)
- Journal (depot libre + questionnement guide)
- Temporalite 3 couches
- Stockage + conservation (base)
- Journal d'audit + Loi 25
- Orientation (8 regles, 15 services) — gratuit, bien public
- Bouton crise — gratuit, toujours
- Les 11 concepts fondateurs

## 3. ADD-ONS (prix separes)

| # | Add-on | Contenu | Prix | Etat |
|---|---|---|---:|---|
| 1 | Distorsions cognitives | 15 categories (Crisp) | 9,90 $/mois | concu |
| 2 | Schemas EMS | 18 schemas (Young) | 9,90 $/mois | concu |
| 3 | Innovative Moments | Moments ou le recit se fissure | 9,90 $/mois | concu |
| 4 | Trajectoire emotionnelle | Courbe par seance, Plutchik | 14,90 $/mois | concu |
| 5 | Synchronie dyadique | Concordance praticien-client | 14,90 $/mois | a construire |
| 6 | Limiting Axioms | Axiomes limitants (CCR) | 9,90 $/mois | concu |
| 7 | Templates custom | SOAP, DAP, BIRP, propre | 4,90 $/mois | concu |
| 8 | Sources thematiques | Trauma, systemique, TCC | 9,90 $/mois | concu |
| 9 | Integrations | Cal.com, LiveKit, export EHR | 19,90 $/mois | concu |

Cote client (hors socle praticien) :
- Journal Solo : 3,90 $ / 30 jours
- Conservation : 3,90 $/mois (annee 2), 4,90 $/mois (annee 3)
- Sas d'entree : 29 $ / 39 $
## 4. Revenu potentiel (praticien a 40 seances/mois)

| Poste | Montant/mois |
|---|---:|
| Socle | 79,00 $ |
| 9 add-ons (tous actives) | 103,30 $ |
| Commission (5,6 % moyen) | 225,00 $ |
| Total IVIA | 407,30 $ |
| Cout outil | 2,20 $ |
| Marge | 405,10 $ (99,5 %) |

Socle seul : 304 $. Avec tous les add-ons : 407 $ (1,34x).
Chaque add-on active est presque 100 % de marge (cout LLM 0,02-0,05 $/seance).

## 5. Principe architectural

- Un add-on = une entree du registre
- Un contrat par type (concepts, markers, templates, sources, integrations)
- Activation par praticien (plugin_activation)
- Versioning semantique
- Compatibilite socle declaree

Le socle ne change pas quand on ajoute un add-on.
Chaque add-on est un fichier + un contrat + une activation — pas une reecriture.

## 6. Ce que la partition revele

Ce qui est deja dans le socle : les 11 concepts, le corpus, l'orientation, le bouton crise, la page de prix — c'est l'identite d'IVIA, ca ne se vend pas a part.

Ce qui est add-on : les lentilles d'analyse supplementaires (distorsions, EMS, IM, trajectoire emotionnelle, synchronie, axiomes) et les integrations. Ce sont des couches sur le socle — pas des produits separes.

Le point cle : tous les add-ons sont a l'etat « concu » — pas encore codes.
La plomberie (registre + contrat + activation) doit etre posee avant de vendre le premier add-on.
