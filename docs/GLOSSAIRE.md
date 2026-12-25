# Glossaire des scores, tags et stockages de ZyoN

*Page générée par `tools/gen/zy_doc.py` à partir de `tools/gen/zy_doc_fr.py` : corrige les textes là-bas.*

Ce glossaire est généré par `tools/gen/zy_doc.py` à partir de `tools/gen/zy_doc_fr.py`. Pour corriger une définition, modifie zy_doc_fr.py puis relance la chaîne : la même phrase est recopiée dans `load.mcfunction` et dans l'en-tête des fonctions qui utilisent le score.

Rappel : un **score** (objectif) associe un nombre entier à chaque entité ou à chaque nom. `dummy` veut dire que seules les commandes le modifient ; `trigger` qu'un joueur sans droits peut le changer avec `/trigger` ; les autres critères (`deathCount`, `minecraft.used:…`, `minecraft.custom:…`) sont comptés par le jeu lui-même.

## Scores (objectifs du scoreboard)

| Score | Critère | Rôle |
|---|---|---|
| `zy.id` | dummy | identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner. |
| `zy.owner` | dummy | sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé. |
| `zy.uid` | dummy | numéro unique d'une entité visée. Le compteur global est le joueur factice #uid. |
| `zy.sel` | dummy | sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre. |
| `zy.res` | dummy | Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier. |
| `zy.tier` | dummy | palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance. |
| `zy.tierold` | dummy | palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée. |
| `zy.cap` | dummy | nombre maximal de sceaux actifs autorisé par le palier. |
| `zy.range` | dummy | portée de pose en blocs. |
| `zy.rate` | dummy | pourcentage de transfert par seconde des sceaux. |
| `zy.mul` | dummy | multiplicateur de puissance (en dixièmes : 10 = ×1). |
| `zy.blast` | dummy | puissance de l'explosion de surcharge selon le palier. |
| `zy.hp` | dummy | sur un porteur de Vie : ses PV relevés à la seconde précédente. |
| `zy.dmg` | dummy | sur un porteur de Vie : PV perdus depuis la seconde précédente. |
| `zy.acc` | dummy | accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde. |
| `zy.gain` | dummy | Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine. |
| `zy.cost` | dummy | Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine. |
| `zy.alive` | dummy | battement de cœur : remis à 40 par le pouvoir zy:engine, décompté chaque tick. À 0, l'origine est perdue. |
| `zy.tmp` | dummy | brouillon de calcul partagé. Ses « joueurs » sont des noms factices commençant par # (#v, #x, #r…) : invisibles dans la liste des joueurs, ils servent de variables. Une valeur de zy.tmp ne vaut que pendant la fonction qui l'a posée. |
| `zy.count` | dummy | nombre de sceaux actifs posés par ce ZyoN. |
| `zy.siphons` | dummy | nombre de sources de Siphon actives. |
| `zy.stack` | dummy | sur une entité : nombre de sceaux qu'elle porte (4 au plus). |
| `zy.drained` | dummy | sur une source : 1 quand elle est épuisée. |
| `zy.given` | dummy | sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder. |
| `zy.over` | dummy | 1 quand le ZyoN est en surcharge (plus de sceaux que son plafond). |
| `zy.pulse` | dummy | Impulsion : ticks restants de l'effet en cours. |
| `zy.oath` | dummy | Serment : secondes restantes de l'effet en cours. |
| `zy.lock` | dummy | verrou de surcharge : ticks pendant lesquels poser un sceau est interdit. |
| `zy.msg` | dummy | notification en cours, côté HUD : numéro du message affiché. |
| `zy.pulsecd` | dummy | Impulsion : ticks restants avant de pouvoir la relancer. |
| `zy.esskeep` | dummy | Transfusion : ticks restants des bonus gardés après le retrait du sceau. |
| `zy.mom` | dummy | 1 quand un bonus d'Élan est appliqué au ZyoN. |
| `zy.sec` | dummy | compteur de ticks propre au ZyoN, pour découper son travail en demi-secondes et secondes. |
| `zy.food` | dummy | Flux du ZyoN : c'est sa barre de faim (foodLevel), de 0 à 20. |
| `zy.t` | dummy | horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute. |
| `zy.earm` | dummy | Transfusion : bonus d'armure appliqué (en points). |
| `zy.espd` | dummy | Transfusion : bonus de vitesse appliqué. |
| `zy.eatk` | dummy | Transfusion : bonus d'attaque appliqué. |
| `zy.ehp` | dummy | Transfusion : bonus de PV max appliqué. |
| `zy.layer` | dummy | sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps). |
| `zy.stype` | dummy | sur un sceau : son type (même numérotation que zy.sel). |
| `zy.spin` | dummy | sur un anneau : angle de rotation, avancé chaque seconde. |
| `zy.age` | dummy | sur un anneau ou un effet : âge ou durée restante en ticks. |
| `zy.rpct` | dummy | progression vers le palier suivant, en pour mille. |
| `zy.lpct` | dummy | remplissage de la jauge de sceaux, en pour cent du plafond. |
| `zy.ppct` | dummy | remplissage de la jauge d'Impulsion ou de Serment. |
| `zy.hw` | dummy | sur un porteur : demi-largeur mesurée de sa hitbox, en centièmes de bloc (voir seal/measure). |
| `zy.rs` | dummy | sur un porteur : rayon de l'anneau calculé à partir de zy.hw. |
| `zy.off` | dummy | sur un anneau : décalage vertical déjà appliqué, pour ne le recalculer que s'il change. |
| `zy.dorm` | dummy | sur un sceau : ticks restants avant le sommeil quand il est trop loin de son ZyoN. |
| `zy.vy` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.hold` | dummy | ticks pendant lesquels la touche est maintenue. |
| `zy.act` | dummy | action demandée par la touche du pouvoir zy:place (1 poser, 4 accroupi = retirer…). |
| `zy.last` | dummy | dernier sceau choisi, pour y revenir après un échange rapide. |
| `zy.note` | dummy | numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang. |
| `zy.hop` | dummy | sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement). |
| `zy.sig` | dummy | sur un sceau : force du signal, en pourcentage (baisse avec les sauts et la distance). |
| `zy.eff` | dummy | sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr). |
| `zy.mr` | dummy | sur un porteur : résistance magique, tirée de son armure (prédicats zy:mr/*). |
| `zy.charge` | dummy | 1 pendant qu'un toucher chargé est armé. |
| `zy.cmode` | dummy | mode du toucher chargé (1 normal, 2 à travers les blocs…). |
| `zy.dial` | dummy | 1 quand le cadran de sélection des sceaux est ouvert. |
| `zy.con` | dummy | 1 quand la console (menu) est ouverte : la plaque de notification se cache. |
| `zy.chold` | dummy | ticks de maintien du toucher chargé. |
| `zy.pcur` | dummy | page de la console envoyée au HUD. |
| `zy.sigmin` | dummy | sur le ZyoN : signal le plus faible de son réseau, affiché par le HUD. |
| `zy.pready` | dummy | état de l'Impulsion pour le HUD (0 en recharge, 1 prête, 2 Serment possible). |
| `zy.timer` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.flux10` | dummy | Flux ramené sur 10, pour la jauge du HUD. |
| `zy.res10` | dummy | zy.rpct ramené sur 100, pour la jauge. |
| `zy.hold3` | dummy | zy.hold ramené à 3 crans (0, 1 à 10 ticks, 2 à 30 ticks) pour le HUD. |
| `zy.rnd` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.relmul` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.spgiven` | dummy | points d'augmentation déjà donnés. |
| `zy.sppend` | dummy | points d'augmentation à dépenser. |
| `zy.spreset` | dummy | 1 quand l'arbre doit être remis à zéro (points rendus). |
| `zy.sync` | dummy | Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde. |
| `zy.integ` | dummy | sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0. |
| `zy.evt` | dummy | sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…). |
| `zy.evp` | dummy | sur un sceau : phase de l'événement en cours. |
| `zy.evcd` | dummy | sur un sceau : ticks avant le prochain événement possible. |
| `zy.crit` | dummy | 1 quand le Flux est critique (6 ou moins). |
| `zy.sigt` | dummy | sur un sceau : ticks avant le prochain incident de signal (tirage aléatoire 90 à 150). |
| `zy.idle` | dummy | secondes passées avec la Sync à 0 ; la Dérive ne peut être tirée qu'à partir de 60. |
| `zy.ndorm` | dummy | nombre de sceaux en sommeil, pour l'alerte du HUD. |
| `zy.hov` | dummy | nombre de sceaux sous le regard du joueur. |
| `zy.ntot` | dummy | total affiché : sceaux et sources. |
| `zy.view` | dummy | 1 quand le HUD est affiché (0 avec le tag zy.hudoff). |
| `zy.hpcd` | dummy | recharge de l'Impulsion vue à la seconde précédente, pour annoncer « prête ». |
| `zy.hrdy` | dummy | ticks restants de l'annonce « prête ». |
| `zy.leave` | dummy | demande de détachement d'un sceau par son porteur (seal/self_release). |
| `zy.rr2` | dummy | sur un Relais : carré de sa portée, pour comparer les distances sans racine carrée. |
| `zy.lheal` | dummy | 1 quand le pouvoir zy:lifeheal doit soigner le ZyoN (sceau de Vie). |
| `zy.sling` | dummy | 1 quand le pouvoir zy:sling doit propulser le ZyoN (sceau d'Élan). |
| `zy.pid` | dummy | identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id. |
| `zy.reqt` | dummy | heure (en ticks de jeu) de la demande, pour la faire expirer. |
| `zy.req` | dummy | demande de pacte en attente : identifiant (zy.pid) du demandeur. |
| `zy.trust` | dummy | partenaire de confiance : identifiant du pacte. |
| `zy.lb0` | dummy | chiffre des unités de la valeur B affichée. |
| `zy.lb1` | dummy | chiffre des dizaines de la valeur B affichée. |
| `zy.lb2` | dummy | chiffre des centaines de la valeur B affichée. |
| `zy.la0` | dummy | chiffre des unités de la valeur A affichée (le HUD dessine chaque chiffre). |
| `zy.la1` | dummy | chiffre des dizaines de la valeur A affichée. |
| `zy.la2` | dummy | chiffre des centaines de la valeur A affichée. |
| `zy.lop` | dummy | valeur de l'option du sceau affiché. |
| `zy.lmd` | dummy | mode d'affichage du régleur. |
| `zy.lsn` | dummy | nombre de sceaux du porteur visé. |
| `zy.lsi` | dummy | rang du sceau affiché parmi ceux du porteur (1 à zy.lsn). |
| `zy.lpu` | dummy | numéro (zy.uid) du porteur visé, pour savoir si la cible a changé. |
| `zy.lpk` | dummy | lequel des sceaux du porteur visé est affiché. |
| `zy.qtune` | dummy | dernière valeur du régleur envoyée au HUD (cache). |
| `zy.tmode` | dummy | 1 quand le ZyoN tient l'Émetteur en main principale (mode régleur). |
| `zy.tch` | dummy | canaux présents sur le sceau affiché, en bits (1 entrée, 2 sortie, 4 option). |
| `zy.tout` | dummy | valeur de sortie affichée par le régleur. |
| `zy.tin` | dummy | valeur d'entrée affichée par le régleur. |
| `zy.tsel` | dummy | ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…). |
| `zy.mtier` | dummy | niveau de l'Émetteur tenu en main principale (0 = aucun). |
| `zy.lco` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.lci` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.lct` | dummy | type du sceau affiché par le régleur (même numérotation que zy.sel). |
| `zy.lcard` | dummy | carte affichée par le régleur (1 sceau, 2 options du réseau…). |
| `zy.lout` | dummy | brouillon du régleur : sortie du sceau affiché, avant validation. |
| `zy.lin` | dummy | brouillon du régleur : entrée du sceau affiché, avant validation. |
| `zy.ovf` | dummy | Flux de trop accumulé à barre pleine. À 30, le Siphon déborde (type/siphon/overflow). |
| `zy.mgp` | dummy | Élan : vitesse de vol plané de la seconde précédente. |
| `zy.mg` | dummy | sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN. |
| `zy.xg` | dummy | sur un porteur de Transfusion : gain en cours à reverser au ZyoN. |
| `zy.xs` | dummy | sur un porteur de Transfusion : son modificateur, en centièmes (négatif = il perd). |
| `zy.mm` | dummy | sur un porteur d'Élan : mode choisi au régleur (0 à 2). |
| `zy.i6` | dummy | Transfusion : débit d'entrée (0 à 4). |
| `zy.o5` | dummy | Perception : débit de sortie (0 à 4). |
| `zy.o4` | dummy | Altération : débit de sortie (0 à 4). |
| `zy.i4` | dummy | Altération : débit d'entrée (0 à 4). |
| `zy.o3` | dummy | Élan : débit de sortie (0 à 4). |
| `zy.i3` | dummy | Élan : débit d'entrée (0 à 4). |
| `zy.o1` | dummy | Vie : débit de sortie (0 à 4). |
| `zy.i1` | dummy | Vie : débit d'entrée (0 à 4). |
| `zy.i0` | dummy | Siphon : débit d'entrée (0 à 4). |
| `zy.qtle` | dummy | arc haut-gauche : fin déjà envoyée (le client anime l'arc seul). |
| `zy.qtlm` | dummy | arc haut-gauche : durée totale déjà envoyée. |
| `zy.qtla` | dummy | arc haut-gauche : 1 quand une animation est en cours. |
| `zy.qringe` | dummy | anneau du HUD : fin déjà envoyée. |
| `zy.qringm` | dummy | anneau du HUD : durée totale déjà envoyée. |
| `zy.qringa` | dummy | anneau du HUD : 1 quand une animation est en cours. |
| `zy.qplt` | dummy | 1 quand la plaque de notification est visible. |
| `zy.qplw` | dummy | largeur de la plaque envoyée au HUD. |
| `zy.mprev` | dummy | zy.msg déjà affiché, pour ne relancer l'animation que sur une nouvelle notification. |
| `zy.nage` | dummy | âge en ticks de la plaque de notification. |
| `zy.nlast` | dummy | zy.note déjà affichée. |
| `zy.conpg` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.conpt` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.use` | minecraft.used:minecraft.warped_fungus_on_a_stick | clics droits avec un champignon biscornu sur bâton (l'objet de base de l'Émetteur). |
| `zy.qemit` | dummy | dernier état de l'Émetteur envoyé au HUD (cache). |
| `zy.pstep` | dummy | sur un paquet en vol : pas restants avant qu'il s'éteigne. |
| `zy.ehit` | dummy | 1 quand un paquet a touché, posé par le pouvoir zy:emitter. |
| `zy.ecd` | dummy | ticks écoulés depuis le dernier paquet rechargé. |
| `zy.epk` | dummy | paquets chargés dans l'Émetteur. |
| `zy.etier` | dummy | niveau de l'Émetteur tenu en main secondaire (0 = aucun, 1 à 4 = Mk I à IV). |
| `zy.qring` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.qtl` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.qtr` | dummy | valeur du chrono haut-droite déjà envoyée au HUD (cache). |
| `zy.qbl` | dummy | valeur du chrono bas-gauche déjà envoyée au HUD (cache). |
| `zy.qbr` | dummy | valeur du chrono bas-droite déjà envoyée au HUD (cache). |
| `zy.qfx` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.alert` | dummy | alerte du HUD : 0 aucune, 1 sceau en sommeil, 2 sceau survolé, 3 Flux critique. |
| `zy.mode` | dummy | état central du HUD : 0 normal, 1 Impulsion, 2 Serment, 3 verrou. |
| `zy.hsec` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.n0` | dummy | nombre de sceaux de type 0 (Siphon) posés par ce ZyoN. |
| `zy.n1` | dummy | nombre de sceaux de type 1 (Vie) posés par ce ZyoN. |
| `zy.n2` | dummy | nombre de sceaux de type 2 (Relais) posés par ce ZyoN. |
| `zy.n3` | dummy | nombre de sceaux de type 3 (Élan) posés par ce ZyoN. |
| `zy.n4` | dummy | nombre de sceaux de type 4 (Altération) posés par ce ZyoN. |
| `zy.n5` | dummy | nombre de sceaux de type 5 (Perception) posés par ce ZyoN. |
| `zy.n6` | dummy | nombre de sceaux de type 6 (Transfusion) posés par ce ZyoN. |
| `zy.n7` | dummy | nombre de sceaux de type 7 (Ancre) posés par ce ZyoN. |
| `zy.n8` | dummy | nombre de sceaux de type 8 (Perception (mode Révéler, ancien sceau Révéler)) posés par ce ZyoN. |
| `zy.p0` | dummy | ancienne option, seulement remise à sa valeur par défaut (rcon/defaults). |
| `zy.p1` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.p2` | dummy | ancienne option, seulement remise à sa valeur par défaut (rcon/defaults). |
| `zy.p3` | dummy | option du réseau, Vie : 0 liée (tu envoies et tu reçois), 1 isolée = sens unique (tu envoies tes blessures, tu ne reçois rien). |
| `zy.p4` | dummy | inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all). |
| `zy.p5` | dummy | ancienne option, seulement remise à sa valeur par défaut (rcon/defaults). |
| `zy.p6` | dummy | option du réseau, Altération : 0 néfastes, 1 bénéfiques, 2 tous les effets. |
| `zy.p7` | dummy | ancienne option, seulement remise à sa valeur par défaut (rcon/defaults). |
| `zy.p12` | dummy | option du réseau, portée du Relais : 0 50 %, 1 75 %, 2 100 %. |
| `zy.p13` | dummy | ancienne option, seulement remise à sa valeur par défaut (rcon/defaults). |
| `zy.p14` | dummy | ancienne option, seulement remise à sa valeur par défaut (rcon/defaults). |
| `zy.p15` | dummy | option du réseau, Ancre : 0 rappel, 1 échange. |
| `zy.p16` | dummy | verrou de surcharge : 1 interdit de dépasser le plafond. |
| `zy.a0` | dummy | augmentation « Tampon de Flux » : rang acheté (0 = non prise). |
| `zy.a1` | dummy | augmentation « Régulateur thermique » : rang acheté (0 = non prise). |
| `zy.a2` | dummy | augmentation « Brouilleur » : rang acheté (0 = non prise). |
| `zy.a3` | dummy | augmentation « Disjoncteur » : rang acheté (0 = non prise). |
| `zy.a4` | dummy | augmentation « Antenne » : rang acheté (0 = non prise). |
| `zy.a5` | dummy | augmentation « Bande passante » : rang acheté (0 = non prise). |
| `zy.a6` | dummy | augmentation « Amplificateur » : rang acheté (0 = non prise). |
| `zy.a7` | dummy | augmentation « Redondance » : rang acheté (0 = non prise). |
| `zy.a8` | dummy | augmentation « Siphon haut débit » : rang acheté (0 = non prise). |
| `zy.a9` | dummy | augmentation « Lien vital » : rang acheté (0 = non prise). |
| `zy.a10` | dummy | augmentation « Contact à distance » : rang acheté (0 = non prise). |
| `zy.a11` | dummy | augmentation « Charge persistante » : rang acheté (0 = non prise). |
| `zy.a12` | dummy | augmentation « Impulsion rapide » : rang acheté (0 = non prise). |
| `zy.a13` | dummy | augmentation « Serment stable » : rang acheté (0 = non prise). |
| `zy.a14` | dummy | augmentation « Pare-feu » : rang acheté (0 = non prise). |
| `zy.death` | deathCount | compteur de morts de Minecraft (critère deathCount). Passe à 1 quand le joueur meurt. |
| `zy.cfg` | trigger | /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…). |
| `zy.mpage` | dummy | page de la console à ouvrir. |
| `zy.slot` | dummy | multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg. |
| `zy.dnt` | dummy | ticks restants du message « plus de place ZyoN ». |
| `zy.mate` | dummy | zy.pid du partenaire de pacte. |
| `zy.mid` | dummy | équipe : numéro de la paire de partenaires. |
| `zy.fsh` | dummy | équipe : compteur pour le partage de Flux une seconde sur deux. |
| `zy.hkp` | dummy | piratage d'un sceau ennemi : progression en ticks. |
| `zy.hku` | dummy | piratage : numéro (zy.uid) de la cible, pour repartir de zéro si elle change. |
| `zy.ct` | dummy | contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…). |
| `zy.ctp` | dummy | contrat du jour : progression du joueur. |
| `zy.ctd` | dummy | contrat du jour : 1 quand il est rempli. |
| `zy.ctday` | dummy | jour du contrat suivi par ce joueur ; s'il diffère de #cday, on repart à zéro. |
| `zy.lbo` | dummy | lien durable : zy.pid du ZyoN auquel ce joueur est lié. |
| `zy.lres` | dummy | lien durable : secondes passées près du ZyoN lié. |
| `zy.lbl` | dummy | lien durable : niveau atteint (0 à 2). |
| `zy.rvt` | dummy | réaction Révéler : secondes restantes de la révélation. |
| `zy.tpk` | dummy | réaction Ancre : 1 quand la position de l'entité est mémorisée. |
| `zy.tpx` | dummy | réaction Ancre : X mémorisé. |
| `zy.tpy` | dummy | réaction Ancre : Y mémorisé. |
| `zy.tpz` | dummy | réaction Ancre : Z mémorisé. |
| `zy.tpt` | dummy | réaction Ancre : ticks de protection après une téléportation détectée. |
| `zy.stol` | dummy | boss Dérive : sceaux volés par le boss à ce joueur. |
| `zy.bft` | dummy | boss Dérive : ticks de recharge entre deux attaques. |
| `zy.gld` | dummy | 1 quand le joueur plane avec des élytres (FallFlying). |
| `zy.prof` | dummy | profil d'Émetteur choisi (1 à 3, 0 = aucun). |
| `zy.pf10` | dummy | profil d'Émetteur n° 1, réglage n° 0 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf11` | dummy | profil d'Émetteur n° 1, réglage n° 1 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf12` | dummy | profil d'Émetteur n° 1, réglage n° 2 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf13` | dummy | profil d'Émetteur n° 1, réglage n° 3 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf14` | dummy | profil d'Émetteur n° 1, réglage n° 4 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf15` | dummy | profil d'Émetteur n° 1, réglage n° 5 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf16` | dummy | profil d'Émetteur n° 1, réglage n° 6 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf17` | dummy | profil d'Émetteur n° 1, réglage n° 7 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf18` | dummy | profil d'Émetteur n° 1, réglage n° 8 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf20` | dummy | profil d'Émetteur n° 2, réglage n° 0 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf21` | dummy | profil d'Émetteur n° 2, réglage n° 1 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf22` | dummy | profil d'Émetteur n° 2, réglage n° 2 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf23` | dummy | profil d'Émetteur n° 2, réglage n° 3 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf24` | dummy | profil d'Émetteur n° 2, réglage n° 4 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf25` | dummy | profil d'Émetteur n° 2, réglage n° 5 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf26` | dummy | profil d'Émetteur n° 2, réglage n° 6 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf27` | dummy | profil d'Émetteur n° 2, réglage n° 7 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf28` | dummy | profil d'Émetteur n° 2, réglage n° 8 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf30` | dummy | profil d'Émetteur n° 3, réglage n° 0 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf31` | dummy | profil d'Émetteur n° 3, réglage n° 1 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf32` | dummy | profil d'Émetteur n° 3, réglage n° 2 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf33` | dummy | profil d'Émetteur n° 3, réglage n° 3 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf34` | dummy | profil d'Émetteur n° 3, réglage n° 4 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf35` | dummy | profil d'Émetteur n° 3, réglage n° 5 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf36` | dummy | profil d'Émetteur n° 3, réglage n° 6 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf37` | dummy | profil d'Émetteur n° 3, réglage n° 7 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.pf38` | dummy | profil d'Émetteur n° 3, réglage n° 8 mémorisé (copié dans les canaux par multi/prof/set). |
| `zy.ok` | trigger | /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable). |
| `zy.dbg` | dummy | affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs. |
| `zy.rtg` | dummy | 1 si le toucher à travers vise bien une cible. |
| `zy.drf` | dummy | 1 pendant une Dérive de Sync (déclenchée au hasard, voir core/drift_roll). |
| `zy.dcd` | dummy | secondes de répit après une Dérive : aucune nouvelle Dérive avant 0 (180 s). |
| `zy.dtm` | dummy | durée en secondes de la Dérive en cours (rappel à 30 s). |
| `zy.adot` | dummy | point de visée : 1 = masqué, sinon affiché pendant la visée (/trigger zy.cfg set 9). |
| `zy.pr2` | dummy | Empreinte n° 2 (Relais) : 1 si obtenue. Elle débloque ce sceau. |
| `zy.pr3` | dummy | Empreinte n° 3 (Élan) : 1 si obtenue. Elle débloque ce sceau. |
| `zy.pr4` | dummy | Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau. |
| `zy.pr5` | dummy | Empreinte n° 5 (Perception) : 1 si obtenue. Elle débloque ce sceau. |
| `zy.pr6` | dummy | Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau. |
| `zy.pr7` | dummy | Empreinte n° 7 (Ancre) : 1 si obtenue. Elle débloque ce sceau. |
| `zy.prn` | dummy | nombre d'Empreintes obtenues. |
| `zy.hlt` | dummy | Empreinte de la Transfusion : dixièmes de PV soignés aux alliés (1000 = une trace, remis à 0 ensuite). |
| `zy.dkt` | dummy | Empreinte de la Perception : secondes passées dans le noir. |
| `zy.dvn` | dummy | Empreinte de l'Ancre : 1 après une visite du Nether. |
| `zy.dve` | dummy | Empreinte de l'Ancre : 1 après une visite de l'End. |
| `zy.mvt` | dummy | Empreinte de l'Élan : secondes d'affilée à grande vitesse. |
| `zy.ept` | dummy | perle lancée : secondes avant de vérifier la distance parcourue. |
| `zy.epx` | dummy | perle lancée : X de départ. |
| `zy.epz` | dummy | perle lancée : Z de départ. |
| `zy.rlt` | dummy | Empreinte du Relais : secondes d'affilée avec 2 porteurs à 48+ blocs de toi et l'un de l'autre. |
| `zy.pwt` | dummy | palier + 1 auquel le joueur a déjà été prévenu que son signal est trop faible pour une trace (0 = jamais). |
| `zy.pcg` | dummy | secondes de jeu avant qu'une nouvelle trace, de n'importe quelle Empreinte, puisse compter (3600 après chaque trace). |
| `zy.pgw` | dummy | 1 si le joueur a déjà été prévenu que le réseau écoute encore (remis à 0 à chaque trace). |
| `zy.avv` | dummy | 1 quand la migration des étapes d'aventure a été faite. |
| `zy.avn` | dummy | palier où le joueur a déjà été prévenu que sa Résonance est plafonnée (0 = à revérifier). |
| `zy.av2` | dummy | étape d'aventure n° 2 (sous la couche 0) : 1 si atteinte. Elle ouvre le palier 2. |
| `zy.av3` | dummy | étape d'aventure n° 3 (Nether) : 1 si atteinte. Elle ouvre le palier 3. |
| `zy.av4` | dummy | étape d'aventure n° 4 (forteresse ou bastion) : 1 si atteinte. Elle ouvre le palier 4. |
| `zy.av5` | dummy | étape d'aventure n° 5 (fort) : 1 si atteinte. Elle ouvre le palier 5. |
| `zy.av6` | dummy | étape d'aventure n° 6 (dragon ou cité de l'End) : 1 si atteinte. Elle ouvre le palier 6. |
| `zy.av7` | dummy | étape d'aventure n° 7 (Wither ou cité antique) : 1 si atteinte. Elle ouvre le palier 7. |
| `zy.qx2` | dummy | Empreinte n° 2 (Relais) : X de la dernière trace. |
| `zy.qx3` | dummy | Empreinte n° 3 (Élan) : X de la dernière trace. |
| `zy.qx4` | dummy | Empreinte n° 4 (Altération) : X de la dernière trace. |
| `zy.qx5` | dummy | Empreinte n° 5 (Perception) : X de la dernière trace. |
| `zy.qx6` | dummy | Empreinte n° 6 (Transfusion) : X de la dernière trace. |
| `zy.qx7` | dummy | Empreinte n° 7 (Ancre) : X de la dernière trace. |
| `zy.qz2` | dummy | Empreinte n° 2 (Relais) : Z de la dernière trace. |
| `zy.qz3` | dummy | Empreinte n° 3 (Élan) : Z de la dernière trace. |
| `zy.qz4` | dummy | Empreinte n° 4 (Altération) : Z de la dernière trace. |
| `zy.qz5` | dummy | Empreinte n° 5 (Perception) : Z de la dernière trace. |
| `zy.qz6` | dummy | Empreinte n° 6 (Transfusion) : Z de la dernière trace. |
| `zy.qz7` | dummy | Empreinte n° 7 (Ancre) : Z de la dernière trace. |
| `zy.qd2` | dummy | Empreinte n° 2 (Relais) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End). |
| `zy.qd3` | dummy | Empreinte n° 3 (Élan) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End). |
| `zy.qd4` | dummy | Empreinte n° 4 (Altération) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End). |
| `zy.qd5` | dummy | Empreinte n° 5 (Perception) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End). |
| `zy.qd6` | dummy | Empreinte n° 6 (Transfusion) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End). |
| `zy.qd7` | dummy | Empreinte n° 7 (Ancre) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End). |
| `zy.qw2` | dummy | Empreinte n° 2 (Relais) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche. |
| `zy.qw3` | dummy | Empreinte n° 3 (Élan) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche. |
| `zy.qw4` | dummy | Empreinte n° 4 (Altération) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche. |
| `zy.qw5` | dummy | Empreinte n° 5 (Perception) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche. |
| `zy.qw6` | dummy | Empreinte n° 6 (Transfusion) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche. |
| `zy.qw7` | dummy | Empreinte n° 7 (Ancre) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche. |
| `zy.pt2` | dummy | Empreinte n° 2 (Relais) : traces déjà enregistrées (3 donnent l'Empreinte). |
| `zy.pt3` | dummy | Empreinte n° 3 (Élan) : traces déjà enregistrées (3 donnent l'Empreinte). |
| `zy.pt4` | dummy | Empreinte n° 4 (Altération) : traces déjà enregistrées (3 donnent l'Empreinte). |
| `zy.pt5` | dummy | Empreinte n° 5 (Perception) : traces déjà enregistrées (3 donnent l'Empreinte). |
| `zy.pt6` | dummy | Empreinte n° 6 (Transfusion) : traces déjà enregistrées (3 donnent l'Empreinte). |
| `zy.pt7` | dummy | Empreinte n° 7 (Ancre) : traces déjà enregistrées (3 donnent l'Empreinte). |
| `zy.pc2` | dummy | Empreinte n° 2 (Relais) : secondes avant qu'une nouvelle trace puisse compter. |
| `zy.pc3` | dummy | Empreinte n° 3 (Élan) : secondes avant qu'une nouvelle trace puisse compter. |
| `zy.pc4` | dummy | Empreinte n° 4 (Altération) : secondes avant qu'une nouvelle trace puisse compter. |
| `zy.pc5` | dummy | Empreinte n° 5 (Perception) : secondes avant qu'une nouvelle trace puisse compter. |
| `zy.pc6` | dummy | Empreinte n° 6 (Transfusion) : secondes avant qu'une nouvelle trace puisse compter. |
| `zy.pc7` | dummy | Empreinte n° 7 (Ancre) : secondes avant qu'une nouvelle trace puisse compter. |
| `zy.disc` | dummy | nombre de découvertes (biomes rares et structures). |
| `zy.sdim` | dummy | usure du Siphon, en pour cent : réduit la Résonance qu'il donne. |
| `zy.sst` | dummy | secondes d'affilée à siphonner. |
| `zy.sid` | dummy | secondes d'affilée sans siphonner. |
| `zy.sgs` | dummy | Résonance venue du Siphon pendant la minute. |
| `zy.sact` | dummy | 1 si le Siphon a donné du Flux pendant cette seconde. |
| `zy.rlast` | dummy | Résonance relevée à la minute précédente. |
| `zy.khl` | dummy | clef Écho vital : soin à rendre au ZyoN (127 au plus, lu par le pouvoir zy:prog/keyheal). |
| `zy.pch` | dummy | clef Surcharge : 1 quand une charge est en réserve. |
| `zy.prv` | dummy | 1 quand la migration vers les Empreintes a déjà été faite. |
| `zy.trv` | dummy | remboursement de l'ancien arbre : 1 étape 1 faite, 2 terminé. |
| `zy.a15` | dummy | augmentation « clef Écho vital » : rang acheté (0 = non prise). |
| `zy.a16` | dummy | augmentation « clef Champ de contention » : rang acheté (0 = non prise). |
| `zy.a17` | dummy | augmentation « clef Surcharge » : rang acheté (0 = non prise). |
| `zy.mva` | minecraft.custom:minecraft.aviate_one_cm | distance en élytres depuis la dernière seconde (en cm). |
| `zy.mvh` | minecraft.custom:minecraft.horse_one_cm | distance à cheval depuis la dernière seconde (en cm). |
| `zy.mvb` | minecraft.custom:minecraft.boat_one_cm | distance en bateau depuis la dernière seconde (en cm). |
| `zy.mvm` | minecraft.custom:minecraft.minecart_one_cm | distance en wagonnet depuis la dernière seconde (en cm). |
| `zy.mvs` | minecraft.custom:minecraft.sprint_one_cm | distance en sprint depuis la dernière seconde (en cm). |
| `zy.pearl` | minecraft.used:minecraft.ender_pearl | perles de l'Ender lancées (critère minecraft.used). |

## Constantes (joueurs factices de `zy.tmp`)

Minecraft ne multiplie et ne divise un score que par un autre score. Pour diviser par 10, on crée donc une fois pour toutes un joueur factice `#10` qui vaut 10 dans `zy.tmp`, puis on écrit `scoreboard players operation #x zy.tmp /= #10 zy.tmp`. Les noms qui commencent par `#` n'apparaissent jamais dans la liste des joueurs.

| Nom | Rôle |
|---|---|
| `#10` | constante 10 : diviser ou multiplier par 10 (dixièmes, chiffres du HUD). |
| `#100` | constante 100 : passer en pourcentage. |
| `#m1` | constante −1 : changer le signe (valeur absolue d'un écart). |
| `#k5` | constante 5 : multiplicateur des gains et modulo 5. |
| `#k4` | constante 4 : diviser par 4 (canaux de 0 à 4, bits des options). |
| `#k20` | constante 20 : modulo 20 (ticks dans une seconde). |
| `#20` | constante 20 : ticks par seconde. |
| `#60` | constante 60 : secondes par minute (contrats chronométrés). |
| `#k8` | constante 8 : modulo 8 (8 sceaux, 8 phases d'animation). |
| `#2` | constante 2 : lire un bit (division et modulo par 2). |
| `#1m` | constante 1 000 000 : garder les six derniers chiffres de l'heure du jeu. |
| `#80` | constante 80 : diviser par 80 (conversion de durée du régleur). |

## Tags d'entité

| Tag | Porté par | Rôle |
|---|---|---|
| `zy.z` | joueur | a l'origine ZyoN. C'est le filtre de base de presque toutes les boucles. |
| `zy.cur` | joueur | le ZyoN « en cours » entre core/begin et core/end. Les fonctions écrivent @a[tag=zy.cur,limit=1] pour le retrouver. |
| `zy.owned` | entité | porte au moins un sceau du ZyoN en cours (posé par core/begin, retiré par core/end). |
| `zy.mine` | entité | comme zy.owned, mais seulement les sceaux actifs (pas en sommeil). |
| `zy.tgt` | entité | la cible visée par le ZyoN pendant ce tick (voir aim/*). |
| `zy.iso` | joueur | le ZyoN en cours a choisi la Vie isolée (option p3). |
| `zy.m` | entité | porte au moins un sceau, quel que soit son propriétaire. |
| `zy.s0 … zy.s8` | entité | porte un sceau de ce type (0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre, 8 Révéler). |
| `zy.dormant` | entité | ses sceaux dorment : trop loin de leur ZyoN, ils ne font plus rien. |
| `zy.ring` | text_display | un anneau visuel de sceau autour d'un porteur. |
| `zy.ringhost` | entité | porte des anneaux visuels. |
| `zy.ringnew` | text_display | anneau qui vient d'être créé, à placer. |
| `zy.dying` | text_display | anneau en train de disparaître (animation d'éclatement). |
| `zy.hidden` | text_display | anneau caché (porteur invisible ou trop loin). |
| `zy.linked` | entité | marque temporaire : l'anneau a retrouvé son porteur. |
| `zy.mountme` | text_display | anneau à monter sur un joueur (en attente). |
| `zy.mounthost` | joueur | porteur qui doit recevoir ses anneaux en attente. |
| `zy.live` | entité | sceau joint au réseau pendant la propagation (network/*). |
| `zy.self` | entité | le sceau en cours de traitement dans une boucle du réseau. |
| `zy.up` | entité | le maillon suivant vers le ZyoN, pour tracer le câble. |
| `zy.viarel` | entité | joint au réseau par un Relais. |
| `zy.viapkt` | entité | sceau posé par un paquet d'Émetteur et pas par le toucher. |
| `zy.resist` | entité | sa résistance magique (zy.mr) bloque l'effet ce coup-ci. |
| `zy.reject` | entité | sa résistance magique refuse la pose d'un sceau. |
| `zy.pkt` | marker | un paquet d'Émetteur en vol. |
| `zy.pcand` | entité | touchée par un paquet : candidate, la plus proche devient zy.ptgt. |
| `zy.ptgt` | entité | cible choisie par le paquet. |
| `zy.lsel` | entité | le porteur affiché par le régleur. |
| `zy.tun` | entité | porteur visible au régleur (ses sceaux appartiennent au ZyoN ou à son partenaire). |
| `zy.tunm` | entité | porteur d'un sceau du partenaire d'équipe, ajouté au régleur. |
| `zy.tunx` | entité | porteur d'un sceau ennemi, visible au régleur en mode PvP (piratage). |
| `zy.hkt` | entité | cible d'un piratage en cours. |
| `zy.arx` | entité | touchée par l'Altération pendant cette seconde. |
| `zy.asrc` | entité | source d'effets pour l'Altération. |
| `zy.lit` | entité | enflammée par l'Altération (pour éteindre ensuite). |
| `zy.src` | entité | source du soin pendant une propagation de Vie. |
| `zy.hb1 … zy.hb128` | entité | bits du soin de Vie : le soin est découpé en puissances de 2 pour l'appliquer avec des effets fixes. |
| `zy.mq1 … zy.mq4` | entité | Élan en poussée, cran 1 à 4. |
| `zy.mp1 … zy.mp4` | entité | Élan en traction, cran 1 à 4. |
| `zy.glide` | joueur | plane en élytres (réaction d'Élan). |
| `zy.slingme` | joueur | à propulser par le pouvoir zy:sling. |
| `zy.fxt` | entité | sceau du ZyoN en cours pendant un effet visuel. |
| `zy.ghosted` | entité | effacée par la Perception : invisible pour les autres. |
| `zy.holdp` | joueur | la touche du pouvoir est tenue. |
| `zy.conp` | joueur | la touche de la console vient d'être pressée. |
| `zy.hudoff` | joueur | a caché son HUD. |
| `zy.rcs` | joueur | le toucher à distance a trouvé une cible. |
| `zy.deny` | joueur | a choisi l'origine sans place libre : l'écran d'origine sera rouvert. |
| `zy.nm` | item_display | tête de joueur temporaire, pour lire le pseudo (slots/name). |
| `zy.pactme` | joueur | le joueur qui répond au pacte. |
| `zy.pme` | joueur | le joueur en cours dans la formation des paires d'équipe. |
| `zy.mfx` | joueur | partenaire proche qui reçoit le partage de Flux. |
| `zy.ctm` | joueur | partenaire proche qui profite du contrat rempli. |
| `zy.bme` | joueur | vient de prêter le lien durable. |
| `zy.far` | entité | s'est éloignée d'un coup (réaction d'Ancre). |
| `zy.xtp` | entité | vient d'être téléportée : réaction d'Ancre en cours. |
| `zy.xfire` | entité | résiste au feu (réaction d'Altération). |
| `zy.revd` | entité | révélée (contour lumineux) pour quelques secondes. |
| `zy.dboss` | entité | le boss Dérive. |
| `zy.bfight` | joueur | participe au combat contre la Dérive. |
| `zy.stc` | entité | sceau que la Dérive peut voler. |
| `zy.stl` | entité | sceau volé par la Dérive. |
| `zy.stme` | joueur | victime en cours d'un vol de sceau. |
| `zy.adv` | joueur | ses progrès ont été préparés (adv/init). |
| `zy.trn` | joueur | attend le remboursement de l'ancien arbre. |
| `zy.debug` | joueur | voit le tableau de debug. |
| `zy.dbg` | entité | entité de test créée par une commande debug/*. |

## Stockages (`data storage`)

| Stockage | Rôle |
|---|---|
| `zy:m` | mémoire de travail générale. `f` couleur d'un effet, `dec.s` nombre à virgule mis en texte, `ring` réglages d'anneau, `b` et `r` arguments de macros, `pact` et `boss` états du multijoueur. |
| `zy:alt` | Altération. `fx` copie la liste des effets du porteur, `e` est l'effet traité (on retire fx[0] à chaque tour : c'est la façon d'itérer sur une liste NBT), `cat` classe chaque effet (1 néfaste, 2 bénéfique, 3 ignoré : présages et effets instantanés), `a` l'effet à appliquer. |
| `zy:slots` | multijoueur. `names` liste les pseudos qui occupent une place, `e.n` le pseudo lu par l'astuce de la tête de joueur. |
