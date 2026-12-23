# PRODUCTISATION DES ADD-ONS — IVIA

## 1. L'echelle des statuts

| Statut | Qui paie | Devient |
|---|---|---|
| custom | 1 praticien (devis N2/N3) | beta |
| beta | 2-5 praticiens (prix reduit) | productized |
| productized | Tous ceux qui activent | socle |
| socle | Personne (inclus) | — |

La bascule est un choix admin. Pas de regle automatique.

## 2. Le modele de donnees

Champs ajoutes au registre :
- statut : custom | beta | productized | socle
- pricing_model : gratuit | achat_unique | abonnement | inclus
- adoption : nombre de praticiens qui l'ont active
- demande : nombre qui l'ont demande sans l'avoir
- cree_pour : praticien d'origine (si custom)
- productized_le / socle_le : dates de bascule

## 3. Les seuils de productisation

| Bascule | Seuil |
|---|---:|
| custom -> beta | 3 praticiens demandent la meme chose |
| beta -> productized | 5 praticiens l'activent |
| productized -> socle | 20 praticiens (ou 50 % de la base) |

Le meme developpement rapporte 10x, 20x, 50x.

## 4. La logique commerciale

| Etape | Ce que tu vends | Ce que tu gagnes |
|---|---|---|
| Custom | Dev pour 1 praticien | 1 500-5 000 $ |
| Beta | Le meme, a 3-5 | 3-5x le prix |
| Productized | Add-on au catalogue | 9,90-14,90 $/mois x N |
| Socle | Inclus | Le socle monte en valeur |

Chaque personnalisation vendue enrichit le socle.
Au bout de 2 ans, la profession est structuree dans l'offre.

## 5. Le tracker de demande

Table addon_demande :
- demande_id
- praticien_id
- description
- addon_existant (custom/beta correspondant ?)
- statut : nouvelle | en_evaluation | fusionnee | refusee

Vue admin : "4 praticiens demandent la meme chose -> on peut productiser".

## 6. Ce que ca change dans l'architecture

- Registre : ajouter statut, pricing_model, adoption, demande
- Activation : ajouter prix_applique (fige le prix au moment de l'activation)
- Route admin : PATCH /admin/addons/{id}/statut
- Tracker de demande : table addon_demande + vue admin
- Audit : chaque bascule est journalisee
- Facturation : pricing_model determine le mode Stripe

Le prix_applique est essentiel : si un add-on passe en socle,
les praticiens qui le payaient arretent de payer — sans remboursement retroactif.
