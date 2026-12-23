# ARCHITECTURE DES ADD-ONS — IVIA

## 1. Le principe

Un add-on est une entree du registre + un contrat respecte.
Le socle ne change pas quand on ajoute un add-on.

## 2. Le registre

Fichier : _admin/addons/registry.json

Chaque add-on a :
- id
- type : concepts | markers | templates | sources | integrations
- version (semantique)
- socle_compatible (ex. >=1.0)
- statut : custom | beta | productized | socle
- pricing_model : gratuit | achat_unique | abonnement | inclus
- prix : { mensuel, annuel }
- description
- contrat : le nom du contrat attendu
- adoption : nombre de praticiens qui l'ont active
- demande : nombre qui l'ont demande sans l'avoir
- cree_pour : praticien d'origine (si custom)
- productized_le / socle_le : dates de bascule

## 3. Les contrats par type

- concepts : chaque concept respecte le schema des 11 fiches (id, definition, statut, sources_corpus, garde_fous)
- markers : marker_id, prompt, schema_sortie, cout_llm
- templates : schema_report (YAML declaratif)
- sources : source_ids[] pointant vers le manifeste
- integrations : endpoint, auth, events
## 4. L'activation par praticien

Table : plugin_activation
- praticien_id
- addon_id
- version
- active_le
- facture_le
- prix_applique (fige le prix au moment de l'activation)

A l'execution, le moteur verifie quels add-ons sont actifs pour ce praticien.
Un add-on desactive ne s'execute pas, ne coute rien, ne pollue pas les resultats.

Le prix_applique est essentiel : si un add-on passe en socle, les praticiens qui le payaient arretent de payer — sans remboursement retroactif.

## 5. Le versioning

- Chaque add-on a une version semantique
- Le socle verifie la compatibilite (socle_compatible)
- Une mise a jour d'add-on ne casse pas les activations existantes
- Le praticien peut rester sur une version anterieure pendant 6 mois

## 6. La rentabilite

| Type | Prix/mois | Cout LLM/seance | Cout a 40 seances | Marge |
|---|---:|---:|---:|---:|
| Pack de concepts | 9,90 $ | 0,02 $ | 0,80 $ | 91,9 % |
| Pack de marqueurs | 14,90 $ | 0,05 $ | 2,00 $ | 86,6 % |
| Pack de templates | 4,90 $ | 0 | 0 | 100 % |
| Pack de sources | 9,90 $ | 0 | 0 | 100 % |
| Integration | 19,90 $ | 0 | 0 | 100 % |
## 7. Le sequencement

| Phase | Ce qu'on fait |
|---|---|
| P2 (plomberie) | Registre + contrats + activation par praticien |
| P3 (premiere preuve) | 2-3 add-ons : distorsions cognitives, Innovative Moments, template custom |
| P4 (marketplace) | Un praticien peut proposer un add-on construit par lui |

## 8. La regle d'or

La plomberie des add-ons (P2) doit etre posee avant de vendre le premier add-on.
Sinon, on vend un add-on qui n'est pas activable — et il faut tout refaire.

## 9. Le lien avec la productisation

Voir PRODUCTISATION_ADDONS.md :
- custom -> beta -> productized -> socle
- seuils : 3 / 5 / 20 praticiens
- le prix_applique protege les praticiens en cours
