# PRIX ET FORFAITS — IVIA

## 0. Terminologie

- Jour — remplace « credit ». L'unite de duree achetee.
- Prolongation — remplace « achat de credits ».
- Conservation — remplace « credits de conservation ».
- Depot — un acte d'ecriture ou d'enregistrement dans le Journal (texte, audio, evenement date).

## 1. Cote praticien — le modele code

| Element | Valeur |
|---|---|
| 5 premieres seances live/mois | Gratuites |
| Seance live 30 min | 3 $ |
| Seance live 1 h | 5 $ |
| Degressif | 1-29 payantes : plein · 30-79 : -20 % · 80+ : -40 % |

Le praticien paie des frais fixes par seance, apres les 5 premieres gratuites.
Pas de socle mensuel. Voir STRUCTURE_PRATICIEN.md pour le detail du calcul.

## 2. Le sas d'entree — la premiere seance

| Formule | Ce que le client paie | Prix |
|---|---|---:|
| Premiere seance seule | Audit (compte rendu) OU seance expresse 15 min | 29 $ |
| Premiere seance + Journal 30 jours | La seance + 30 jours de Journal | 39 $ |

Deux formats, un seul prix. Le client choisit le format, pas le prix.
Le Journal s'ouvre immediatement apres la premiere seance.

## 3. Journal Solo — par jours

| Forfait | Duree | Depots inclus | Prix | Cout | Marge |
|---|---:|---:|---:|---:|---:|
| Journal 30 jours | 30 jours | 30 | 3,90 $ | 0,58 $ | 85,2 % |
| Journal 60 jours | 60 jours | 60 | 7,50 $ | 1,05 $ | 86,0 % |
| Journal 90 jours | 90 jours | 90 | 10,50 $ | 1,52 $ | 85,5 % |

Prix par jour decroissant : 0,130 $ -> 0,125 $ -> 0,117 $.
Plancher « cout x 5 » (80 %) : 2,90 $ / 5,50 $ / 7,90 $.

## 4. Journal avec praticien

| Forfait | Prix | Marge |
|---|---:|---:|
| Journal (annuel) | 14,90 $/mois | 95,1 % |
| Journal (mensuel) | 19,99 $/mois | 96,3 % |
| Journal+ (100 depots) | 29,90 $/mois | 94,2 % |

Inclut : validation par le praticien, chat, rendez-vous, seances (payees a part).

## 5. Conservation de l'historique

| Palier | Duree de conservation | Prix mensuel | Cout | Marge |
|---|---:|---:|---:|---:|
| Conservation 12 mois | 12 mois | 3,90 $ | ~0,20 $ | 94,9 % |
| Conservation incrementee | plus de donnees | 4,25 $ | ~0,25 $ | 94,1 % |

La premiere annee est incluse dans le sas. La conservation se facture apres.
Si le client arrete le Journal mais garde la Conservation : acces en lecture seule.
Si le client arrete la Conservation : donnees gelees 90 jours, puis suppression avec rappel.

## 6. Prolongations

| Situation | Achat | Prix | Bonus | Marge |
|---|---|---:|---|---:|
| Journal Solo plafonne | +10 jours | 1,90 $ | +1 jour offert | ~90 % |
| Journal praticien plafonne | +10 depots | 3,90 $ | +1 depot offert | 95,9 % |
| Conservation — 12 mois | +12 mois | 29 $ (unique) | — | 91,7 % |
| Conservation — 36 mois | +36 mois | 69 $ (unique) | — | 89,6 % |

Prolongation basee sur le prix mensuel, arrondie a un prix attractif, avec prime de +10 %.

## 7. Regles transversales

1. La premiere annee de conservation est incluse dans le sas.
2. Le service n'est jamais coupe — on prolonge ou on passe au palier superieur.
3. Marge plancher : 85 %.
4. Prix affiche : complet, stable, intelligible (art. 93.2, par analogie).
5. La validation humaine est le travail du praticien — pas un cout plateforme.
6. L'historique ne coute rien : stockage negligeable, analyse incrementale.

## 8. Recapitulatif des marges

| Offre | Marge |
|---|---:|
| Praticien Decouverte | 99,0 % |
| Praticien Croissance | 98,7 % |
| Praticien Volume | 98,0 % |
| Sas — seance seule | 99,7 % |
| Sas — seance + Journal | 98,3 % |
| Journal Solo 30/60/90 jours | 85,2 / 86,0 / 85,5 % |
| Journal (annuel) | 95,1 % |
| Journal (mensuel) | 96,3 % |
| Conservation 12 mois | 94,9 % |
| Conservation incrementee | 94,1 % |
| Prolongation Journal Solo | ~90 % |
| Prolongation Journal praticien | 95,9 % |
| Prolongation Conservation | 89,6-91,7 % |

## 9. Ce qui reste ouvert

- Prix de la premiere seance : 29 $ / 39 $ — a confirmer
- Delai de l'audit : 24 h, 48 h ou 72 h
- Praticien de la premiere seance : vous ou un praticien designe ? Quelle part lui revient ?
- Journal apres 30 jours : continuation automatique ou reabonnement ?
- Format pre-selectionne : compte rendu ou seance expresse ?
- Journal+ a 29,90 $ : maintenant ou plus tard ?
- Livre annuel : inclus ou premium a 9,90 $ ?
