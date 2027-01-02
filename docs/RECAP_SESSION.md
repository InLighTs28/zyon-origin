# ZyoN — récap pour reprendre le projet

*État : version publiée = **1.0.0-beta.8** (02/01/2027), testée sur un serveur NeoForge automatisé, **sans test en jeu confirmé**. Les sections 4 à 4 sexies ont été écrites avant leur publication : tout y est publié.*

## 1. Où sont les choses

| Quoi | Chemin |
|---|---|
| Instance de jeu (packs actifs) | `C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]\` |
| Pack actif (unique depuis le 01/01/2027) | `datapacks\ZyoN` : `data\` + `assets\`. L'ancien `resourcepacks\ZyoN-RP` est dans `_corbeille\fusion_2027-01-01\` |
| Chargement des assets en jeu | `config\global_packs.toml`, section `[resourcepacks]`, `required` contient `datapacks/ZyoN` (Apoli les charge aussi en entrant dans un monde, sans doublon) |
| Dépôt Git (miroir du pack) | `C:\Users\chris\zyon-origin` → `datapack\` (`data\` + `assets\`) |
| GitHub | https://github.com/InLighTs28/zyon-origin (compte renommé ex-ChRiS-git28) |
| Générateurs | `tools\gen\*.py` |
| Audit des sceaux + refonte | `docs\audit-sceaux.md` |
| Notes de version | `CHANGELOG.md` (section **[Unreleased]**), `changelogs\<version>\` |
| Zips de publication | `<instance>\_publication\` |

Stack : NeoForge 1.21.1, **Origins 1.55.0**, **Apoli 1.147.0** (minimum exigé depuis la beta.4), namespace `zy`.

## 2. Règles de travail

- Réponses en **français**.
- **Pas de co-auteur Claude** dans les commits.
- Commit / push **uniquement sur demande**.
- Ne jamais toucher à Figura.
- On modifie **le pack de l'instance** (via les générateurs), puis on **recopie dans le dépôt** :
  ```
  cp -r "<instance>/datapacks/ZyoN/." /c/Users/chris/zyon-origin/datapack/
  diff -rq ...   (supprimer à la main les fichiers « Only in » côté dépôt quand un générateur les a retirés)
  ```

## 3. Chaîne de génération

Python avec PIL : `C:\Users\chris\AppData\Local\Programs\Python\Python313\python.exe`, avec `PYTHONIOENCODING=utf-8` (le python msys n'a pas PIL).

Ordre (re-lançable) :
```
zy_doc --retirer → zy_tuner → zy_events → zy_sigils → zy_redesign → zy_plate → zy_beta4 → zy_multi → zy_prints → zy_aim → zy_list → zy_fixes → zy_links → zy_doc → zy_check
```
- `zy_doc.py` (textes dans `zy_doc_fr.py`) ajoute la documentation pédagogique en français : en-tête `#>` de chaque fonction, notes, traduction des commentaires, définition de chaque score dans `load`, pages `docs/GLOSSAIRE.md`, `docs/FONCTIONS.md`, `docs/FICHIERS_JSON.md`. Il vérifie qu'aucune ligne de commande ne change et supprime les 10 fichiers morts (doublons français). `zy_doc.py --retirer`, en tête de chaîne, remet les fichiers exactement comme les générateurs les écrivent (leurs ancres restent valables). Un nouveau générateur se place avant `zy_doc` ; ses fonctions et scores sont à décrire dans `zy_doc_fr.py` (le bilan de zy_doc liste ce qui manque). Guide de lecture : `docs/GUIDE_LECTURE.md`.
- `zy_rework.py` **plante maintenant si on le relance** (vieux patch d'Altération) : ne plus le lancer, ses effets sont déjà dans les packs.
- `zy_art.py` est indépendant (textures éclat + Émetteur). `zy_model.py` est obsolète.
- `zy_check` doit finir sur `problems: 0`.

## 4. Ce qui a été fait dans cette session (non publié)

**Émetteur = outil de réglage** (main principale)
- Détection par modèle seul (CMD 7311-7314) : les Mk II-IV forgés marchent.
- **Accroupi + molette** = doser la jauge allumée ; molette seule = barre d'objets. La roue des sceaux ne tourne plus quand l'Émetteur est en main.
- **Clic droit** = jauge suivante (ENTRÉE, SORTIE, OPTION), puis **sceau suivant du même porteur** (« 2/3 » sous l'anneau).
- Bug corrigé : la valeur HUD `tune_v` était 10× trop petite.

**Refonte des sceaux** (`zy_redesign.py`)
- **Un lien = un sceau** : canaux par sceau `zy.i0, i1/o1, i3/o3, i4/o4, o5, i6` ; `zy.lin/lout` ne sont plus qu'un brouillon du réglage (`link/ld`, `link/sv`).
- **Essence → Transfusion**, à somme nulle : le porteur cède armure / attaque / PV max (OPTION par porteur), plafonds +6 / +2 / +6 (PV au palier 6). Sur soi-même = mode soutien (tu donnes).
- **Élan = vitesse** : ENTRÉE prend jusqu'à 30 % de sa vitesse (+30 % max pour toi), SORTIE = force de traction, OPTION par porteur = attirer / repousser / laisse (3-6 m). Ne frappe plus.
- **Effacer + Révéler → Perception** (8 sceaux) : mode par porteur, un hostile commence en Révéler.
- **Siphon** : plus de blocage de 3 min. Fatigue (rendement jusqu'au quart, récupère seulement au repos), Faiblesse + Lenteur sur la source, surplus à Flux plein → Absorption (palier 5+).
- **Ancre** utilisable sur soi (échange avec ton autre porteur d'Ancre).
- Surcharge expliquée en clair : *autorisée* (un 4e sceau explose) / *bloquée* (3 max).

**Événements réseau** : 1 tous les 1-2 jours MC au début ; nouveaux types débloqués par palier (Dérive P1, Écho P4, Cascade P6). Signature hostile toutes les 90-150 s.

**Art** : nouvel éclat de Sigilite et nouvel Émetteur Mk I-IV en sprites 2D animés style vanilla.

## 4 bis. Mise à jour multijoueur (`zy_multi.py`, non publiée, dans `[Unreleased]`)

Tout est dans `tools/gen/zy_multi.py` (fonctions `zy:multi/*`, `zy:slots/*`, `zy:admin/*`), lancé après `zy_beta4`. Il réécrit les lignes `cfg/run` à chaque passage (zy_beta4 les retire).

1. **Places limitées** : `#slots zy.cfg` (3 par défaut, ≤ 0 = illimité), pouvoir `zy:slot` (action_on_callback gained/added → `slots/claim`, lost → `slots/release`), liste des titulaires dans `zy:slots names` (pseudo via tête de joueur). Plein → note sur la plaque, `origin revoke` puis `origin gui` 3 s plus tard. Alternative native possible : champ `max_players` d'Origins 1.55 (statique, pas réglable en jeu).
2. **Entre ZyoN** : partenaire de pacte (`zy.mate`) = partage de Flux (48 blocs) + réglage croisé des sceaux à l'Émetteur ; interférence (un être = un seul propriétaire sans pacte) ; piratage en PvP (accroupi 3 s / 5 s contre Pare-feu : vol si place, sinon coupure).
3. **Contrats** : 1 par jour MC (porteurs, siphon, événements), payés en Résonance, ×1,5 avec le partenaire. `zy.cfg 6`.
4. **Lien durable** : bouton dans la fenêtre de pacte ; part de Résonance → Chance, Célérité, Héros du village ; Ancre ×2 de portée vers eux.
5. **Autres origines** (par comportement) : invisible → Perception révèle ; téléporteur (saut ≥ 12 blocs ou tag `#zy:teleporters`) → Ancre ×2 ; immunité au feu (pouvoir invulnerability / mobs ignifugés / Résistance au feu) → pas de feu par Altération ; planeur → Élan garde la vitesse.
6. **Boss de la Dérive** (≥ 2 ZyoN en ligne) : vex géant + bossbar, vole jusqu'à 3 sceaux, Résistance IV sauf si 2 joueurs frappent en 10 s, fuit si on le laisse ; le tuer rend les sceaux.
7. **Profils d'Émetteur** Soutien / Contrôle / Siphon : onglet Équipe de la console (`zy.cfg 7`), appliquer / enregistrer / partager ; clic droit sur la carte réseau = profil suivant.

**Admin** : `/function zy:admin/help`, `zy:admin/slots {n:3}`, `slots_list`, `slot_free {name:"Pseudo"}`, `slots_reset`, `pvp_on` / `pvp_off`, `contract_new`, `drift_start` / `drift_end`.
**Joueur** : `/trigger zy.cfg set 6` (contrat), `7` (onglet Équipe), `20` profil off, `21-23` profil 1-3, `24` enregistrer, `25` partager.

**À tester en jeu** (il faut au moins 2 comptes, idéalement 4 pour les places) : refus du 4e ZyoN et réouverture de l'écran d'origine, reconnexion sans double compte ; partage de Flux et réglage croisé entre partenaires ; piratage en PvP ; un contrat jusqu'au bout ; lien durable (paliers après 10 min / 1 h / 4 h passés ensemble ; pour tester vite : `scoreboard players set <joueur> zy.lres 600`) ; boss de la Dérive à 2 ZyoN ; profils ; réactions avec une origine invisible / téléporteuse / ignifugée / planeuse (Origins de base : Phantom, Enderian, Blazeborn, Elytrian).

## 4 ter. Empreintes et progression non linéaire (`zy_prints.py`, non publié, dans `[Unreleased]`)

Lancé après `zy_multi`, avant `zy_check`. Fonctions `zy:prog/*`, avancements `zy:zyon/print_*`, `zy:zyon/explore_1..3`, détecteurs cachés `zy:disc/*`.

- **Empreintes** : `zy.pr2..pr7` (index du sceau ; s8 = ancien Révéler, suit `zy.pr5`), `zy.prn` = nombre. `seal/required` met `#req` à 0 (autorisé) ou 99 (verrouillé) ; les appelants comparent toujours `zy.tier < #req`. Détections dans `prog/detect` (chaque seconde, en tant que ZyoN) ; le kill d'un être invisible/effacé passe par l'avancement `zy:disc/kill_unseen`. Migration `prog/migrate` (une fois, `zy.prv`) : Empreintes des sceaux que l'ancien palier donnait.
- **Améliorations par palier** d'un sceau : palier ET Empreinte (`gate_on` / `gate_off` dans le générateur).
- **Résonance** : découvertes (16 structures +800, 12 biomes +400), soins de Vie aux alliés (`prog/heal`, ×2 par dixième de PV), Transfusion en soutien (`prog/support`). Usure du Siphon `zy.sdim` (−10 %/min de siphon continu, max 60 %, ne touche que la Résonance) ; elle baisse avec toute autre Résonance (−1 % par 25) ou après 1 min sans siphon.
- **Arbre** en 3 branches (Soutien / Contrôle / Siphon), mêmes drapeaux `zy.a0..a14`, clefs `zy.a15..a17` (Écho vital, Champ de contention, Surcharge), mutuellement exclusives. Points : +1 par Empreinte, +1 par rang d'explorateur. Remboursement unique (`zy.trv`, `prog/tree1` puis `tree2`).
- **Admin** : `zy:admin/print_give {name:"X",n:3}`, `print_take {…}`, `print_all {name:"X"}` (n : 2 Relais … 7 Ancre). **Joueur** : `/trigger zy.cfg set 8` (onglet Empreintes + bilan dans le chat).

**À tester** : migration d'un ZyoN palier 4 (Relais, Élan, Altération, Perception acquis), chaque Empreinte (élytres ou cheval 15 s ; 3 potions ; Cité antique 60 s ; 40 PV soignés à un allié ; perle à 30 blocs), la roue qui saute les sceaux verrouillés, l'onglet Empreintes, une découverte (fort, cerisaie), l'usure du Siphon (`scoreboard players get @s zy.sdim` après 2 min de siphon), le remboursement de l'arbre et les 3 clefs.

## 4 quater. Visée à travers les blocs transparents (`zy_aim.py`)

Tag `#zy:see_through` (herbes, fleurs, vitres, feuilles, barrières, échelles, toiles…). Les rayons `link/step` (Émetteur : réglage, carte V, piratage), `aim/step` (visée de rupture) et `#zy:packet_pass` (paquets du lanceur) le traversent. Contact à distance : le `apoli:raycast` de `powers/place.json` (bloqué par tout contour de bloc, `shape_type` collider/outline/visual seulement, aucun tag) est remplacé par `aim/remote`. Main chargée : pouvoir `zy:touch_through` (`apoli:action_on_block_use` + `apoli:in_tag`) → clic droit sur un bloc du tag = toucher l'être derrière (`aim/touch`, 3,5 blocs).

## 4 quinquies. Nom de l'origine (`zy_list.py`)

Le nom de `origins/zyon.json` était une image en glyphes de police (`zy:ui` : bandeau `name_panel` + logo glitch `zy:glitch_logo`). Origins réutilise ce nom tel quel dans la liste « Random » (`ChooseOriginScreen` → `randomOriginText`), dans `/origin` et dans le chat : il y apparaissait comme un bandeau navy avec une icône cassée. `zy_list.py` le remplace par du texte coloré « ZyoN » (cyan #5AE6FF, « o » violet #A569F0). La plaque de nom de la page reste celle du `custom_gui` (`textures/gui/origin/name_plate.png`).

## 4 sexies. Retours de test du 08/12 (`zy_fixes.py`, non publié, dans `[Unreleased]`)

Lancé après `zy_list`, avant `zy_doc`. Ré-exécutable (vérifié : deux passages de la chaîne donnent des packs identiques).

- **Dérive de Sync rare** : plus de compte à rebours de 10 s. Sync à 0 depuis ≥ 60 s → un tirage toutes les 20 s, 1 chance sur 6 (`core/drift_roll`) ; répit de 180 s après une Dérive (`zy.dcd`) ; elle s'arrête dès que la Sync remonte. Scores `zy.drf`, `zy.dcd`, `zy.dtm`. L'arc bas-gauche s'allume en rouge pendant la Dérive.
- **Changement d'origine** : `origin/cleanup` (fin de `origin/wipe`) coupe les liens des autres joueurs vers le ZyoN (trust, req, lbo/lbl/lres, mate/mid), remet à zéro ~100 scores d'opérateur restés hors de `wipe_all`/`wipe_op`, retire `zy:momentum_*` / `zy:tx_*` et les tags temporaires. Porteur d'un autre ZyoN (`zy.m`) : son état de porteur est gardé. Déconnexion : `seal/check_owner` (chaque seconde) retire déjà les sceaux d'un propriétaire absent.
- **Point de visée** (Punchy, caméra à l'épaule) : `aim/dot` toutes les 2 ticks pendant la visée (main chargée ou Émetteur en main principale), particule visible seulement par le ZyoN (`force @s`), 32 blocs. `/trigger zy.cfg set 9` (`zy.adot`). Aucune dépendance à Punchy.
- **Sécurité** : `cfg/run` renvoie tout joueur non ZyoN. Debug / admin : uniquement par `/function` (opérateur, niveau 2) ; aucun pouvoir, trigger ni bouton de chat de joueur n'y mène.
- **Perfs** : `particle … force` sans joueur ciblé → `normal` (450 lignes, re-appliqué à chaque passage) ; `emitter/tier` sort après un test sans champignon en main ; `multi/react/tp` lit `Pos` une fois (stockage `zy:m tp`) ; balayage `core/sweep` du tick supprimé (doublon de `seal/check_owner`).
- **Perfs, 2e passe** : anneaux montés (`ring/follow`) : lien, recalage et masquage 1 tick sur 5 (décalé par `zy.uid`) ; Vie : une lecture de PV par porteur et par tick (`life/read` stocke `zy.hp`, `life/receive` relit) ; `core/half` : `type/momentum/untag` sur les joueurs, toujours en tête (zy_sigils remet ses 10 lignes, zy_fixes les replie) ; `zy.gld` lu seulement avec des élytres. Câbles vivants inchangés.
- **Vie sur soi, mode isolé = sens unique** (choix de Chris, 09/12) : `life/tick` répartit aussi les blessures d'un ZyoN `zy.iso`, `life/spread` l'exclut toujours des receveurs. Textes `zy.tune.you.1` (« TOI : ENVOI SEUL ») et `zy.badge.console.params` (« toi lié / envoi seul ») réécrits par `zy_fixes` après `zy_tuner`/`zy_redesign`, fallbacks synchronisés.
- **Icône de l'origine** (11/12, beta.5) : le modèle `zy:item/origin_frame` (CMD 7150) dessinait l'ancien cadre néon 352×368 ×4 décalé partout où l'icône est rendue, donc aussi dans la grille d'Origins 1.55. `zy_fixes` le réécrit en icône `item/generated` (emblème animé) et supprime `textures/item/origin_frame.png`. La page ZyoN est habillée par `custom_gui`.
- **beta.5 publiée** (11/12, commit 96bc525, run 48803294880) : CurseForge 10217275 / 10217276 / 10217277, Modrinth 4R2UuDFl / w207r5u9 / FpK9xTYI (datapack / RP / mod).
- **Description de l'origine** (11/12, beta.6) : plus de fiche ROLE / TYPE / THREAT, texte évocateur (EN/FR + fallback de `zyon.json`), posé par `zy_fixes`. Consigne de Chris : la description reste mystérieuse, seuls les badges sont carrés et synthétiques.
- **beta.6 publiée** (11/12, run 48804128458) : CurseForge 10217361 / 10217362 / 10217363, Modrinth OX7ZmJVv / E863FqIX / ACEykpRo (datapack / RP / mod).
- **Cadre néon de la page** (11/12, publié en beta.7) : la beta.5 l'avait fait disparaître avec le modèle d'icône. `zy_fixes` le recompose dans `textures/gui/origin/border.png` (bordure + plaque de nom + cadre 2×, sources dans `tools/gen/assets/origin_page/`) et rend `name_plate.png` transparente. Rendu identique pixel pour pixel à la beta.4, sans toucher à l'icône de la grille.
- **Piège** : `zy_tuner` reconstruit `emitter/tier` en jetant toute ligne qui contient `zy.mtier` ; la sortie anticipée de `zy_fixes` est donc ré-insérée à chaque passage (ne pas la transformer en patch à marqueur).
- **Textes à ajouter dans les lang (en/fr)** : `zy.cfg.k15`, `zy.cfg.dot_on`, `zy.cfg.dot_off` (fallbacks anglais pour l'instant) ; à corriger : `zy.badge.sync.drift`, `zy.badge.sync.gauge` (« 0 % pendant 10 s »), `zy.hudguide.E` (« compte à rebours de dérive »).

## 4 septies. Liens, distance, rupture, gros modpacks (`zy_links.py`, publié en beta.8)

- **Le gros bug (beta.3 à beta.7)** : Siphon et Vie ne faisaient rien. `network/flow_col` lisait `zy.i0`… avec `operation` avant `seal/wear` : un score absent est alors créé à 0, donc jauges fermées. `seal/chan` les ouvre à la pose.
- **Portée** 16/24/28/32/40/48/56/64 selon le palier, tension `zy.ten` (0 à 2, par tiers de portée), Émetteur 10/14/18/24, contact 10, visée de rupture 96.
- **Rupture** : un effet par sceau dans `type/<sceau>/release` (Altération : `burst`), `#tn` = 10/15/20 selon la tension.
- **Êtres moddés** : `util/foe` (tag `zy.foe`) décide qui est hostile ; `#zy:calm` liste les animaux vanilla qui savent mordre. Ne plus tester `#zy:hostile` directement.
- **Joueurs** : ne pas lire leur NBT à chaque tick (900 Ko dans New Dawn à cause du livre de recettes) : `zy.vit` / `zy.fdc` (critères health / food), `util/pos` (repère), prédicats `airborne`, `flying`, `fx_*`.
- **Dégâts sur un joueur** : pas de `by <joueur>`, refusés quand le PvP du serveur est coupé.
- **Instance de test de Chris** : `New Dawn` (jar publié, 200 mods, partie hébergée). Ne pas lancer de serveur de test pendant qu'il joue.
- **Banc de test** : serveur GameTest NeoForge (sans EULA) avec un petit mod Java qui crée de faux joueurs et joue un script de commandes ; il n'est pas dans le dépôt.
- **Testé** : pose et effet des 8 sceaux, rupture de près et de loin, Siphon / Vie / Relais sur tous les mobs vanilla, Siphon sur 95 des 102 êtres de 5 mods (les autres sont surtout des entités techniques). **Non testé** : rendu dans un vrai client, `type/life/hit` avec PvP coupé.
- **À décider** : effets moddés dans l'Altération (seulement partagés en mode « tout »).

## 5. À faire ensuite

1. **Tester en jeu** (priorité) :
   - deux sceaux sur un même mob → le clic droit passe bien de l'un à l'autre ;
   - Transfusion (le porteur perd bien ce que tu gagnes), Élan (vitesse + laisse), Perception (bascule de mode), fatigue du Siphon ;
   - accroupi + molette avec l'Émetteur : la roue des sceaux ne bouge pas.
   - Les anciens porteurs repartent avec toutes leurs jauges à 100 %.
2. Commit quand c'est validé (sans co-auteur Claude).
3. Publier **1.0.0-beta.3** (voir §6).
4. Vieux reste : supprimer sur CurseForge les fichiers en double **9708603, 9708604, 9708613, 9708614**.

## 6. Publication

**Tokens** — ils ne sont écrits nulle part en clair, ils sont stockés comme **secrets du dépôt GitHub** (Settings → Secrets and variables → Actions) :

| Secret | Rôle | Remarques |
|---|---|---|
| `CURSEFORGE_TOKEN` | upload CurseForge (défini le 18/11/2026) | jeton API CurseForge (Authors → API tokens) |
| `MODRINTH_TOKEN` | upload + création Modrinth (défini le 20/11/2026) | PAT Modrinth avec les droits **PROJECT_CREATE, PROJECT_WRITE, VERSION_CREATE** ; s'il renvoie 401, en recréer un |

Pour changer un token : `gh secret set CURSEFORGE_TOKEN` (ou `MODRINTH_TOKEN`) dans le dépôt, coller la valeur quand c'est demandé. Ne jamais le mettre dans un fichier ni dans le chat.

**Identifiants des projets** (`.github/publish.json`) :

| | CurseForge | Modrinth |
|---|---|---|
| Datapack « ZyoN » | 1817680 (`data-packs/zyon`) | FmuL2kym |
| Resource pack « ZyoN - Resources » | 1817809 (`texture-packs/zyon-resources`) | OjfWTWV4 |
| Mod NeoForge « ZyoN » | 1817855 (`mc-mods/zyon-origin`) | xeLJTPUp |

CurseForge game version id 1.21.1 = 11779 ; le mod CF demande aussi NeoForge + Client + Server (cherchés par nom par le script).

**Étapes d'une sortie**
1. Mettre à jour `VERSION`, créer `changelogs/<ver>/{datapack,resourcepack,mod}.md`, transformer `[Unreleased]` du CHANGELOG en section de version.
2. Datapack avec `tools/build_datapack.py <datapack> <zip>`, resource pack séparé avec `tools/build_resourcepack.py <datapack> <zip>` (assets du datapack + `tools/resourcepack/pack.*` ; `publish.yml` exige encore ce zip), jar avec `tools/build_jar.py <datapack> <logo> <version> <jar>`, le tout dans `_publication\`.
3. Copier les fichiers dans un dossier **sans crochets** (le `[1.21.1]` du chemin casse `gh`).
4. `gh release create v<ver> --prerelease` avec les 3 fichiers → le workflow **publish.yml** envoie tout sur CurseForge et Modrinth.
   - Renvoyer un seul fichier : lancer `publish.yml` à la main avec `only=dp|rp|mod` et `site=cf|mr`.
5. Descriptions : Modrinth se met à jour seul quand `.github/modrinth/*.md` change (workflow `modrinth-body.yml`) ; CurseForge à la main en collant `_publication\DESCRIPTION_CURSEFORGE_*.html` en mode Source.
6. Modrinth : le mod a besoin que tu choisisses client + serveur sur le site avant validation (l'API ne le permet pas).

Dernières sorties : beta.1 (20/11), beta.2 « Full Duplex » (03/12 — CurseForge 9981225/26/27, Modrinth tcqc1rVU / G4sdcy1k / V4fSm37C).
beta.3 « Tuner » (05/12 — commit 9f20ce6, CurseForge 10051787/89/90, Modrinth 7TtVmmPC / wtmrh1bi / MIxQf7iK). Testé contre Origins 1.55.0 + Apoli 1.147.0.
beta.4 « Multiplayer » (10/12 — commit 934af90 sur main, CurseForge 10185111/12/13 (datapack / resource pack / mod), Modrinth UOPY3cTA / Sdc845WA / Pnu27b11). Publiée sans test en jeu ; elle inclut la « Console » préparée le 05/12. Sur Modrinth, le resource pack est désormais une dépendance optionnelle du datapack.
beta.7 « Journey » (02/01/2027, commit c47d9a0 sur la branche `claude/project-thread-r3snl4`, pas encore fusionnée dans main ; run 53277411845) : CurseForge 10824457 / 10824458 / 10824459, Modrinth kBBnsqf6 / WSM4Q2cn / V5mtXB3U (datapack / RP / mod). Contenu : Empreintes en 3 étapes, paliers liés à l'aventure, cadre de la page, pack unique. Les nouveaux visuels des pages (rouge et noir) n'en font pas partie : non commités, en attente de l'avis de Chris.
beta.8 « Open Circuit » (02/01/2027, commit 5d0bd2f sur la branche `claude/project-thread-xgl93o`, pas encore fusionnée dans main ; run 53293971460) : CurseForge 10827220 / 10827221 / 10827222, Modrinth GqacnCoW / 86PsCIX3 / JDdNP06M (datapack / RP / mod). Les visuels rouge et noir n'en font pas partie : non commités, en attente de l'avis de Chris.
