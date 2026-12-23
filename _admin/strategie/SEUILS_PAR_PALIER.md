# SEUILS PAR PALIER — IVIA

## 1. Le cout par seance — le detail

| Poste | Cout | Note |
|---|---:|---|
| Transcription (Whisper local, GPU a la demande) | 0,003 $ | 1 h d'audio, ~95x temps reel |
| Analyse LLM (evenements, temporalite, marqueurs) | 0,050 $ | Le poste le plus lourd |
| Stockage audio (15 jours, 58 Mo) | 0,0015 $ | Detruit apres 15 jours |
| Stockage transcription (60 Ko, long terme) | ~0,0000015 $ | Negligeable |
| Total par seance | ~0,055 $ | |

Le cout est lineaire : 10 seances coutent 0,55 $, 100 seances coutent 5,50 $.
Il n'y a pas d'effet d'echelle cache — chaque seance coute le meme prix.

## 2. Les seuils praticien — par palier

| Palier | Seuil bas | Seuil haut | Taux | Revenu/seance (a 120 $) | Cout/seance | Marge | Cout mensuel max | Stockage audio max (15 j) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Decouverte | 1 | 40 seances | 20 % | 24 $ | 0,055 $ | 99,77 % | 2,20 $ | 2,3 Go |
| Croissance | 41 | 100 seances | 17 % | 20,40 $ | 0,055 $ | 99,73 % | 5,50 $ | 5,8 Go |
| Volume | 101 | 180 seances | 15 % | 18 $ | 0,055 $ | 99,69 % | 9,90 $ | 10,4 Go |
| Plafond | 181 | 240 seances | 12 % | 14,40 $ | 0,055 $ | 99,62 % | 13,20 $ | 13,9 Go |

Le taux baisse quand le volume monte (20 % -> 12 %), mais la marge reste au-dessus de 99 %
dans tous les paliers. Le seuil de 240 seances/mois correspond au plafond de capacite
soutenable (50-60 clients actifs). Au-dela, le praticien sort de la zone de durabilite —
il n'y a pas de palier suivant.

Le stockage : meme a 240 seances/mois, l'audio temporaire (13,9 Go) coute 0,35 $/mois —
negligeable. La transcription longue duree (14,4 Mo/mois) coute 0,0004 $/mois — invisible.
## 3. Les seuils client — par palier

| Palier | Depots inclus | Audio inclus | Stockage inclus | Cout au seuil inclus | Prix | Marge au seuil inclus | Seuil de marge 85 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Journal | 40/mois | 20 x 30 s | 50 Mo | 0,73 $ | 14,90 $ | 95,1 % | 135 depots/mois |
| Journal+ | 100/mois | 50 x 30 s | 100 Mo | 1,73 $ | 29,90 $ | 94,2 % | 274 depots/mois |
| Depassement | au-dela | au-dela | au-dela | 0,0158 $/depot | 3,90 $/10 depots | 95,9 % | — |

Le calcul du seuil de 85 % : pour le Journal a 14,90 $, la marge tombe a 85 % quand le client
atteint 135 depots/mois (cout 2,24 $). Pour Journal+ a 29,90 $, le seuil est a 274 depots/mois
(cout 4,49 $). Au-dela, le client doit passer au palier superieur ou payer le depassement —
mais le service continue.

Le depassement est tres rentable : 0,39 $ par depot pour un cout de 0,0158 $ -> 95,9 % de marge.
C'est le prix a l'usage qui protege la marge quand le client depasse.

## 4. La therapie longue — le scenario cumule

Hypothese : 4 seances/mois, 40 depots/mois (le seuil inclus du Journal).

| Duree | Seances | Depots | Cout cumule | Revenu cumule (Journal 14,90 $) | Marge |
|---|---:|---:|---:|---:|---:|
| 1 an | 48 | 480 | 11,45 $ | 178,80 $ | 93,6 % |
| 2 ans | 96 | 960 | 22,90 $ | 357,60 $ | 93,6 % |
| 3 ans | 144 | 1 440 | 34,34 $ | 536,40 $ | 93,6 % |
| 5 ans | 240 | 2 400 | 57,24 $ | 894,00 $ | 93,6 % |

Le point cle : la marge est constante dans le temps (93,6 %) tant que le client reste dans
les limites. Une therapie longue n'erode pas la marge — parce que le cout mensuel est constant
(0,95 $) et le revenu mensuel est constant (14,90 $). Ce n'est pas la duree qui fait baisser
la marge, c'est le depassement.

Quand la marge baisse vraiment : si le client depasse les 40 depots/mois.
A 100 depots, la marge tombe a 88,7 % ; a 135 depots, elle atteint 85 %.
C'est la — et seulement la — que le seuil est franchi.
## 5. Les regles de depassement — ce qui se passe au-dela

| Situation | Regle | Marge |
|---|---|---:|
| Client depasse 40 depots/mois (Journal) | Passage automatique a Journal+ (29,90 $) ou depassement a 3,90 $/10 depots | 94,2 % (Journal+) ou 95,9 % (depassement) |
| Client depasse 100 depots/mois (Journal+) | Depassement a 3,90 $/10 depots | 95,9 % |
| Praticien depasse 40 seances/mois (Decouverte) | Passage automatique a Croissance (17 %) | 99,73 % |
| Praticien depasse 240 seances/mois (Plafond) | Pas de palier suivant — le praticien est au plafond de capacite | — |

La regle d'or : le service n'est jamais coupe. Si le client depasse, il paie le depassement
ou passe au palier superieur — mais la therapie continue.

## 6. Le principe — « regler vite, ne jamais couper »

Pourquoi « regler vite » : le cout par seance est lineaire (0,055 $), donc une therapie longue
coute plus en total mais pas plus par seance. L'argument economique de la resolution rapide
n'est pas la marge — c'est la capacite : chaque seance d'un client en longue therapie occupe
un creneau que le praticien pourrait donner a un nouveau client. Regler vite libere de la capacite,
et la capacite est ce qui genere du revenu.

Pourquoi « ne jamais couper » : couper un client en longue therapie, c'est :
- Perdre le revenu recurrent (14,90 $/mois x les mois restants) ;
- Perdre la confiance (le client dira « ils m'ont lache ») ;
- Creer un risque (un client en detresse coupe peut se retourner contre la plateforme).

La regle de gestion : un client en longue therapie est toujours plus rentable qu'un client
qu'on coupe — meme a 85 % de marge, meme a 80 %. Le seuil de 85 % est un plancher de sain —
pas un plancher de coupure. En dessous, on ajuste le prix (depassement, palier superieur),
on ne coupe pas.

## 7. En une phrase

Les seuils sont 135 depots/mois (Journal -> 85 % de marge) et 274 depots/mois
(Journal+ -> 85 % de marge) cote client ; 40, 100, 180 et 240 seances/mois cote praticien
(les paliers de taux). La therapie longue ne fait pas baisser la marge tant que le client
reste dans les limites — c'est le depassement qui la fait baisser, et le depassement est
tres rentable (95,9 %). Le principe : on ajuste le prix, on ne coupe jamais.
