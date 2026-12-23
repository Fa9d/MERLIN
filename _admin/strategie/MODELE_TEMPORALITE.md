# MODELE DE TEMPORALITE — IVIA

## 1. Les trois couches

La temporalite n'est pas une date. C'est un evenement avec son age, son lieu, ses gens, et sa place dans l'ordre du recit.

| Couche | Ce qu'elle porte | Ce qu'elle sert |
|---|---|---|
| A — Evenement | annee, age de la personne, lieu, avec qui | Constitution de l'etre |
| B — Occurrence narrative | seance, position dans la seance, ordre dans le recit, contexte precedent, recurrence | Pourquoi cet evenement apparait maintenant |
| C — Pattern agrege | occurrences, probabilite, source_ids, statut | Les tendances du corpus |

## 2. Couche A — l'evenement

Un evenement a : type, annee, age_personne, lieu (ville/region/pays), avec_qui (roles), statut (declare/infere/valide/refute), source (client/praticien), note.

- annee + age_personne : l'age est calcule a partir de l'annee de naissance, mais stocke comme age dans le corpus (l'annee de naissance reste dans le dossier identifie)
- lieu : normalise (ville -> region -> pays), generalise dans le corpus
- avec_qui : des roles, pas des noms
- statut : declare (dit par le client), infere (hypothese du praticien), valide / refute
## 3. Couche B — l'occurrence narrative

Une occurrence a : evenement_id, seance_id, position_dans_seance, ordre_dans_le_recit, moment_prise_de_parole, contexte_precedent, tonalite, occurrence_numero, premiere_mention.

- ordre_dans_le_recit : l'evenement est le Ne raconte dans cette seance — pas le Ne chronologique
- contexte_precedent : ce qui etait discute juste avant — c'est ce qui permet de comprendre pourquoi il apparait ici
- occurrence_numero : combien de fois l'evenement a ete raconte, et a quelles seances

## 4. Couche C — le pattern agrege

Un pattern a : type (pattern_narratif), description, occurrences, probabilite, source_ids, statut (hypothese), niveau_confiance (faible/moyen/eleve), valide_par.

Seuil d'agregat : pas de pattern publie sur moins de 5 parcours.

## 5. L'analyse « pourquoi ici »

La question : pourquoi cet evenement apparait maintenant plutot qu'a un autre moment ? Elle se traite par comparaison entre l'ordre chronologique et l'ordre narratif.

| Signal | Ce que ca peut dire |
|---|---|
| Evenement raconte tres tot alors qu'il est ancien | Il est fondateur — il structure le recit |
| Evenement raconte tres tard alors qu'il est recent | Il est evite, ou pas encore integre |
| Evenement repete a chaque seance | Saillance — il reste non resolu |
| Evenement jamais mentionne alors qu'il est central | Absence — le non-dit est un signal |
| Evenement qui suit toujours un autre | Association — le recit lie deux choses |

Ce n'est pas un diagnostic — c'est une hypothese de lecture (statut: hypothese), proposee par le praticien et validee ou refutee par le client.
## 6. La reformulation incrementale

A chaque nouvelle seance, on reformule l'ensemble — mais sur un resume cumulatif + la nouvelle entree, pas sur le texte brut de tout l'historique.

| Taille de l'historique | Cout d'une reformulation complete | Cout d'une reformulation incrementale |
|---|---:|---:|
| 10 depots | ~0,02 $ | ~0,016 $ |
| 50 depots | ~0,10 $ | ~0,016 $ |
| 200 depots | ~0,40 $ | ~0,016 $ |

Le resume est mis a jour a chaque seance, et c'est lui qui porte la memoire longue. Le cout reste constant (~0,016 $ par seance), quelle que soit la longueur de l'historique.

## 7. Les garde-fous

| Donnee | Dossier identifie | Corpus |
|---|---|---|
| Annee de naissance | conservee | jamais — remplacee par l'age |
| Age a l'evenement | oui | oui (tranche si besoin) |
| Ville | oui | generalisee (region, pays) |
| Avec qui (noms) | oui | roles seulement |
| Date absolue | oui | annee seule |
| Position narrative | oui | oui (anonymisee) |

Regle de seuil : pas de pattern publie sur moins de 5 parcours.

## 8. Ce que ca change dans les documents

- Doc 3 : ajouter les tables evenement, occurrence_narrative, pattern_narratif — avec la regle de separation des trois couches
- Les 11 concepts : C-TRANSMISSION et C-APPARTENANCE deviennent analysables par la diachronie
- L'analyse LLM : le prompt de temporalite extrait l'evenement, son age, son lieu, ses roles, et sa position dans le recit
