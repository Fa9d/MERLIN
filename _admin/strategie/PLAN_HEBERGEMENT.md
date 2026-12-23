# PLAN D'HEBERGEMENT — IVIA

## 1. Principes directeurs

- Souverainete d'abord : les seances sont des renseignements de sante intimes.
  Chaque flux doit rester au Quebec ou, a defaut, au Canada.
- Cout marginal faible, cout fixe maitrise : l'inference LLM est un cout variable ;
  l'hebergement est un cout fixe.
- Local d'abord, puis VPS, puis GPU : on ne loue pas un GPU tant que le volume ne le justifie pas.

## 2. Couts compares — ailleurs, Canada, Quebec

### 2.1 GPU a l'heure (prix on-demand, decembre 2026)

| Fournisseur | Ancrage | RTX 4090 | A100 80 GB | H100 PCIe |
|---|---:|---:|---:|---:|
| Nebula Block | Montreal | 0,26 $ | 0,89 $ | 1,25 $ |
| Hyperstack | Quebec | — | — | 2,50 $ |
| OVHcloud | Beauharnois, QC | — | — | ~3,35 $ |
| Runpod (Community) | E.-U./UE | — | — | 1,99 $ |
| Vast.ai (mediane) | Marche | — | — | 3,02 $ |
| AWS P5 | E.-U./Canada | — | — | ~4,10 $ |
| Azure Canada | Canada | — | — | ~7,50 $ |

Nebula Block est le moins cher du Canada sur toute la gamme, et il est a Montreal — 100 % souverain.
Entre le moins cher (Nebula Block, 1,25 $) et le plus cher (Azure Canada, 7,50 $),
le meme GPU coute six fois plus cher.

### 2.2 CPU et VPS

| Fournisseur | Ancrage | Offre | Prix |
|---|---:|---|---:|
| Nebula Block | Montreal | 2 vCPU / 8 GB | 0,02 $/h (~14 $/mois) |
| Nebula Block | Montreal | 4 vCPU / 16 GB | 0,04 $/h (~29 $/mois) |
| Evoxt | Montreal | 1 core / 512 MB | des 3,49 $/mois |
| PetroSky (Equinix Quebec) | Quebec | VPS | des 6,99 EUR/mois |
| OVHcloud | Beauharnois | VPS | des ~12 $ CA/mois |

Pour l'application (backend FastAPI, Postgres, nginx), un VPS a 15-30 $/mois au Quebec
suffit pour les premiers mois.
## 3. L'electricite — l'avantage structurel du Quebec

| Juridiction | Prix moyen industriel | Cout marginal |
|---|---:|---:|
| Quebec | 4,4 c/kWh | 12 c/kWh |
| Canada (moyenne affaires) | ~11,6 c US/kWh | — |
| Ontario / Alberta | Marche variable | — |

Un GPU qui consomme 450 W en charge coute ~0,45 kWh par heure.
Au tarif marginal quebecois de 12 c/kWh, cela represente ~0,054 $/h d'electricite —
negligeable devant le prix de location du GPU (0,26 $ a 1,85 $/h).

L'electricite n'est pas le facteur determinant a court terme. Elle le devient a l'echelle
d'un centre de donnees : pour 1 MW de puissance GPU, la facture energetique annuelle est
de l'ordre de 1 M$ au Quebec contre 2-4 M$ dans les juridictions a 25-40 c/kWh.

Le point de vigilance : le Quebec a 700 a 1 000 MW alloues aux grands centres de donnees
et un cout moyen actuel de 4,4 c/kWh, mais le cout marginal est deja a 12 c/kWh.
L'electricite pas chere existe pour les petits volumes, mais elle se rareifie pour les nouveaux gros consommateurs.

## 4. Le cout reel de Whisper large-v3

C'est la metrique qui compte pour IVIA : le cout par heure d'audio transcrite.

| GPU | Prix on-demand | Vitesse (x temps reel) | Cout par heure d'audio |
|---|---:|---:|---:|
| RTX 3060 | 0,047 $/h | ~28x | 0,0017 $ |
| RTX 4070 | 0,094 $/h | ~45x | 0,0021 $ |
| RTX 4090 | 0,317 $/h | ~95x | 0,0033 $ |
| L4 | 0,234 $/h | ~40x | 0,0059 $ |
| T4 | 0,104 $/h | ~18x | 0,0058 $ |
| A100 PCIe | 0,478 $/h | ~110x | 0,0043 $ |
| H100 PCIe | 1,774 $/h | ~170x | 0,0104 $ |

La RTX 3060 est la carte la moins chere par heure d'audio (0,0017 $), mais elle est lente.
La RTX 4090 est le cheval de bataille : 95x le temps reel pour 0,0033 $/h d'audio.
Une heure d'audio coute moins d'un centime.

Le piege : le cout par heure d'audio n'est pas le prix du GPU. C'est (prix GPU a l'heure)
divise par (facteur de temps reel effectif). Un H100 a 1,774 $/h qui tourne a 170x coute
plus cher par heure d'audio qu'une RTX 4090 a 0,317 $/h qui tourne a 95x.
## 5. Strategie d'hebergement par phase

### Phase 1 — Local (aujourd'hui)

- Ou : votre machine de developpement, Docker Compose.
- Cout : 0 $ (electricite incluse dans le loyer).
- Ce que ca valide : le pipeline (orientation, transcription, concepts) fonctionne.
- Limite : pas de service aux clients, pas de conformite Loi 25 sur des donnees reelles.

### Phase 2 — VPS souverain (premiers praticiens)

- Ou : un VPS au Quebec — Evoxt Montreal (des 3,49 $/mois) ou Nebula Block CPU (0,02 $/h, ~14 $/mois).
- Cout fixe : ~15-30 $/mois.
- Transcription : soit sur le VPS (CPU, lent mais gratuit), soit en batch sur un GPU a la demande.

### Phase 3 — GPU a la demande (volume moyen)

- Ou : Nebula Block RTX 4090 a 0,26 $/h, a la demande.
- Cout : 0,003 $ par heure d'audio. Pour 200 heures d'audio par mois : ~0,66 $.
- Le seuil : au-dela de 40-50 heures d'audio par mois, le GPU a la demande devient plus rentable que le CPU.

### Phase 4 — GPU reserve ou propre (volume eleve)

- Ou : Nebula Block en reserve, ou PINQ² (A100 subventionnee, Sherbrooke),
  ou votre propre GPU dans un centre de colocation quebecois.
- Cout : un GPU reserve 24/7 (RTX 4090 a 0,26 $/h x 730 h = ~190 $/mois) devient rentable
  si vous l'utilisez plus de 40 % du temps. A 200 h d'audio/mois sur RTX 4090 (95x),
  vous n'utilisez le GPU que 2,1 heures — soit 0,3 % du mois.
  Le reserve ne se justifie qu'a partir de ~500-800 heures d'audio par mois.

## 6. Projection multi-praticiens

Hypotheses : 1 seance = 1 h d'audio ; 1 praticien actif = ~40 h d'audio/mois ;
transcription = 0,003 $/h audio sur RTX 4090 a la demande ;
cout fixe plateforme = ~30 $/mois.

| Scenario | Praticiens | Heures audio/mois | Cout GPU transcription | Cout fixe | Cout total | Cout/praticien |
|---|---:|---:|---:|---:|---:|---:|
| Faible | 1-3 | 40-120 | 0,12-0,36 $ | 30 $ | ~30 $ | 10-30 $ |
| Moyen | 5-10 | 200-400 | 0,60-1,20 $ | 45 $ | ~46 $ | 4,60-9,20 $ |
| Eleve | 20-40 | 800-1 600 | 2,40-4,80 $ | 90 $ | ~95 $ | 2,40-4,75 $ |

Le cout d'infrastructure par praticien baisse a mesure que la plateforme grandit.
A 20 praticiens, l'infrastructure coute moins de 5 $ par praticien par mois.
Le GPU de transcription est quasi gratuit (moins de 5 $ pour 1 600 heures d'audio).
Le vrai cout, c'est le temps humain (accueil, supervision, developpement), pas la machine.

## 7. Les risques

- Le prix du GPU est volatil. Prevoir une marge de 50 % sur les couts GPU.
- La disponibilite au Quebec est limitee. 95 % de la presence des fournisseurs est au Quebec
  et en Ontario ; les autres provinces n'ont quasiment rien.
- Le cout marginal de l'electricite quebecoise monte. 4,4 c/kWh moyen mais 12 c/kWh marginal.
- Le vrai cout est humain. Le plan d'affaires doit etre honnete : le loyer du fauteuil paie
  le temps, pas les GPU.
- La conformite n'est pas un cout, c'est un avantage. Heberger au Quebec elimine l'EFVP
  pour les transferts.

## 8. En une phrase

Le cout d'infrastructure est negligeable devant le temps humain — c'est la conclusion la plus
importante, et elle doit guider les priorites : le loyer du fauteuil et l'accompagnement sont
les vrais leviers de revenus, pas la transcription.
