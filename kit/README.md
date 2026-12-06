# Kit réseaux sociaux Fixytes

Génère les visuels Instagram/Facebook à la charte Fixytes. Le dépôt public `RoRoSoK/fixytes-social`
sert d'hébergement d'images pour Buffer. Il est indépendant du site fixytes.fr : ne jamais toucher au dépôt `fixytes`.

## Charte (source : artefact « Fixytes — Templates Instagram & Facebook »)
- Prune `#5A4B50` (titres, tags), Sable `#D8B285` (accent, coin, liseré), Crème `#F2F0D7` (fond),
  Lin `#ECE4C6` (fond secondaire), texte doux `#6E5F63`.
- Police Rubik : titres 800 italique, texte 400/500. Fichiers dans `assets/` (licence OFL).
- Tag en haut à gauche, coin sable en haut à droite, liseré sable en bas,
  « fixytes.fr / Dépannage informatique à domicile · Béziers » + logo en bas.
- Jamais de numéro de téléphone sur les visuels : on renvoie vers fixytes.fr.
- Vouvoiement, phrases courtes (clientèle souvent âgée).

## Mises en page (`render.py`)
| mise_en_page | champs | usage |
|---|---|---|
| `astuce` | tag, numero?, titre, texte | question + réponse courte |
| `etapes` | tag, titre, etapes[3-4] | marche à suivre |
| `eviter_faire` | tag, numero?, titre, eviter, faire | sécurité |
| `liste` | tag, titre, points[], note? | signes, services, checklist |
| `chiffre` | tag, chiffre, titre, texte | mot ou chiffre géant qui accroche |
| `vrai_faux` | tag, idee, verdict?, reponse | idée reçue |
| `citation` | tag, titre, texte | offre, message de saison |

Options : `theme` = `clair` (défaut) ou `fonce` ; `format` = `story` pour 1080×1920 ;
`taille_titre`, `haut_liste`, `haut_colonnes`, `haut_texte`, `haut_reponse` pour ajuster.
Varier les mises en page et alterner clair/foncé d'un post à l'autre.
La série d'astuces numérotées continue (N°16 = janvier 2027) : reprendre le dernier numéro utilisé.

## Procédure mensuelle
1. `posts/AAAA-MM/spec.json` : un visuel par post du mois.
2. `python3 kit/render.py posts/AAAA-MM/spec.json posts/AAAA-MM/` (Chrome + Playwright).
   Le script signale tout texte qui déborde sur le pied de page : corriger avant d'envoyer.
3. Regarder chaque PNG avant l'envoi.
4. `git add posts/AAAA-MM && git commit && git push` sur `main`. URL publique :
   `https://raw.githubusercontent.com/RoRoSoK/fixytes-social/main/posts/AAAA-MM/<id>.png`.
   Vérifier avec curl (200, image/png).
5. Créer les brouillons Buffer (Instagram + page Facebook) avec ces URLs. Ne jamais programmer
   ni publier : Romain valide lui-même.
