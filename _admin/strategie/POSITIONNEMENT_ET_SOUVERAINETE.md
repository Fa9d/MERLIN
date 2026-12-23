# POSITIONNEMENT ET SOUVERAINETE — IVIA

## 1. Le cadre : Yellow Brick Road vs Rest of Oz

a16z (mai 2026) distingue deux chemins pour l'IA :

- La Yellow Brick Road : les problemes horizontaux ou la capacite brute du modele suffit
  (code, redaction, image, agents generiques). Les labs y investissent massivement.
- Le reste d'Oz : les problemes verticaux, complexes, ou la valeur vient moins du modele
  que de l'echafaudage autour : ce qui rend la sortie digne de confiance, conforme et
  operationnelle dans une industrie precise.

Citation : « Meanwhile, the rest of Oz is inhabited by more complex, often vertical
problems... The value comes less from the underlying model's raw capability than from
the scaffolding around it that makes the output trustworthy, compliant, and
operational inside a specific industry. »

## 2. Ou se situe IVIA

IVIA est dans « le reste d'Oz », pas sur la Yellow Brick Road :

- Le probleme n'est pas horizontal (rediger un texte) — il est vertical :
  accompagner une relation dans la duree, au Quebec, sous Loi 25.
- La valeur ne vient pas d'un meilleur modele — elle vient du corpus, de la
  temporalite, du Journal, de la relation.
- Le praticien ne « branche » pas IVIA sur son travail : il travaille DANS IVIA.

## 3. Le test decisif

a16z : « Are you building a system the customer uses to do their work, or a tool
that augments a system they already have? »

IVIA est un systeme, pas un outil. Le praticien capture, analyse, suit et conserve
sa pratique dans IVIA — il n'ajoute pas une couche a un EHR existant.
## 4. Les quatre fasses (moats)

a16z identifie quatre defenses que les verticales peuvent construire contre les labs :

| Fasse | Ce que ca donne pour IVIA |
|---|---|
| Data flywheel (donnees propriétaires) | 321 sources qualifiees, 11 concepts, temporalite 3 couches, marqueurs (IM, EMS, distorsions), Journal et historique relationnel. S'accumule a chaque seance. |
| Flexibilite multi-modeles | Router entre Whisper, Claude, GPT, un modele local — sans reecriture, grace a l'architecture modulaire. |
| Cout par routage a la difficulte | Une analyse simple (distorsion) ne coute pas le meme prix qu'une analyse profonde (EMS). |
| Gouvernance | Loi 25, hebergement Quebec, deux regimes (independants/ordres), EFVP, journal d'audit. Le fosse que les labs americains ne peuvent pas offrir. |

Citation a16z : « Rest-of-Oz companies sell accountability per outcome and
accountability doesn't ship in a model release which is exactly why the moat compounds. »

## 5. La preuve Harvey

Harvey, l'IA juridique verticale, valait 11 milliards de dollars en mars 2026
sans avoir construit un seul modele. En septembre 2026 : 15,6 milliards de dollars,
plus de 400 M$ de revenus recurrents annuels, 80 % des cabinets Am Law 100.

Ce que Harvey a construit : la couche d'ingenierie juridique au-dessus des modeles —
connaissance du domaine, workflows de reduction d'erreur, confiance de plus de
100 cabinets, donnees de feedback qui ameliorent le produit a chaque usage.

« The model isn't the differentiator, it's the workflow. »

Traduction pour IVIA : tu n'as pas a entrainer quoi que ce soit. Ton travail, c'est
le contexte (le corpus), les garde-fous (Loi 25, deux regimes) et le workflow
(Journal, temporalite, relation). C'est exactement ce que les investisseurs paient.
## 6. MCP : un canal, pas un produit

Le Model Context Protocol (MCP), cree par Anthropic en novembre 2024, est devenu le
standard universel de connexion entre agents et outils. Adopte par OpenAI, Google
DeepMind, Microsoft. Donne a la Linux Foundation (decembre 2025). Les SDK Python et
TypeScript voient environ 97 millions de telechargements mensuels.

« Build an MCP server once, and every MCP-compatible client (Claude, ChatGPT, Gemini,
Cursor, VS Code, a custom agent) can use it. »

## 7. Le piege a eviter

MCP peut reléguer un editeur au rang d'infrastructure backend indifferenciee, cachee
derriere des couches d'outils conversationnels. Et dans l'ere agentique, la confiance
de marque signifie que les agents routent vers ton produit parce qu'il est fiable et
appelable — pas parce que tu es le seul connecteur.

La conséquence pour IVIA : expose un serveur MCP comme canal (decouverte,
interoperabilite) — jamais comme produit. La valeur reste dans le corpus, la
temporalite, la relation, la conformite. Si tu deviens « le connecteur », tu deviens
remplacable.

## 8. Ce que le MCP peut apporter

Un serveur MCP IVIA qui permet a Claude de dire : « montre-moi les patterns des 5
dernieres seances de ce client » — te rend trouvable. Mais la valeur reste dans le
corpus et le workflow, pas dans le connecteur.
## 9. L'infrastructure souveraine quebecoise

Trois briques existent deja, et le gouvernement suit.

### Nebula Block (Montreal)

- GPU des 0,26 $/h (RTX 4090), A100 0,89 $, H100 1,25 $ ; stockage objet gratuit en interne.
- Installations, personnel et entite corporative tous au Quebec — aucun transfert transfrontalier.
- « No exposure to US Cloud Act, FISA Section 702, or extraterritorial legal process. »
- Loi 25 et PIPEDA complies ; SOC 2 Type II.
- « Data stays home — always. »

### PINQ² (Sherbrooke)

- Organisme a but non lucratif fonde par l'Universite de Sherbrooke et le gouvernement du Quebec.
- Calcul CPU et GPU en libre-service, heberge au Quebec, sans contrat a long terme.
- « Les donnees et les calculs restent au Quebec. »

### TELUS AI Factory (Rimouski)

- Premier centre d'IA souveraine du Canada, ouvert en septembre 2025.
- Reconnu comme le supercalculateur le plus rapide et le plus puissant du Canada.
- « Complete » (sold out) — la demande a depasse la capacite.

### La strategie Quebec

- Fevrier 2026 : le Quebec presente sa vision de souverainete numerique.
- « Une plus grande place a l'hebergement des donnees au Quebec... assurant que le
  Quebec ait le plein controle des donnees sensibles des Quebecois et des Quebecoises. »
- « La creation de centres de donnees souverains, tirant avantage des atouts strategiques
  du Quebec, dont son electricite propre et abondante, son expertise en intelligence
  artificielle. »
- 24,5 M$ sur trois ans pour accelerer l'adoption de l'IA dans les secteurs critiques.
## 10. L'interet pour le Quebec

IVIA n'est pas seulement un produit qui respecte la Loi 25. C'est un produit qui
sert la souverainete numerique du Quebec dans un domaine critique : la sante mentale.

| Ce qu'IVIA apporte | Ce que ca signifie pour le Quebec |
|---|---|
| Hebergement 100 % Quebec (Nebula Block, PINQ²) | Les donnees de sante mentale des Quebecois restent au Quebec. Pas de Cloud Act. |
| Modele local (Whisper) | Pas de dependance a un acteur etranger pour la transcription. |
| Deux regimes (independants / ordres) | Un cadre clair pour les praticiens non reglementes ET reglementes — ce que Clic Sante n'a pas su faire. |
| Corpus de 321 sources quebecoises | La connaissance du territoire, de l'histoire, des savoirs ancestraux reste ici. |
| Gouvernance Loi 25 by design | Un modele pour les autres verticales sante au Quebec. |
| Emplois et expertise locale | Developpement, support, conformite — au Quebec. |

La souverainete n'est pas que « des serveurs au Quebec ». C'est : qui gouverne les
infrastructures, qui peut acceder aux donnees, et si une organisation peut changer
de fournisseur. IVIA est concu pour les trois.

## 11. La phrase pour les investisseurs

Les labs americains construiront le modele ; IVIA construira le systeme de travail
vertical — avec la donnee, le workflow et la conformite souveraine que les labs ne
peuvent pas offrir au Quebec.

## 12. Sources

- a16z, « Avoiding Death on the Yellow Brick Road », mai 2026.
- TechRound, « Harvey Just Hit An $11 Billion Valuation Without Building A Single AI Model », mars 2026.
- TechFundingNews, « Harvey lands $550M at $15.6B valuation », septembre 2026.
- Nebula Block, pages « Sovereignty » et « Security & Compliance ».
- PINQ², « Une nouvelle solution quebecoise de calcul CPU et GPU en libre-service », novembre 2026.
- TELUS, « TELUS et le gouvernement du Canada progressent dans le deploiement de l'infrastructure d'IA souveraine canadienne », mai 2026.
- Quebec.ca, « Le Quebec se dote d'une vision forte pour sa souverainete numerique », fevrier 2026.
- WorkOS, « Everything your team needs to know about MCP in 2026 », mars 2026.
