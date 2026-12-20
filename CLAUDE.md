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

## Règles de Romain (obligatoires)
- **Jamais de photo perso ni de photo client** dans les publications : uniquement des visuels créés ici.
  Les vraies photos, sondages et interactions sont réservés aux stories, que Romain gère lui-même.
- **Alterner fond foncé et fond clair** d'une publication à l'autre, dans l'ordre de publication réel.
  **Raisonner créneau par créneau, par date** (cette règle prime sur « commencer par le thème opposé au
  dernier post programmé ») : un post peut déjà être calé au milieu de la période à remplir.
  1. Lister tous les créneaux par date, du prochain post programmé à la fin de la période, créneaux vides compris.
  2. Noter le thème (foncé/clair) des posts déjà programmés, puis placer les brouillons en attente
     dans les premiers créneaux vides (c'est là que la file Buffer les mettra).
  3. Donner à chaque créneau restant le thème opposé à ses voisins, celui d'avant **et** celui d'après.
     Créer les brouillons dans l'ordre des dates.
  4. Si c'est impossible (deux voisins de thèmes différents), ne déplacer aucun post : le signaler à Romain.

  Exemple : 3 janv. foncé et 5 janv. clair déjà programmés → 7 foncé, 10 clair, 12 foncé, 14 clair.
- **Pas de numéro (N°…) sur les astuces.**
- **Trouver soi-même les sujets** : vrai/faux, astuces, urgences/alertes, attention, coup de pouce,
  « ce qu'il ne faut pas oublier », PC lent, transfert de données, imprimante, impôts/ameli/banque/
  France Travail, contrôle parental, Wi-Fi/box, mots de passe, sauvegarde, objets connectés…
  **Caler chaque quinzaine sur le calendrier saisonnier ci-dessous** (obligatoire), puis compléter
  avec les idées Buffer « [Mois] … ».

## Calendrier saisonnier (Google Trends, France, 5 ans ; indice 100 = moyenne)
| Sujet | Pic | Creux | Période à privilégier |
|---|---|---|---|
| Démarches admin / impôts | avril 361, mai 453 | juillet → février | mi-mars → début juin |
| Imprimante | sept. 147, oct. 133, févr. 131 | mai, mars, déc. | rentrée de septembre, puis février |
| PC lent | févr. 117, oct.-déc. ~106 | mai-juillet 85 | janvier-février, puis automne |
| Transfert de données / photos | août 116, déc. 108 | mars-avril | fin août et après Noël (+ septembre, nouveaux téléphones) |
| Arnaques SMS / téléphone | janv.-févr. et juil.-août ~110 | mai 88 | toute l'année (sujet de fond) |

| Mois | Sujets prioritaires |
|---|---|
| Janvier | PC lent, transfert vers le téléphone de Noël, arnaques des soldes |
| Février | PC lent (pic), imprimante, sécurité des comptes |
| Mars | mots de passe ; dès mi-mars : préparer l'accès impots.gouv / FranceConnect |
| Avril | déclaration d'impôts en ligne (pic), faux mails « remboursement » |
| Mai | impôts dernière ligne droite (pic absolu), démarches sur smartphone, ameli |
| Juin | arnaques aux locations de vacances, sauvegarde avant de partir |
| Juillet | arnaques colis/vacances, mises à jour, écrans des enfants en vacances |
| Août | photos de vacances (pic transfert), téléphone plein, PC de la rentrée |
| Septembre | imprimante (pic), premier téléphone au collège, nouveau smartphone |
| Octobre | imprimante, PC lent avant l'hiver, boîte mail |
| Novembre | Black Friday / faux sites, PC lent, offre de Noël (à faire valider par Romain) |
| Décembre | contrôle parental, cadeaux connectés, avant de donner l'ancien téléphone |

- **Chaque nouveau visuel est ajouté à l'artefact** « Fixytes — Templates Instagram & Facebook »
  (https://claude.ai/artifact/NYidgFgFVdNjTRF7PiyAVp) : une planche par visuel, dans une section
  « Publications AAAA-MM ». Si l'outil Artifact n'est pas disponible, le signaler à Romain.
- 3 publications par semaine (mardi 19 h, jeudi 12 h 30, dimanche 18 h). Buffer gratuit : 10 posts
  maximum en file par compte, d'où une préparation par quinzaine.

## Mises en page (`render.py`)
| mise_en_page | champs | usage |
|---|---|---|
| `astuce` | tag, numero?, titre, texte | question + réponse courte |
| `etapes` | tag, titre, etapes[3-4] | marche à suivre |
| `eviter_faire` | tag, numero?, titre, eviter, faire | sécurité |
| `liste` | tag, titre, points[], note? | signes, services, checklist |
| `chiffre` | tag, chiffre, titre, texte | mot ou chiffre géant qui accroche |
| `vrai_faux` | tag, idee, verdict?, reponse | idée reçue |
| `citation` | tag, titre, texte | message de saison, phrase forte |
| `bon` | tag, titre, offre, montant, validite, etiquette?, sous_montant? | offre, bon cadeau |

Options : `theme` = `clair` (défaut) ou `fonce` ; `format` = `story` pour 1080×1920 ;
`taille_titre`, `haut_liste`, `haut_colonnes`, `haut_texte`, `haut_reponse` pour ajuster.
Varier les mises en page et alterner clair/foncé d'un post à l'autre.
Ne jamais renseigner `numero` (règle : pas de N° sur les astuces).

## Procédure (deux fois par mois)
1. `posts/AAAA-MM/spec.json` : un visuel par publication (ids uniques terminés par `-fonce` ou `-clair` selon le thème, ne jamais réutiliser un nom de fichier
   déjà publié : Buffer et les navigateurs gardent l'ancienne image en cache).
2. `python3 kit/render.py posts/AAAA-MM/spec.json posts/AAAA-MM/` (Chrome + Playwright).
   Le script signale tout texte qui déborde sur le pied de page : corriger avant d'envoyer.
3. Regarder chaque PNG avant l'envoi.
4. `git add posts/AAAA-MM && git commit && git push` sur `main`. URL publique :
   `https://raw.githubusercontent.com/RoRoSoK/fixytes-social/main/posts/AAAA-MM/<id>.png`.
   Vérifier avec curl (200, image/png).
5. Planches pour l'artefact : `python3 kit/render.py --planches posts/AAAA-MM/spec.json <dossier>/project/`
   puis publier ces `.dc.html` dans l'artefact avec `project/canvas.json`. Dans une tâche programmée,
   l'outil disponible est l'outil intégré « Artifact » (actions read / publish, slug
   ae7da026-266f-4694-97dc-2ef1f97b2d5b) ; ailleurs, mcp__claude-artifacts__ (publish_files, mode patch). Toujours
   relu juste avant et complété : une nouvelle rangée sous la dernière, titre de section
   « Publications Buffer — <mois> », 1080×1350, 80 px entre planches.
6. Programmer les posts Buffer sur les 3 canaux (Instagram + page Facebook + fiche Google « Informaticien à domicile, Romain Thielin - FIXYTES ») avec ces images (upload_asset puis id), même créneau (dueAt) sur les 3. Fiche Google : type whats_new, bouton « En savoir plus » vers la page fixytes.fr du sujet, légende sans hashtags ni URL. Depuis le 20/12/2026, Romain a demandé
   que les posts soient programmés directement (mode customScheduled), il regarde après coup. Jamais de
   publication immédiate. Exception : toute offre ou promotion reste en brouillon, à valider par Romain.
