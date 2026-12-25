#> zy:load
#
# Lancée au chargement du pack et à chaque /reload (tag #minecraft:load). Crée tous les scores, pose les
# constantes de calcul et prépare les stockages. Chaque score est expliqué juste au-dessus de sa ligne. Les
# sections ont été ajoutées par plusieurs générateurs successifs, d'où leur ordre et quelques lignes répétées
# (sans effet : poser deux fois la même valeur ne change rien).
#
# Appelée par : #minecraft:load

# Tous les scores du pack sont créés ici. « objectives add » ne fait rien si le score existe déjà : relancer
# /reload est donc sans danger. Chaque score est expliqué par la ligne juste au-dessus.
# zy.id : identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
scoreboard objectives add zy.id dummy
# zy.owner : sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
scoreboard objectives add zy.owner dummy
# zy.uid : numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
scoreboard objectives add zy.uid dummy
# zy.sel : sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.
scoreboard objectives add zy.sel dummy
# zy.res : Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
scoreboard objectives add zy.res dummy
# zy.tier : palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
scoreboard objectives add zy.tier dummy
# zy.tierold : palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée.
scoreboard objectives add zy.tierold dummy
# zy.cap : nombre maximal de sceaux actifs autorisé par le palier.
scoreboard objectives add zy.cap dummy
# zy.range : portée de pose en blocs.
scoreboard objectives add zy.range dummy
# zy.rate : pourcentage de transfert par seconde des sceaux.
scoreboard objectives add zy.rate dummy
# zy.mul : multiplicateur de puissance (en dixièmes : 10 = ×1).
scoreboard objectives add zy.mul dummy
# zy.blast : puissance de l'explosion de surcharge selon le palier.
scoreboard objectives add zy.blast dummy
# zy.hp : sur un porteur de Vie : ses PV relevés à la seconde précédente.
scoreboard objectives add zy.hp dummy
# zy.dmg : sur un porteur de Vie : PV perdus depuis la seconde précédente.
scoreboard objectives add zy.dmg dummy
# zy.acc : accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.
scoreboard objectives add zy.acc dummy
# zy.gain : Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine.
scoreboard objectives add zy.gain dummy
# zy.cost : Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.
scoreboard objectives add zy.cost dummy
# zy.alive : battement de cœur : remis à 40 par le pouvoir zy:engine, décompté chaque tick. À 0, l'origine est perdue.
scoreboard objectives add zy.alive dummy
# zy.tmp : brouillon de calcul partagé. Ses « joueurs » sont des noms factices commençant par # (#v, #x, #r…) : invisibles dans la liste des joueurs, ils servent de variables. Une valeur de zy.tmp ne vaut que pendant la fonction qui l'a posée.
scoreboard objectives add zy.tmp dummy
# zy.count : nombre de sceaux actifs posés par ce ZyoN.
scoreboard objectives add zy.count dummy
# zy.siphons : nombre de sources de Siphon actives.
scoreboard objectives add zy.siphons dummy
# zy.stack : sur une entité : nombre de sceaux qu'elle porte (4 au plus).
scoreboard objectives add zy.stack dummy
# zy.drained : sur une source : 1 quand elle est épuisée.
scoreboard objectives add zy.drained dummy
# zy.given : sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder.
scoreboard objectives add zy.given dummy
# zy.over : 1 quand le ZyoN est en surcharge (plus de sceaux que son plafond).
scoreboard objectives add zy.over dummy
# zy.pulse : Impulsion : ticks restants de l'effet en cours.
scoreboard objectives add zy.pulse dummy
# zy.oath : Serment : secondes restantes de l'effet en cours.
scoreboard objectives add zy.oath dummy
# zy.lock : verrou de surcharge : ticks pendant lesquels poser un sceau est interdit.
scoreboard objectives add zy.lock dummy
# zy.msg : notification en cours, côté HUD : numéro du message affiché.
scoreboard objectives add zy.msg dummy
# zy.pulsecd : Impulsion : ticks restants avant de pouvoir la relancer.
scoreboard objectives add zy.pulsecd dummy
# zy.esskeep : Transfusion : ticks restants des bonus gardés après le retrait du sceau.
scoreboard objectives add zy.esskeep dummy
# zy.mom : 1 quand un bonus d'Élan est appliqué au ZyoN.
scoreboard objectives add zy.mom dummy
# zy.sec : compteur de ticks propre au ZyoN, pour découper son travail en demi-secondes et secondes.
scoreboard objectives add zy.sec dummy
# zy.food : Flux du ZyoN : c'est sa barre de faim (foodLevel), de 0 à 20.
scoreboard objectives add zy.food dummy
# zy.t : horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute.
scoreboard objectives add zy.t dummy
# zy.earm : Transfusion : bonus d'armure appliqué (en points).
scoreboard objectives add zy.earm dummy
# zy.espd : Transfusion : bonus de vitesse appliqué.
scoreboard objectives add zy.espd dummy
# zy.eatk : Transfusion : bonus d'attaque appliqué.
scoreboard objectives add zy.eatk dummy
# zy.ehp : Transfusion : bonus de PV max appliqué.
scoreboard objectives add zy.ehp dummy
# zy.layer : sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).
scoreboard objectives add zy.layer dummy
# zy.stype : sur un sceau : son type (même numérotation que zy.sel).
scoreboard objectives add zy.stype dummy
# zy.spin : sur un anneau : angle de rotation, avancé chaque seconde.
scoreboard objectives add zy.spin dummy
# zy.age : sur un anneau ou un effet : âge ou durée restante en ticks.
scoreboard objectives add zy.age dummy
# zy.rpct : progression vers le palier suivant, en pour mille.
scoreboard objectives add zy.rpct dummy
# zy.lpct : remplissage de la jauge de sceaux, en pour cent du plafond.
scoreboard objectives add zy.lpct dummy
# zy.ppct : remplissage de la jauge d'Impulsion ou de Serment.
scoreboard objectives add zy.ppct dummy
# zy.hw : sur un porteur : demi-largeur mesurée de sa hitbox, en centièmes de bloc (voir seal/measure).
scoreboard objectives add zy.hw dummy
# zy.rs : sur un porteur : rayon de l'anneau calculé à partir de zy.hw.
scoreboard objectives add zy.rs dummy
# zy.off : sur un anneau : décalage vertical déjà appliqué, pour ne le recalculer que s'il change.
scoreboard objectives add zy.off dummy
# zy.dorm : sur un sceau : ticks restants avant le sommeil quand il est trop loin de son ZyoN.
scoreboard objectives add zy.dorm dummy
# zy.vy : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.vy dummy
# zy.hold : ticks pendant lesquels la touche est maintenue.
scoreboard objectives add zy.hold dummy
# zy.act : action demandée par la touche du pouvoir zy:place (1 poser, 4 accroupi = retirer…).
scoreboard objectives add zy.act dummy
# zy.last : dernier sceau choisi, pour y revenir après un échange rapide.
scoreboard objectives add zy.last dummy
# zy.note : numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
scoreboard objectives add zy.note dummy
# zy.hop : sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).
scoreboard objectives add zy.hop dummy
# zy.sig : sur un sceau : force du signal, en pourcentage (baisse avec les sauts et la distance).
scoreboard objectives add zy.sig dummy
# zy.eff : sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
scoreboard objectives add zy.eff dummy
# zy.mr : sur un porteur : résistance magique, tirée de son armure (prédicats zy:mr/*).
scoreboard objectives add zy.mr dummy
# zy.charge : 1 pendant qu'un toucher chargé est armé.
scoreboard objectives add zy.charge dummy
# zy.cmode : mode du toucher chargé (1 normal, 2 à travers les blocs…).
scoreboard objectives add zy.cmode dummy
# zy.dial : 1 quand le cadran de sélection des sceaux est ouvert.
scoreboard objectives add zy.dial dummy
# zy.con : 1 quand la console (menu) est ouverte : la plaque de notification se cache.
scoreboard objectives add zy.con dummy
# zy.chold : ticks de maintien du toucher chargé.
scoreboard objectives add zy.chold dummy
# zy.pcur : page de la console envoyée au HUD.
scoreboard objectives add zy.pcur dummy
# zy.sigmin : sur le ZyoN : signal le plus faible de son réseau, affiché par le HUD.
scoreboard objectives add zy.sigmin dummy
# zy.pready : état de l'Impulsion pour le HUD (0 en recharge, 1 prête, 2 Serment possible).
scoreboard objectives add zy.pready dummy
# zy.timer : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.timer dummy
# zy.flux10 : Flux ramené sur 10, pour la jauge du HUD.
scoreboard objectives add zy.flux10 dummy
# zy.res10 : zy.rpct ramené sur 100, pour la jauge.
scoreboard objectives add zy.res10 dummy
# zy.hold3 : zy.hold ramené à 3 crans (0, 1 à 10 ticks, 2 à 30 ticks) pour le HUD.
scoreboard objectives add zy.hold3 dummy
# zy.rnd : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.rnd dummy
# zy.relmul : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.relmul dummy
# zy.spgiven : points d'augmentation déjà donnés.
scoreboard objectives add zy.spgiven dummy
# zy.sppend : points d'augmentation à dépenser.
scoreboard objectives add zy.sppend dummy
# zy.spreset : 1 quand l'arbre doit être remis à zéro (points rendus).
scoreboard objectives add zy.spreset dummy
# zy.sync : Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
scoreboard objectives add zy.sync dummy
# zy.integ : sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.
scoreboard objectives add zy.integ dummy
# zy.evt : sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).
scoreboard objectives add zy.evt dummy
# zy.evp : sur un sceau : phase de l'événement en cours.
scoreboard objectives add zy.evp dummy
# zy.evcd : sur un sceau : ticks avant le prochain événement possible.
scoreboard objectives add zy.evcd dummy
# zy.crit : 1 quand le Flux est critique (6 ou moins).
scoreboard objectives add zy.crit dummy
# zy.sigt : sur un sceau : ticks avant le prochain incident de signal (tirage aléatoire 90 à 150).
scoreboard objectives add zy.sigt dummy
# zy.idle : secondes passées avec la Sync à 0 ; la Dérive ne peut être tirée qu'à partir de 60.
scoreboard objectives add zy.idle dummy
# zy.ndorm : nombre de sceaux en sommeil, pour l'alerte du HUD.
scoreboard objectives add zy.ndorm dummy
# zy.hov : nombre de sceaux sous le regard du joueur.
scoreboard objectives add zy.hov dummy
# zy.ntot : total affiché : sceaux et sources.
scoreboard objectives add zy.ntot dummy
# zy.view : 1 quand le HUD est affiché (0 avec le tag zy.hudoff).
scoreboard objectives add zy.view dummy
# zy.hpcd : recharge de l'Impulsion vue à la seconde précédente, pour annoncer « prête ».
scoreboard objectives add zy.hpcd dummy
# zy.hrdy : ticks restants de l'annonce « prête ».
scoreboard objectives add zy.hrdy dummy
# zy.leave : demande de détachement d'un sceau par son porteur (seal/self_release).
scoreboard objectives add zy.leave dummy
# zy.rr2 : sur un Relais : carré de sa portée, pour comparer les distances sans racine carrée.
scoreboard objectives add zy.rr2 dummy
# zy.lheal : 1 quand le pouvoir zy:lifeheal doit soigner le ZyoN (sceau de Vie).
scoreboard objectives add zy.lheal dummy
# zy.sling : 1 quand le pouvoir zy:sling doit propulser le ZyoN (sceau d'Élan).
scoreboard objectives add zy.sling dummy
# zy.pid : identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
scoreboard objectives add zy.pid dummy
# zy.reqt : heure (en ticks de jeu) de la demande, pour la faire expirer.
scoreboard objectives add zy.reqt dummy
# zy.req : demande de pacte en attente : identifiant (zy.pid) du demandeur.
scoreboard objectives add zy.req dummy
# zy.trust : partenaire de confiance : identifiant du pacte.
scoreboard objectives add zy.trust dummy
# zy.lb0 : chiffre des unités de la valeur B affichée.
scoreboard objectives add zy.lb0 dummy
# zy.lb1 : chiffre des dizaines de la valeur B affichée.
scoreboard objectives add zy.lb1 dummy
# zy.lb2 : chiffre des centaines de la valeur B affichée.
scoreboard objectives add zy.lb2 dummy
# zy.la0 : chiffre des unités de la valeur A affichée (le HUD dessine chaque chiffre).
scoreboard objectives add zy.la0 dummy
# zy.la1 : chiffre des dizaines de la valeur A affichée.
scoreboard objectives add zy.la1 dummy
# zy.la2 : chiffre des centaines de la valeur A affichée.
scoreboard objectives add zy.la2 dummy
# zy.lop : valeur de l'option du sceau affiché.
scoreboard objectives add zy.lop dummy
# zy.lmd : mode d'affichage du régleur.
scoreboard objectives add zy.lmd dummy
# zy.lsn : nombre de sceaux du porteur visé.
scoreboard objectives add zy.lsn dummy
# zy.lsi : rang du sceau affiché parmi ceux du porteur (1 à zy.lsn).
scoreboard objectives add zy.lsi dummy
# zy.lpu : numéro (zy.uid) du porteur visé, pour savoir si la cible a changé.
scoreboard objectives add zy.lpu dummy
# zy.lpk : lequel des sceaux du porteur visé est affiché.
scoreboard objectives add zy.lpk dummy
# zy.qtune : dernière valeur du régleur envoyée au HUD (cache).
scoreboard objectives add zy.qtune dummy
# zy.tmode : 1 quand le ZyoN tient l'Émetteur en main principale (mode régleur).
scoreboard objectives add zy.tmode dummy
# zy.tch : canaux présents sur le sceau affiché, en bits (1 entrée, 2 sortie, 4 option).
scoreboard objectives add zy.tch dummy
# zy.tout : valeur de sortie affichée par le régleur.
scoreboard objectives add zy.tout dummy
# zy.tin : valeur d'entrée affichée par le régleur.
scoreboard objectives add zy.tin dummy
# zy.tsel : ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).
scoreboard objectives add zy.tsel dummy
# zy.mtier : niveau de l'Émetteur tenu en main principale (0 = aucun).
scoreboard objectives add zy.mtier dummy
# zy.lco : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.lco dummy
# zy.lci : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.lci dummy
# zy.lct : type du sceau affiché par le régleur (même numérotation que zy.sel).
scoreboard objectives add zy.lct dummy
# zy.lcard : carte affichée par le régleur (1 sceau, 2 options du réseau…).
scoreboard objectives add zy.lcard dummy
# zy.lout : brouillon du régleur : sortie du sceau affiché, avant validation.
scoreboard objectives add zy.lout dummy
# zy.lin : brouillon du régleur : entrée du sceau affiché, avant validation.
scoreboard objectives add zy.lin dummy
# zy.ovf : Flux de trop accumulé à barre pleine. À 30, le Siphon déborde (type/siphon/overflow).
scoreboard objectives add zy.ovf dummy
# zy.mgp : Élan : vitesse de vol plané de la seconde précédente.
scoreboard objectives add zy.mgp dummy
# zy.mg : sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN.
scoreboard objectives add zy.mg dummy
# zy.xg : sur un porteur de Transfusion : gain en cours à reverser au ZyoN.
scoreboard objectives add zy.xg dummy
# zy.xs : sur un porteur de Transfusion : son modificateur, en centièmes (négatif = il perd).
scoreboard objectives add zy.xs dummy
# zy.mm : sur un porteur d'Élan : mode choisi au régleur (0 à 2).
scoreboard objectives add zy.mm dummy
# zy.i6 : Transfusion : débit d'entrée (0 à 4).
scoreboard objectives add zy.i6 dummy
# zy.o5 : Perception : débit de sortie (0 à 4).
scoreboard objectives add zy.o5 dummy
# zy.o4 : Altération : débit de sortie (0 à 4).
scoreboard objectives add zy.o4 dummy
# zy.i4 : Altération : débit d'entrée (0 à 4).
scoreboard objectives add zy.i4 dummy
# zy.o3 : Élan : débit de sortie (0 à 4).
scoreboard objectives add zy.o3 dummy
# zy.i3 : Élan : débit d'entrée (0 à 4).
scoreboard objectives add zy.i3 dummy
# zy.o1 : Vie : débit de sortie (0 à 4).
scoreboard objectives add zy.o1 dummy
# zy.i1 : Vie : débit d'entrée (0 à 4).
scoreboard objectives add zy.i1 dummy
# zy.i0 : Siphon : débit d'entrée (0 à 4).
scoreboard objectives add zy.i0 dummy
# zy.qtle : arc haut-gauche : fin déjà envoyée (le client anime l'arc seul).
scoreboard objectives add zy.qtle dummy
# zy.qtlm : arc haut-gauche : durée totale déjà envoyée.
scoreboard objectives add zy.qtlm dummy
# zy.qtla : arc haut-gauche : 1 quand une animation est en cours.
scoreboard objectives add zy.qtla dummy
# zy.qringe : anneau du HUD : fin déjà envoyée.
scoreboard objectives add zy.qringe dummy
# zy.qringm : anneau du HUD : durée totale déjà envoyée.
scoreboard objectives add zy.qringm dummy
# zy.qringa : anneau du HUD : 1 quand une animation est en cours.
scoreboard objectives add zy.qringa dummy
# zy.qplt : 1 quand la plaque de notification est visible.
scoreboard objectives add zy.qplt dummy
# zy.qplw : largeur de la plaque envoyée au HUD.
scoreboard objectives add zy.qplw dummy
# zy.mprev : zy.msg déjà affiché, pour ne relancer l'animation que sur une nouvelle notification.
scoreboard objectives add zy.mprev dummy
# zy.nage : âge en ticks de la plaque de notification.
scoreboard objectives add zy.nage dummy
# zy.nlast : zy.note déjà affichée.
scoreboard objectives add zy.nlast dummy
# zy.conpg : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.conpg dummy
# zy.conpt : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.conpt dummy
# zy.use : clics droits avec un champignon biscornu sur bâton (l'objet de base de l'Émetteur).
scoreboard objectives add zy.use minecraft.used:minecraft.warped_fungus_on_a_stick
# zy.qemit : dernier état de l'Émetteur envoyé au HUD (cache).
scoreboard objectives add zy.qemit dummy
# zy.pstep : sur un paquet en vol : pas restants avant qu'il s'éteigne.
scoreboard objectives add zy.pstep dummy
# zy.ehit : 1 quand un paquet a touché, posé par le pouvoir zy:emitter.
scoreboard objectives add zy.ehit dummy
# zy.ecd : ticks écoulés depuis le dernier paquet rechargé.
scoreboard objectives add zy.ecd dummy
# zy.epk : paquets chargés dans l'Émetteur.
scoreboard objectives add zy.epk dummy
# zy.etier : niveau de l'Émetteur tenu en main secondaire (0 = aucun, 1 à 4 = Mk I à IV).
scoreboard objectives add zy.etier dummy
# zy.qring : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.qring dummy
# zy.qtl : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.qtl dummy
# zy.qtr : valeur du chrono haut-droite déjà envoyée au HUD (cache).
scoreboard objectives add zy.qtr dummy
# zy.qbl : valeur du chrono bas-gauche déjà envoyée au HUD (cache).
scoreboard objectives add zy.qbl dummy
# zy.qbr : valeur du chrono bas-droite déjà envoyée au HUD (cache).
scoreboard objectives add zy.qbr dummy
# zy.qfx : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.qfx dummy
# zy.alert : alerte du HUD : 0 aucune, 1 sceau en sommeil, 2 sceau survolé, 3 Flux critique.
scoreboard objectives add zy.alert dummy
# zy.mode : état central du HUD : 0 normal, 1 Impulsion, 2 Serment, 3 verrou.
scoreboard objectives add zy.mode dummy
# zy.hsec : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.hsec dummy
# zy.n0 : nombre de sceaux de type 0 (Siphon) posés par ce ZyoN.
scoreboard objectives add zy.n0 dummy
# zy.n1 : nombre de sceaux de type 1 (Vie) posés par ce ZyoN.
scoreboard objectives add zy.n1 dummy
# zy.n2 : nombre de sceaux de type 2 (Relais) posés par ce ZyoN.
scoreboard objectives add zy.n2 dummy
# zy.n3 : nombre de sceaux de type 3 (Élan) posés par ce ZyoN.
scoreboard objectives add zy.n3 dummy
# zy.n4 : nombre de sceaux de type 4 (Altération) posés par ce ZyoN.
scoreboard objectives add zy.n4 dummy
# zy.n5 : nombre de sceaux de type 5 (Perception) posés par ce ZyoN.
scoreboard objectives add zy.n5 dummy
# zy.n6 : nombre de sceaux de type 6 (Transfusion) posés par ce ZyoN.
scoreboard objectives add zy.n6 dummy
# zy.n7 : nombre de sceaux de type 7 (Ancre) posés par ce ZyoN.
scoreboard objectives add zy.n7 dummy
# zy.n8 : nombre de sceaux de type 8 (Perception (mode Révéler, ancien sceau Révéler)) posés par ce ZyoN.
scoreboard objectives add zy.n8 dummy
# zy.p0 : ancienne option, seulement remise à sa valeur par défaut (rcon/defaults).
scoreboard objectives add zy.p0 dummy
# zy.p1 : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.p1 dummy
# zy.p2 : ancienne option, seulement remise à sa valeur par défaut (rcon/defaults).
scoreboard objectives add zy.p2 dummy
# zy.p3 : option du réseau, Vie : 0 liée (tu envoies et tu reçois), 1 isolée = sens unique (tu envoies tes blessures, tu ne reçois rien).
scoreboard objectives add zy.p3 dummy
# zy.p4 : inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all).
scoreboard objectives add zy.p4 dummy
# zy.p5 : ancienne option, seulement remise à sa valeur par défaut (rcon/defaults).
scoreboard objectives add zy.p5 dummy
# zy.p6 : option du réseau, Altération : 0 néfastes, 1 bénéfiques, 2 tous les effets.
scoreboard objectives add zy.p6 dummy
# zy.p7 : ancienne option, seulement remise à sa valeur par défaut (rcon/defaults).
scoreboard objectives add zy.p7 dummy
# zy.p12 : option du réseau, portée du Relais : 0 50 %, 1 75 %, 2 100 %.
scoreboard objectives add zy.p12 dummy
# zy.p13 : ancienne option, seulement remise à sa valeur par défaut (rcon/defaults).
scoreboard objectives add zy.p13 dummy
# zy.p14 : ancienne option, seulement remise à sa valeur par défaut (rcon/defaults).
scoreboard objectives add zy.p14 dummy
# zy.p15 : option du réseau, Ancre : 0 rappel, 1 échange.
scoreboard objectives add zy.p15 dummy
# zy.p16 : verrou de surcharge : 1 interdit de dépasser le plafond.
scoreboard objectives add zy.p16 dummy
# zy.a0 : augmentation « Tampon de Flux » : rang acheté (0 = non prise).
scoreboard objectives add zy.a0 dummy
# zy.a1 : augmentation « Régulateur thermique » : rang acheté (0 = non prise).
scoreboard objectives add zy.a1 dummy
# zy.a2 : augmentation « Brouilleur » : rang acheté (0 = non prise).
scoreboard objectives add zy.a2 dummy
# zy.a3 : augmentation « Disjoncteur » : rang acheté (0 = non prise).
scoreboard objectives add zy.a3 dummy
# zy.a4 : augmentation « Antenne » : rang acheté (0 = non prise).
scoreboard objectives add zy.a4 dummy
# zy.a5 : augmentation « Bande passante » : rang acheté (0 = non prise).
scoreboard objectives add zy.a5 dummy
# zy.a6 : augmentation « Amplificateur » : rang acheté (0 = non prise).
scoreboard objectives add zy.a6 dummy
# zy.a7 : augmentation « Redondance » : rang acheté (0 = non prise).
scoreboard objectives add zy.a7 dummy
# zy.a8 : augmentation « Siphon haut débit » : rang acheté (0 = non prise).
scoreboard objectives add zy.a8 dummy
# zy.a9 : augmentation « Lien vital » : rang acheté (0 = non prise).
scoreboard objectives add zy.a9 dummy
# zy.a10 : augmentation « Contact à distance » : rang acheté (0 = non prise).
scoreboard objectives add zy.a10 dummy
# zy.a11 : augmentation « Charge persistante » : rang acheté (0 = non prise).
scoreboard objectives add zy.a11 dummy
# zy.a12 : augmentation « Impulsion rapide » : rang acheté (0 = non prise).
scoreboard objectives add zy.a12 dummy
# zy.a13 : augmentation « Serment stable » : rang acheté (0 = non prise).
scoreboard objectives add zy.a13 dummy
# zy.a14 : augmentation « Pare-feu » : rang acheté (0 = non prise).
scoreboard objectives add zy.a14 dummy
# zy.death : compteur de morts de Minecraft (critère deathCount). Passe à 1 quand le joueur meurt.
scoreboard objectives add zy.death deathCount
# zy.cfg : /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).
scoreboard objectives add zy.cfg trigger
# zy.mpage : page de la console à ouvrir.
scoreboard objectives add zy.mpage dummy
# zy.slot : multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.
scoreboard objectives add zy.slot dummy
# zy.dnt : ticks restants du message « plus de place ZyoN ».
scoreboard objectives add zy.dnt dummy
# zy.mate : zy.pid du partenaire de pacte.
scoreboard objectives add zy.mate dummy
# zy.mid : équipe : numéro de la paire de partenaires.
scoreboard objectives add zy.mid dummy
# zy.fsh : équipe : compteur pour le partage de Flux une seconde sur deux.
scoreboard objectives add zy.fsh dummy
# zy.hkp : piratage d'un sceau ennemi : progression en ticks.
scoreboard objectives add zy.hkp dummy
# zy.hku : piratage : numéro (zy.uid) de la cible, pour repartir de zéro si elle change.
scoreboard objectives add zy.hku dummy
# zy.ct : contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
scoreboard objectives add zy.ct dummy
# zy.ctp : contrat du jour : progression du joueur.
scoreboard objectives add zy.ctp dummy
# zy.ctd : contrat du jour : 1 quand il est rempli.
scoreboard objectives add zy.ctd dummy
# zy.ctday : jour du contrat suivi par ce joueur ; s'il diffère de #cday, on repart à zéro.
scoreboard objectives add zy.ctday dummy
# zy.lbo : lien durable : zy.pid du ZyoN auquel ce joueur est lié.
scoreboard objectives add zy.lbo dummy
# zy.lres : lien durable : secondes passées près du ZyoN lié.
scoreboard objectives add zy.lres dummy
# zy.lbl : lien durable : niveau atteint (0 à 2).
scoreboard objectives add zy.lbl dummy
# zy.rvt : réaction Révéler : secondes restantes de la révélation.
scoreboard objectives add zy.rvt dummy
# zy.tpk : réaction Ancre : 1 quand la position de l'entité est mémorisée.
scoreboard objectives add zy.tpk dummy
# zy.tpx : réaction Ancre : X mémorisé.
scoreboard objectives add zy.tpx dummy
# zy.tpy : réaction Ancre : Y mémorisé.
scoreboard objectives add zy.tpy dummy
# zy.tpz : réaction Ancre : Z mémorisé.
scoreboard objectives add zy.tpz dummy
# zy.tpt : réaction Ancre : ticks de protection après une téléportation détectée.
scoreboard objectives add zy.tpt dummy
# zy.stol : boss Dérive : sceaux volés par le boss à ce joueur.
scoreboard objectives add zy.stol dummy
# zy.bft : boss Dérive : ticks de recharge entre deux attaques.
scoreboard objectives add zy.bft dummy
# zy.gld : 1 quand le joueur plane avec des élytres (FallFlying).
scoreboard objectives add zy.gld dummy
# zy.prof : profil d'Émetteur choisi (1 à 3, 0 = aucun).
scoreboard objectives add zy.prof dummy
# zy.pf10 : profil d'Émetteur n° 1, réglage n° 0 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf10 dummy
# zy.pf11 : profil d'Émetteur n° 1, réglage n° 1 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf11 dummy
# zy.pf12 : profil d'Émetteur n° 1, réglage n° 2 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf12 dummy
# zy.pf13 : profil d'Émetteur n° 1, réglage n° 3 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf13 dummy
# zy.pf14 : profil d'Émetteur n° 1, réglage n° 4 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf14 dummy
# zy.pf15 : profil d'Émetteur n° 1, réglage n° 5 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf15 dummy
# zy.pf16 : profil d'Émetteur n° 1, réglage n° 6 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf16 dummy
# zy.pf17 : profil d'Émetteur n° 1, réglage n° 7 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf17 dummy
# zy.pf18 : profil d'Émetteur n° 1, réglage n° 8 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf18 dummy
# zy.pf20 : profil d'Émetteur n° 2, réglage n° 0 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf20 dummy
# zy.pf21 : profil d'Émetteur n° 2, réglage n° 1 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf21 dummy
# zy.pf22 : profil d'Émetteur n° 2, réglage n° 2 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf22 dummy
# zy.pf23 : profil d'Émetteur n° 2, réglage n° 3 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf23 dummy
# zy.pf24 : profil d'Émetteur n° 2, réglage n° 4 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf24 dummy
# zy.pf25 : profil d'Émetteur n° 2, réglage n° 5 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf25 dummy
# zy.pf26 : profil d'Émetteur n° 2, réglage n° 6 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf26 dummy
# zy.pf27 : profil d'Émetteur n° 2, réglage n° 7 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf27 dummy
# zy.pf28 : profil d'Émetteur n° 2, réglage n° 8 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf28 dummy
# zy.pf30 : profil d'Émetteur n° 3, réglage n° 0 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf30 dummy
# zy.pf31 : profil d'Émetteur n° 3, réglage n° 1 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf31 dummy
# zy.pf32 : profil d'Émetteur n° 3, réglage n° 2 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf32 dummy
# zy.pf33 : profil d'Émetteur n° 3, réglage n° 3 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf33 dummy
# zy.pf34 : profil d'Émetteur n° 3, réglage n° 4 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf34 dummy
# zy.pf35 : profil d'Émetteur n° 3, réglage n° 5 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf35 dummy
# zy.pf36 : profil d'Émetteur n° 3, réglage n° 6 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf36 dummy
# zy.pf37 : profil d'Émetteur n° 3, réglage n° 7 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf37 dummy
# zy.pf38 : profil d'Émetteur n° 3, réglage n° 8 mémorisé (copié dans les canaux par multi/prof/set).
scoreboard objectives add zy.pf38 dummy
# zy.ok : /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).
scoreboard objectives add zy.ok trigger
# zy.dbg : affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.
scoreboard objectives add zy.dbg dummy {"text":"ZYON · DEBUG","color":"aqua","bold":true}
scoreboard players add #next zy.id 0
scoreboard players add #uid zy.uid 0
# constante 10 : diviser ou multiplier par 10 (dixièmes, chiffres du HUD).
scoreboard players set #10 zy.tmp 10
# constante 100 : passer en pourcentage.
scoreboard players set #100 zy.tmp 100
# constante −1 : changer le signe (valeur absolue d'un écart).
scoreboard players set #m1 zy.tmp -1
# constante 5 : multiplicateur des gains et modulo 5.
scoreboard players set #k5 zy.tmp 5
# constante 4 : diviser par 4 (canaux de 0 à 4, bits des options).
scoreboard players set #k4 zy.tmp 4
# constante 20 : modulo 20 (ticks dans une seconde).
scoreboard players set #k20 zy.tmp 20
# constante 20 : ticks par seconde.
scoreboard players set #20 zy.tmp 20
# constante 60 : secondes par minute (contrats chronométrés).
scoreboard players set #60 zy.tmp 60
# constante 8 : modulo 8 (8 sceaux, 8 phases d'animation).
scoreboard players set #k8 zy.tmp 8
# constante 2 : lire un bit (division et modulo par 2).
scoreboard players set #2 zy.tmp 2
# constante 1 000 000 : garder les six derniers chiffres de l'heure du jeu.
scoreboard players set #1m zy.tmp 1000000
data merge storage zy:m {r:{r:8,r2:12},ring:{m:7100,c:16777215},dec:{w:0,f:0,s:"0"},b:{d:4},c:{h:0}}
kill @e[type=text_display,tag=zy.mk]
kill @e[type=text_display,tag=zy.ring]
execute as @e[tag=zy.m] unless score @s zy.owner matches 1.. run function zy:seal/clear
execute unless score #pvp zy.cfg matches 0.. run scoreboard players set #pvp zy.cfg 0
# multijoueur (zy_multi.py)
execute unless score #slots zy.cfg matches -1.. run scoreboard players set #slots zy.cfg 3
scoreboard players add #held zy.slot 0
execute unless data storage zy:slots names run data modify storage zy:slots names set value []
team add zy.drift
team modify zy.drift color dark_purple
# zy.rtg : 1 si le toucher à travers vise bien une cible.
scoreboard objectives add zy.rtg dummy
# zy.drf : 1 pendant une Dérive de Sync (déclenchée au hasard, voir core/drift_roll).
scoreboard objectives add zy.drf dummy
# zy.dcd : secondes de répit après une Dérive : aucune nouvelle Dérive avant 0 (180 s).
scoreboard objectives add zy.dcd dummy
# zy.dtm : durée en secondes de la Dérive en cours (rappel à 30 s).
scoreboard objectives add zy.dtm dummy
# zy.adot : point de visée : 1 = masqué, sinon affiché pendant la visée (/trigger zy.cfg set 9).
scoreboard objectives add zy.adot dummy
data modify storage zy:alt cat set value {"minecraft:poison":1,"minecraft:wither":1,"minecraft:slowness":1,"minecraft:weakness":1,"minecraft:blindness":1,"minecraft:hunger":1,"minecraft:mining_fatigue":1,"minecraft:nausea":1,"minecraft:darkness":1,"minecraft:levitation":1,"minecraft:unluck":1,"minecraft:glowing":1,"minecraft:infested":1,"minecraft:oozing":1,"minecraft:weaving":1,"minecraft:wind_charged":1,"minecraft:speed":2,"minecraft:strength":2,"minecraft:regeneration":2,"minecraft:resistance":2,"minecraft:fire_resistance":2,"minecraft:jump_boost":2,"minecraft:water_breathing":2,"minecraft:night_vision":2,"minecraft:haste":2,"minecraft:slow_falling":2,"minecraft:absorption":2,"minecraft:invisibility":2,"minecraft:health_boost":2,"minecraft:luck":2,"minecraft:dolphins_grace":2,"minecraft:conduit_power":2,"minecraft:hero_of_the_village":2,"minecraft:saturation":2,"minecraft:bad_omen":3,"minecraft:raid_omen":3,"minecraft:trial_omen":3,"minecraft:instant_health":3,"minecraft:instant_damage":3}
# constante 80 : diviser par 80 (conversion de durée du régleur).
scoreboard players set #80 zy.tmp 80
# les êtres effacés ne partagent aucune équipe (une équipe les rendait alliés : les monstres ne visent jamais un allié) ; libérer les anciens membres
team add zy.ghost
team remove zy.ghost
# Empreintes et progression (zy_prints.py)
# zy.pr2 : Empreinte n° 2 (Relais) : 1 si obtenue. Elle débloque ce sceau.
scoreboard objectives add zy.pr2 dummy
# zy.pr3 : Empreinte n° 3 (Élan) : 1 si obtenue. Elle débloque ce sceau.
scoreboard objectives add zy.pr3 dummy
# zy.pr4 : Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.
scoreboard objectives add zy.pr4 dummy
# zy.pr5 : Empreinte n° 5 (Perception) : 1 si obtenue. Elle débloque ce sceau.
scoreboard objectives add zy.pr5 dummy
# zy.pr6 : Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.
scoreboard objectives add zy.pr6 dummy
# zy.pr7 : Empreinte n° 7 (Ancre) : 1 si obtenue. Elle débloque ce sceau.
scoreboard objectives add zy.pr7 dummy
# zy.prn : nombre d'Empreintes obtenues.
scoreboard objectives add zy.prn dummy
# zy.hlt : Empreinte de la Transfusion : dixièmes de PV soignés aux alliés (1000 = une trace, remis à 0 ensuite).
scoreboard objectives add zy.hlt dummy
# zy.dkt : Empreinte de la Perception : secondes passées dans le noir.
scoreboard objectives add zy.dkt dummy
# zy.dvn : Empreinte de l'Ancre : 1 après une visite du Nether.
scoreboard objectives add zy.dvn dummy
# zy.dve : Empreinte de l'Ancre : 1 après une visite de l'End.
scoreboard objectives add zy.dve dummy
# zy.mvt : Empreinte de l'Élan : secondes d'affilée à grande vitesse.
scoreboard objectives add zy.mvt dummy
# zy.ept : perle lancée : secondes avant de vérifier la distance parcourue.
scoreboard objectives add zy.ept dummy
# zy.epx : perle lancée : X de départ.
scoreboard objectives add zy.epx dummy
# zy.epz : perle lancée : Z de départ.
scoreboard objectives add zy.epz dummy
# zy.rlt : Empreinte du Relais : secondes d'affilée avec 2 porteurs à 48+ blocs de toi et l'un de l'autre.
scoreboard objectives add zy.rlt dummy
# zy.pwt : palier + 1 auquel le joueur a déjà été prévenu que son signal est trop faible pour une trace (0 = jamais).
scoreboard objectives add zy.pwt dummy
# zy.pcg : secondes de jeu avant qu'une nouvelle trace, de n'importe quelle Empreinte, puisse compter (3600 après chaque trace).
scoreboard objectives add zy.pcg dummy
# zy.pgw : 1 si le joueur a déjà été prévenu que le réseau écoute encore (remis à 0 à chaque trace).
scoreboard objectives add zy.pgw dummy
# zy.avv : 1 quand la migration des étapes d'aventure a été faite.
scoreboard objectives add zy.avv dummy
# zy.avn : palier où le joueur a déjà été prévenu que sa Résonance est plafonnée (0 = à revérifier).
scoreboard objectives add zy.avn dummy
# zy.av2 : étape d'aventure n° 2 (sous la couche 0) : 1 si atteinte. Elle ouvre le palier 2.
scoreboard objectives add zy.av2 dummy
# zy.av3 : étape d'aventure n° 3 (Nether) : 1 si atteinte. Elle ouvre le palier 3.
scoreboard objectives add zy.av3 dummy
# zy.av4 : étape d'aventure n° 4 (forteresse ou bastion) : 1 si atteinte. Elle ouvre le palier 4.
scoreboard objectives add zy.av4 dummy
# zy.av5 : étape d'aventure n° 5 (fort) : 1 si atteinte. Elle ouvre le palier 5.
scoreboard objectives add zy.av5 dummy
# zy.av6 : étape d'aventure n° 6 (dragon ou cité de l'End) : 1 si atteinte. Elle ouvre le palier 6.
scoreboard objectives add zy.av6 dummy
# zy.av7 : étape d'aventure n° 7 (Wither ou cité antique) : 1 si atteinte. Elle ouvre le palier 7.
scoreboard objectives add zy.av7 dummy
# zy.qx2 : Empreinte n° 2 (Relais) : X de la dernière trace.
scoreboard objectives add zy.qx2 dummy
# zy.qx3 : Empreinte n° 3 (Élan) : X de la dernière trace.
scoreboard objectives add zy.qx3 dummy
# zy.qx4 : Empreinte n° 4 (Altération) : X de la dernière trace.
scoreboard objectives add zy.qx4 dummy
# zy.qx5 : Empreinte n° 5 (Perception) : X de la dernière trace.
scoreboard objectives add zy.qx5 dummy
# zy.qx6 : Empreinte n° 6 (Transfusion) : X de la dernière trace.
scoreboard objectives add zy.qx6 dummy
# zy.qx7 : Empreinte n° 7 (Ancre) : X de la dernière trace.
scoreboard objectives add zy.qx7 dummy
# zy.qz2 : Empreinte n° 2 (Relais) : Z de la dernière trace.
scoreboard objectives add zy.qz2 dummy
# zy.qz3 : Empreinte n° 3 (Élan) : Z de la dernière trace.
scoreboard objectives add zy.qz3 dummy
# zy.qz4 : Empreinte n° 4 (Altération) : Z de la dernière trace.
scoreboard objectives add zy.qz4 dummy
# zy.qz5 : Empreinte n° 5 (Perception) : Z de la dernière trace.
scoreboard objectives add zy.qz5 dummy
# zy.qz6 : Empreinte n° 6 (Transfusion) : Z de la dernière trace.
scoreboard objectives add zy.qz6 dummy
# zy.qz7 : Empreinte n° 7 (Ancre) : Z de la dernière trace.
scoreboard objectives add zy.qz7 dummy
# zy.qd2 : Empreinte n° 2 (Relais) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End).
scoreboard objectives add zy.qd2 dummy
# zy.qd3 : Empreinte n° 3 (Élan) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End).
scoreboard objectives add zy.qd3 dummy
# zy.qd4 : Empreinte n° 4 (Altération) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End).
scoreboard objectives add zy.qd4 dummy
# zy.qd5 : Empreinte n° 5 (Perception) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End).
scoreboard objectives add zy.qd5 dummy
# zy.qd6 : Empreinte n° 6 (Transfusion) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End).
scoreboard objectives add zy.qd6 dummy
# zy.qd7 : Empreinte n° 7 (Ancre) : dimension de la dernière trace (0 Surface, 1 Nether, 2 End).
scoreboard objectives add zy.qd7 dummy
# zy.qw2 : Empreinte n° 2 (Relais) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
scoreboard objectives add zy.qw2 dummy
# zy.qw3 : Empreinte n° 3 (Élan) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
scoreboard objectives add zy.qw3 dummy
# zy.qw4 : Empreinte n° 4 (Altération) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
scoreboard objectives add zy.qw4 dummy
# zy.qw5 : Empreinte n° 5 (Perception) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
scoreboard objectives add zy.qw5 dummy
# zy.qw6 : Empreinte n° 6 (Transfusion) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
scoreboard objectives add zy.qw6 dummy
# zy.qw7 : Empreinte n° 7 (Ancre) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
scoreboard objectives add zy.qw7 dummy
# zy.pt2 : Empreinte n° 2 (Relais) : traces déjà enregistrées (3 donnent l'Empreinte).
scoreboard objectives add zy.pt2 dummy
# zy.pt3 : Empreinte n° 3 (Élan) : traces déjà enregistrées (3 donnent l'Empreinte).
scoreboard objectives add zy.pt3 dummy
# zy.pt4 : Empreinte n° 4 (Altération) : traces déjà enregistrées (3 donnent l'Empreinte).
scoreboard objectives add zy.pt4 dummy
# zy.pt5 : Empreinte n° 5 (Perception) : traces déjà enregistrées (3 donnent l'Empreinte).
scoreboard objectives add zy.pt5 dummy
# zy.pt6 : Empreinte n° 6 (Transfusion) : traces déjà enregistrées (3 donnent l'Empreinte).
scoreboard objectives add zy.pt6 dummy
# zy.pt7 : Empreinte n° 7 (Ancre) : traces déjà enregistrées (3 donnent l'Empreinte).
scoreboard objectives add zy.pt7 dummy
# zy.pc2 : Empreinte n° 2 (Relais) : secondes avant qu'une nouvelle trace puisse compter.
scoreboard objectives add zy.pc2 dummy
# zy.pc3 : Empreinte n° 3 (Élan) : secondes avant qu'une nouvelle trace puisse compter.
scoreboard objectives add zy.pc3 dummy
# zy.pc4 : Empreinte n° 4 (Altération) : secondes avant qu'une nouvelle trace puisse compter.
scoreboard objectives add zy.pc4 dummy
# zy.pc5 : Empreinte n° 5 (Perception) : secondes avant qu'une nouvelle trace puisse compter.
scoreboard objectives add zy.pc5 dummy
# zy.pc6 : Empreinte n° 6 (Transfusion) : secondes avant qu'une nouvelle trace puisse compter.
scoreboard objectives add zy.pc6 dummy
# zy.pc7 : Empreinte n° 7 (Ancre) : secondes avant qu'une nouvelle trace puisse compter.
scoreboard objectives add zy.pc7 dummy
# zy.disc : nombre de découvertes (biomes rares et structures).
scoreboard objectives add zy.disc dummy
# zy.sdim : usure du Siphon, en pour cent : réduit la Résonance qu'il donne.
scoreboard objectives add zy.sdim dummy
# zy.sst : secondes d'affilée à siphonner.
scoreboard objectives add zy.sst dummy
# zy.sid : secondes d'affilée sans siphonner.
scoreboard objectives add zy.sid dummy
# zy.sgs : Résonance venue du Siphon pendant la minute.
scoreboard objectives add zy.sgs dummy
# zy.sact : 1 si le Siphon a donné du Flux pendant cette seconde.
scoreboard objectives add zy.sact dummy
# zy.rlast : Résonance relevée à la minute précédente.
scoreboard objectives add zy.rlast dummy
# zy.khl : clef Écho vital : soin à rendre au ZyoN (127 au plus, lu par le pouvoir zy:prog/keyheal).
scoreboard objectives add zy.khl dummy
# zy.pch : clef Surcharge : 1 quand une charge est en réserve.
scoreboard objectives add zy.pch dummy
# zy.prv : 1 quand la migration vers les Empreintes a déjà été faite.
scoreboard objectives add zy.prv dummy
# zy.trv : remboursement de l'ancien arbre : 1 étape 1 faite, 2 terminé.
scoreboard objectives add zy.trv dummy
# zy.a15 : augmentation « clef Écho vital » : rang acheté (0 = non prise).
scoreboard objectives add zy.a15 dummy
# zy.a16 : augmentation « clef Champ de contention » : rang acheté (0 = non prise).
scoreboard objectives add zy.a16 dummy
# zy.a17 : augmentation « clef Surcharge » : rang acheté (0 = non prise).
scoreboard objectives add zy.a17 dummy
# zy.mva : distance en élytres depuis la dernière seconde (en cm).
scoreboard objectives add zy.mva minecraft.custom:minecraft.aviate_one_cm
# zy.mvh : distance à cheval depuis la dernière seconde (en cm).
scoreboard objectives add zy.mvh minecraft.custom:minecraft.horse_one_cm
# zy.mvb : distance en bateau depuis la dernière seconde (en cm).
scoreboard objectives add zy.mvb minecraft.custom:minecraft.boat_one_cm
# zy.mvm : distance en wagonnet depuis la dernière seconde (en cm).
scoreboard objectives add zy.mvm minecraft.custom:minecraft.minecart_one_cm
# zy.mvs : distance en sprint depuis la dernière seconde (en cm).
scoreboard objectives add zy.mvs minecraft.custom:minecraft.sprint_one_cm
# zy.pearl : perles de l'Ender lancées (critère minecraft.used).
scoreboard objectives add zy.pearl minecraft.used:minecraft.ender_pearl
