# Toutes les fonctions de ZyoN, dossier par dossier

*Page générée par `tools/gen/zy_doc.py` : la même description est en tête de chaque fichier.*

## Racine

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:global_second` | Travail global fait une fois par seconde pour tout le monde (pas par ZyoN) : nettoyage des sceaux orphelins, rotation des anneaux, autorisation des /trigger, mode multijoueur. | zy:tick |
| `zy:load` | Lancée au chargement du pack et à chaque /reload (tag #minecraft:load). Crée tous les scores, pose les constantes de calcul et prépare les stockages. Chaque score est expliqué juste au-dessus de sa ligne. Les sections ont été ajoutées par plusieurs générateurs successifs, d'où leur ordre et quelques lignes répétées (sans effet : poser deux fois la même valeur ne change rien). | #minecraft:load |
| `zy:tick` | Boucle principale, 20 fois par seconde (tag #minecraft:tick). Elle ne fait presque rien elle-même : elle choisit QUI doit travailler (« execute as … run function ») et délègue. C'est le modèle à retenir : une boucle courte qui distribue, et des fonctions spécialisées. Toute la logique d'un ZyoN passe par zy:core/tick. | #minecraft:tick |

## `admin/`

Commandes réservées aux opérateurs : places ZyoN, Empreintes, contrats, boss.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:admin/adventure_all` | Commande d'op, sur soi : toutes les étapes de l'aventure (pour tester les hauts paliers). | — |
| `zy:admin/contract_new` | Tire tout de suite un nouveau contrat du jour. | zy:admin/help |
| `zy:admin/drift_end` | Fait disparaître la Dérive et rend les places volées. | — |
| `zy:admin/drift_start` | Fait apparaître la Dérive ici, quel que soit le nombre de ZyoN (test). | zy:admin/help |
| `zy:admin/help` | Liste cliquable des commandes d'administration. | — |
| `zy:admin/print_all` | Donne toutes les Empreintes à un joueur : {name:"Pseudo"}. | zy:admin/help |
| `zy:admin/print_give` | Donne une Empreinte : {name:"Pseudo",n:3} (n = 2 Relais … 7 Ancre). | zy:admin/help |
| `zy:admin/print_take` | Retire une Empreinte : {name:"Pseudo",n:3}. | zy:admin/help |
| `zy:admin/pvp_off` | Fin du mode PvP : le pacte redevient obligatoire. | — |
| `zy:admin/pvp_on` | Mode PvP : les joueurs peuvent être scellés sans pacte, et piratés. | pouvoir lore/network, zy:admin/help |
| `zy:admin/slot_free` | Libère la place d'un joueur absent : /function zy:admin/slot_free {name:"Pseudo"}. | zy:admin/help |
| `zy:admin/slots` | Fixe le nombre de places ZyoN du serveur : /function zy:admin/slots {n:3} (0 = illimité). Fonction à macro : l'argument entre accolades remplace $(n). | zy:admin/help |
| `zy:admin/slots_list` | Affiche les places prises et leurs titulaires. | zy:admin/help |
| `zy:admin/slots_reset` | Oublie toutes les places puis en donne une à chaque ZyoN connecté. | zy:admin/help |

## `adv/`

Progrès (advancements) : préparation et réactions aux progrès cachés qui servent de détecteurs.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:adv/init` | Donne les progrès de départ la première fois (tag zy.adv pour ne le faire qu'une fois). | zy:core/init, zy:core/second |
| `zy:adv/tiers` | Accorde les progrès de palier déjà atteints (utile après une mise à jour ou un retour en arrière). | zy:adv/init, zy:core/tier_up |

## `aim/`

Visée : trouver l'être ou le bloc sous le réticule (rayons pas à pas).

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:aim/dot` | Point de visée pour les caméras décalées ou inclinées (Punchy, caméra à l'épaule) : pendant la visée (main chargée ou Émetteur en main principale), toutes les 2 ticks, une petite particule visible seulement par le ZyoN montre où le rayon du serveur tombe vraiment. Désactivable : /trigger zy.cfg set 9. | zy:core/tick |
| `zy:aim/dot_step` | Un pas de 0,5 bloc du rayon du point de visée (32 blocs au plus) : s'arrête sur le premier être ou le premier bloc plein (les blocs de #zy:see_through sont traversés) et y dessine le point. | zy:aim/dot |
| `zy:aim/none` | Rien n'est visé : message « aucune cible ». | zy:aim/shatter |
| `zy:aim/remote` | Contact à distance (augmentation) : lance un rayon depuis les yeux pour trouver le premier être vivant à moins de 6 blocs, en traversant les blocs du tag #zy:see_through. | pouvoir place |
| `zy:aim/remote_step` | Un pas du rayon de Contact à distance (0,25 bloc). S'arrête sur un être vivant, sur un bloc opaque, ou après 24 pas. Technique classique du rayon récursif en mcfunction : chaque appel avance avec « positioned ^ ^ ^0.25 » puis se rappelle lui-même. | zy:aim/remote |
| `zy:aim/shatter` | Visée de rupture : cherche, dans la direction du regard, un de TES sceaux à briser. | zy:input/charge_shatter |
| `zy:aim/step` | Un pas du rayon de rupture (0,5 bloc, 96 pas au plus) ; ne retient que les sceaux du ZyoN (#ao). | zy:aim/shatter |
| `zy:aim/touch` | Main chargée + clic droit sur une herbe, une vitre… : touche l'être juste derrière (3,5 blocs). | pouvoir touch_through |
| `zy:aim/touch_step` | Un pas du rayon de toucher à travers (0,25 bloc, 14 pas au plus). | zy:aim/touch |

## `aug/`

Augmentations : points à dépenser et application de l'arbre de compétences.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:aug/owe` | Il manque des points d'augmentation au joueur : les ajoute à sa réserve et l'en informe. | zy:aug/points |
| `zy:aug/points` | Calcule les points d'augmentation mérités (2 par palier + 1 par exploit, Empreinte et rang d'explorateur) et donne la différence avec ce qui a déjà été donné. | zy:core/second |
| `zy:aug/refresh` | Force l'existence du score zy.a0 (un score jamais posé ne peut pas être testé par Apoli). | zy:core/stats |

## `cfg/`

Console de réglages ouverte par /trigger zy.cfg.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:cfg/aim_dot` | Réglage /trigger zy.cfg set 9 : affiche ou masque le point de visée (zy.adot). | zy:cfg/run |
| `zy:cfg/help` | Affiche les commandes et les touches dans le chat. | zy:cfg/run, zy:debug/keys |
| `zy:cfg/hud_auto` | Rend le HUD de supervision visible. | zy:cfg/hud_cycle |
| `zy:cfg/hud_cycle` | Bascule le HUD de supervision entre visible et caché. | pouvoir menu, zy:cfg/run, zy:debug/hud |
| `zy:cfg/hud_guide` | Guide de lecture du HUD dans le chat. | zy:origin/fresh |
| `zy:cfg/hud_off` | Cache le HUD de supervision. | — |
| `zy:cfg/run` | Réglages du joueur par /trigger zy.cfg set <n> : 1 HUD, 2-5 pages de la console, 4 aide, 6 contrat, 7 onglet Équipe, 8 Empreintes, 9 point de visée, 20-25 profils d'Émetteur. Un trigger est le seul score qu'un joueur non-opérateur peut modifier : c'est la façon standard d'offrir des boutons dans le chat. La première ligne refuse tout joueur qui n'est pas ZyoN. | zy:tick |

## `core/`

Le cœur : boucle par ZyoN, contexte begin/end, statistiques, mort et battement de cœur.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:core/announce` | Annonce le sceau sélectionné (message + son) après un échange rapide de sceau. | zy:core/swap |
| `zy:core/beat` | Battement de cœur : le pouvoir zy:engine l'appelle tant que le joueur a l'origine ZyoN. Remet zy.alive à 40 ticks ; si le battement s'arrête (origine perdue), zy:core/heartbeat finit par nettoyer. | pouvoir engine |
| `zy:core/begin` | Ouvre le « contexte » d'un ZyoN. Pose le tag zy.cur sur lui, zy.owned sur toutes les entités qu'il a scellées et zy.mine sur celles qui sont actives (pas en sommeil). Ensuite, n'importe quelle fonction peut écrire @e[tag=zy.mine] au lieu de recomparer les identifiants. Toujours fermé par zy:core/end : c'est un couple ouvrir / fermer, comme des parenthèses. | zy:core/pulse, zy:core/remove, zy:core/sever, zy:core/tick, zy:debug/collapse, zy:debug/event, et 9 autres |
| `zy:core/blackout` | Panne totale : Flux à zéro avec des sceaux posés. Tous les sceaux tombent et le réseau renvoie deux contrecoups au ZyoN. | zy:core/pressure |
| `zy:core/count` | Compte les sceaux du ZyoN, par type (zy.n0 … zy.n8 via count_detail) et au total (zy.count), pour le HUD, le coût d'entretien et les limites. | zy:core/pulse, zy:core/second, zy:debug/info, zy:debug/seal_dummies, zy:seal/dissolve_all, zy:seal/place, et 1 autres |
| `zy:core/count_detail` | Détail du comptage : un score par type de sceau (zy.n0 Siphon … zy.n8 Révéler). | zy:core/count |
| `zy:core/critical` | Flux critique (1 à 6 points de faim) : un dégât de contrecoup toutes les 3 s et, toutes les 5 s, le sceau le plus lointain s'endort. Le joueur est poussé à se nourrir par le réseau. | zy:core/pressure |
| `zy:core/cycle_next` | Molette ou touche : sceau suivant dans la roue. Recalcule d'abord les statistiques. | pouvoir cycle_next, pouvoir input/dial_right |
| `zy:core/cycle_next_step` | Avance d'un cran et recommence tant que le sceau tombé dessus est verrouillé (palier ou Empreinte manquants). Fonction récursive : elle s'appelle elle-même avec « return run ». | zy:core/cycle_next |
| `zy:core/cycle_prev` | Sceau précédent dans la roue (symétrique de cycle_next). | pouvoir cycle_prev, pouvoir input/dial_left |
| `zy:core/cycle_prev_step` | Recule d'un cran et recommence tant que le sceau est verrouillé (récursif). | zy:core/cycle_prev |
| `zy:core/death` | Mort d'un joueur (score zy.death, critère deathCount). Si c'est un ZyoN : coupe tout son réseau, remet ses minuteurs à zéro et affiche « purgé ». Si c'est un porteur : retire son sceau. | pouvoir lifecycle, zy:tick |
| `zy:core/drift` | Dérive de Sync en cours (zy.drf = 1, déclenchée au hasard par core/drift_roll) : le ZyoN perd 20 de Résonance par seconde, sans jamais redescendre sous le seuil de son palier actuel (d'où une ligne par palier). Rappel au bout de 30 s. Elle s'arrête dès que la Sync remonte au-dessus de 0. | zy:core/pressure |
| `zy:core/drift_roll` | Tirage de la Dérive : une fois que la Sync est à 0 depuis au moins 60 s, un tirage toutes les 20 s avec 1 chance sur 6 (en moyenne 2 min de plus). Jamais pendant les 180 s de répit (zy.dcd) qui suivent une Dérive. Remplace l'ancien compte à rebours fixe de 10 s. | zy:core/pressure |
| `zy:core/end` | Ferme le contexte ouvert par zy:core/begin : retire zy.cur, zy.owned, zy.mine, zy.tgt et zy.iso. Sans cette fonction, le ZyoN suivant traité dans le même tick verrait les sceaux du précédent comme les siens. | zy:core/pulse, zy:core/remove, zy:core/sever, zy:core/tick, zy:debug/collapse, zy:debug/event, et 9 autres |
| `zy:core/half` | Travail fait toutes les demi-secondes (tick 10 et tick 20) : traction de l'Élan, état de vol plané, mise à jour du HUD. Les tags zy.mp*/zy.mq* d'Élan sont remis à zéro ici avant d'être recalculés. | zy:core/second, zy:core/tick |
| `zy:core/heartbeat` | Décompte de zy.alive à chaque tick ; à zéro, le joueur n'est plus ZyoN : son réseau est retiré. | zy:tick |
| `zy:core/init` | Premier passage d'un nouveau ZyoN : lui donne un identifiant unique (zy.id), sa Résonance et son sceau de départ. | zy:core/begin, zy:origin/fresh |
| `zy:core/oath` | Déclenche le Serment (palier 7, 6 sceaux) : 8 secondes de réseau parfait (zy.oath = 160 ticks). | zy:core/pulse_logic |
| `zy:core/oath_end` | Fin du Serment : tous les sceaux se brisent, coût de 15 Flux et verrou de 60 s (30 s avec l'augmentation Serment stable). | zy:core/tick |
| `zy:core/pressure` | Pression du réseau, chaque seconde : la Sync baisse de 3, la Dérive peut être tirée au hasard (core/drift_roll), le Flux bas fait mal, la saturation ralentit, et les minuteurs de signature hostile et d'événement réseau avancent. | zy:core/second |
| `zy:core/pulse` | Touche de l'Impulsion (pouvoir zy:pulse) : ouvre le contexte, compte les sceaux, décide. | pouvoir pulse |
| `zy:core/pulse_logic` | Décide ce que fait l'Impulsion : Serment si palier 7 et 6 sceaux, sinon refus (palier, recharge, faim), sinon 5 s d'Impulsion et 30 s de recharge. Chaque refus sort avec « return run ». | zy:core/pulse |
| `zy:core/remove` | Le joueur a quitté l'origine : retire tous ses sceaux et ses effets de Transfusion. | zy:core/heartbeat |
| `zy:core/second` | Travail fait une fois par seconde pour un ZyoN : liens, câbles, effets de chaque sceau, coût, pression, progression. Appelée par core/tick quand le compteur zy.sec atteint 20. | zy:core/tick |
| `zy:core/sever` | Coupe tout le réseau d'un ZyoN (à sa mort) : retire chaque sceau qui porte son identifiant. | zy:core/death |
| `zy:core/signature` | Signature hostile : un monstre à moins de 24 blocs « verrouille » le réseau, puis le prochain verrou est tiré au hasard entre 90 et 150 s (240-360 s avec le Brouilleur). | zy:core/pressure |
| `zy:core/signature_lock` | Le monstre choisi prend un dégât symbolique de la part du ZyoN : il le prend pour cible. | zy:core/signature |
| `zy:core/stats` | Recalcule le palier à partir de la Résonance, puis toutes les valeurs qui en dépendent : nombre de sceaux (zy.cap), portée (zy.range), débit, multiplicateurs. Les augmentations (zy.a*) ajustent ensuite. | zy:core/begin, zy:core/cycle_next, zy:core/cycle_prev, zy:core/death, zy:core/sever, zy:debug/reset, et 14 autres |
| `zy:core/swap` | Échange rapide entre le Siphon et le dernier sceau utilisé (zy.last). | zy:rcon/release |
| `zy:core/swap_to_siphon` | Mémorise le sceau courant puis passe au Siphon. | zy:core/swap |
| `zy:core/tick` | Cœur d'un ZyoN, à chaque tick : ouvre le contexte, gère les entrées (touches maintenues, main chargée), les minuteurs, le HUD, le flux, l'Émetteur, et appelle core/second une fois par seconde. Se termine par core/end. | zy:tick |
| `zy:core/tier_up` | Passage de palier : progrès, notification, sons et particules. | zy:core/stats |
| `zy:core/upkeep` | Coût d'entretien du réseau, chaque seconde : chaque sceau coûte du Flux selon son type. Le total s'accumule dans zy.cost, que network/flow retire ensuite de la faim. | zy:core/second |

## `debug/`

Outils de test pour les opérateurs (/function zy:debug/…).

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:debug/clear` | Dissout tout le réseau et supprime les mannequins de test. | zy:debug/help |
| `zy:debug/collapse` | Force l'endormissement de tous les sceaux (test du réveil). | zy:debug/help |
| `zy:debug/cooldowns` | Remet à zéro toutes les recharges. | zy:debug/help, zy:debug/max, zy:debug/reset |
| `zy:debug/dummies` | Fait apparaître des mannequins immobiles (vache, zombie, villageois, golem…) pour tester. | zy:debug/help, zy:debug/oath_ready, zy:debug/overload |
| `zy:debug/event` | Déclenche tout de suite un événement réseau. | zy:debug/help |
| `zy:debug/flux_full` | Remplit le Flux (saturation). | zy:debug/help, zy:debug/max |
| `zy:debug/flux_low` | Vide le Flux (faim). | zy:debug/help |
| `zy:debug/force_apply` | Pose le sceau sélectionné sur l'entité, sans les vérifications habituelles. | zy:debug/overload, zy:debug/relay_line, zy:debug/seal_dummies |
| `zy:debug/gear` | Donne les 4 Émetteurs et 16 éclats de Sigilite. | zy:debug/help |
| `zy:debug/guard` | Refuse la commande si le joueur n'est pas ZyoN (les autres fonctions debug commencent par elle). | zy:debug/collapse, zy:debug/event, zy:debug/info, zy:debug/max, zy:debug/oath_ready, zy:debug/overload, et 11 autres |
| `zy:debug/help` | Menu de débogage cliquable (/function zy:debug/help). Réservé aux tests. | — |
| `zy:debug/hud` | Raccourci vers cfg/hud_cycle. | zy:debug/help |
| `zy:debug/info` | Affiche l'état du réseau dans le chat. | zy:debug/help |
| `zy:debug/keys` | Raccourci vers cfg/help. | zy:debug/help |
| `zy:debug/max` | Palier 7, Flux plein, recharges à zéro. | zy:debug/help, zy:debug/oath_ready |
| `zy:debug/oath_ready` | Prépare un Serment : palier max, mannequins scellés. | zy:debug/help |
| `zy:debug/overload` | Prépare une surcharge pour la tester. | zy:debug/help |
| `zy:debug/points` | Donne 5 points d'augmentation. | zy:debug/help |
| `zy:debug/relay_line` | Aligne des vaches à 5, 12, 19, 26 blocs pour tester la chaîne de Relais. | zy:debug/help |
| `zy:debug/reset` | Remet le ZyoN à zéro (réseau, Résonance, augmentations). | zy:debug/help |
| `zy:debug/resonance_add` | Ajoute 1 000 de Résonance. | zy:debug/help |
| `zy:debug/seal_dummies` | Scelle tous les mannequins avec le sceau sélectionné. | zy:debug/help, zy:debug/oath_ready |
| `zy:debug/sidebar` | Affiche ou cache le tableau latéral de débogage. | zy:debug/help |
| `zy:debug/sidebar_off` | Cache le tableau latéral de débogage. | zy:debug/sidebar |
| `zy:debug/sidebar_tick` | Recopie les valeurs du ZyoN dans le tableau latéral zy.dbg (les noms de lignes sont des joueurs factices : « tier », « resonance »…). | zy:global_second |
| `zy:debug/sync` | Met la Sync à 100. | zy:debug/help |
| `zy:debug/tier/0` | Place le ZyoN au palier 0 (Résonance au seuil exact). | zy:debug/help |
| `zy:debug/tier/1` | Place le ZyoN au palier 1 (Résonance au seuil exact). | zy:debug/help |
| `zy:debug/tier/2` | Place le ZyoN au palier 2 (Résonance au seuil exact). | zy:debug/help |
| `zy:debug/tier/3` | Place le ZyoN au palier 3 (Résonance au seuil exact). | zy:debug/help, zy:debug/overload |
| `zy:debug/tier/4` | Place le ZyoN au palier 4 (Résonance au seuil exact). | zy:debug/help |
| `zy:debug/tier/5` | Place le ZyoN au palier 5 (Résonance au seuil exact). | zy:debug/help |
| `zy:debug/tier/6` | Place le ZyoN au palier 6 (Résonance au seuil exact). | zy:debug/help |
| `zy:debug/tier/7` | Place le ZyoN au palier 7 (Résonance au seuil exact). | zy:debug/help, zy:debug/max |

## `dial/`

Cadran de sélection des sceaux.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:dial/close` | Ferme la roue et charge la main avec le sceau choisi s'il est déverrouillé. | pouvoir wheel |
| `zy:dial/open` | Ouvre la roue des sceaux (touche maintenue). | pouvoir wheel |

## `emitter/`

L'Émetteur de lien : paquets lancés en main secondaire, recharge, niveaux Mk I à IV.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:emitter/apply` | Pose le sceau sur la cible du paquet, comme un toucher (seal/touch). | pouvoir emitter |
| `zy:emitter/deny_charge` | Tir refusé (charge) : notification et son d'échec. | zy:emitter/try |
| `zy:emitter/deny_empty` | Tir refusé (empty) : notification et son d'échec. | zy:emitter/try |
| `zy:emitter/deny_flux` | Tir refusé (flux) : notification et son d'échec. | zy:emitter/try, zy:multi/hack/aim |
| `zy:emitter/fire` | Fait apparaître le paquet (un item_display) devant le joueur et lui transmet propriétaire, mode et portée via des joueurs factices (#po, #pm, #pr). | zy:emitter/try |
| `zy:emitter/gain` | Un paquet de plus est prêt. | zy:emitter/recharge |
| `zy:emitter/none` | Pas d'Émetteur en main : efface l'indicateur. | zy:emitter/tick |
| `zy:emitter/owner_hit` | Prévient le tireur : sa main est rechargée pour 2 ticks pour que le pouvoir zy:emitter_hit pose le sceau à distance. | zy:emitter/packet_hit |
| `zy:emitter/packet_fizzle` | Le paquet s'éteint (portée atteinte ou bloc) : particules et disparition. | zy:emitter/packet_step |
| `zy:emitter/packet_hit` | Le paquet a touché un être : le désigne comme cible et prévient le ZyoN qui l'a tiré. | zy:emitter/packet_step |
| `zy:emitter/packet_init` | Initialise le paquet qui vient d'apparaître : tags, propriétaire, mode, portée, direction. | zy:emitter/fire |
| `zy:emitter/packet_step` | Un pas de 0,5 bloc : disparaît contre un bloc solide ; s'arrête sur un être vivant. | zy:emitter/packet_tick |
| `zy:emitter/packet_tick` | Fait avancer un paquet d'un bloc par tick, en deux pas de 0,5 bloc pour ne rien traverser. | zy:tick |
| `zy:emitter/recharge` | Avance la recharge des paquets. | zy:emitter/tick |
| `zy:emitter/tick` | Émetteur, à chaque tick : en main principale c'est le régleur (clic droit = jauge suivante), en main secondaire le lanceur (clic droit = tirer un paquet). Gère aussi la recharge des paquets et l'affichage. | zy:core/tick |
| `zy:emitter/tier` | Lit quel Émetteur (Mk I à IV) est en main secondaire, d'après son custom_model_data (7311 à 7314), puis en déduit portée, recharge et nombre de paquets. Sortie immédiate si aucune main ne tient de champignon sur un bâton (appelée deux fois par tick). | zy:emitter/tick, zy:link/aim |
| `zy:emitter/try` | Tentative de tir : refuse si la main n'est pas chargée, s'il n'y a plus de paquet ou si le Flux est trop bas ; sinon consomme un paquet et tire. | zy:emitter/tick |
| `zy:emitter/ui` | Encode l'état de l'Émetteur (max, paquets, recharge) dans un seul nombre pour le HUD. | zy:emitter/tick |
| `zy:emitter/ui_push` | Envoie ce nombre dans la ressource Apoli zy:emitter_ui, que le HUD lit. | zy:emitter/none, zy:emitter/ui |

## `ev/`

Événements de sceau : Pic, Dérive, Intrusion, Écho, Cascade.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:ev/casc_begin` | Cascade (rose) : deux porteurs à toucher en moins de 15 s. | zy:ev/start |
| `zy:ev/casc_fail` | Cascade ratée : Sync et contrecoup. | zy:ev/tick |
| `zy:ev/casc_hit` | Un des porteurs de la Cascade est touché ; si c'était le dernier, réussite. | zy:seal/touch |
| `zy:ev/casc_ok` | Cascade réussie : tous les sceaux régénérés, gros bonus. | zy:ev/casc_hit |
| `zy:ev/clear` | Retire tous les tags d'événement du porteur. | zy:ev/casc_fail, zy:ev/casc_hit, zy:ev/drift_fail, zy:ev/drift_ok, zy:ev/echo_miss, zy:ev/echo_ok, et 4 autres |
| `zy:ev/drift_begin` | Dérive (violet) : reste à moins de 6 blocs du porteur pendant 5 s. | zy:ev/start |
| `zy:ev/drift_fail` | Dérive perdue : le sceau perd de l'intégrité. | zy:ev/tick |
| `zy:ev/drift_ok` | Dérive stabilisée : sceau régénéré, Résonance, Sync. | zy:ev/tick |
| `zy:ev/echo_begin` | Écho (cyan) : touche le porteur avec un paquet de l'Émetteur. | zy:ev/start |
| `zy:ev/echo_miss` | Écho manqué. | zy:ev/tick |
| `zy:ev/echo_ok` | Écho réussi : paquets rechargés, Flux et Résonance. | zy:seal/touch |
| `zy:ev/intr_begin` | Intrusion Oméga (rouge) : touche le porteur avant 10 s ou le sceau saute. | zy:ev/start |
| `zy:ev/intr_fail` | Intrusion réussie : Wither, contrecoup, et le sceau du porteur tombe. | zy:ev/tick |
| `zy:ev/intr_ok` | Intrusion repoussée : Sync. | zy:seal/touch |
| `zy:ev/spike_begin` | Pic de signal (or) : touche le porteur avec une main chargée avant 10 s. | zy:ev/start |
| `zy:ev/spike_miss` | Pic manqué : la Sync baisse. | zy:ev/tick |
| `zy:ev/spike_ok` | Pic réussi : Résonance, gain et Sync. | zy:seal/touch |
| `zy:ev/start` | Choisit et lance un événement réseau sur un porteur au hasard. Le prochain est programmé entre 1 et 2 jours Minecraft (plus souvent aux hauts paliers). Les types débloqués dépendent du palier. | zy:core/pressure, zy:debug/event |
| `zy:ev/tick` | Chaque seconde, sur un porteur en événement : particules et compte à rebours ; à zéro, échec. | zy:core/pressure |

## `fx/`

Effets visuels et sonores.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:fx/scan/alteration` | Dessine au sol le cercle de balayage coloré du sceau alteration (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/alteration |
| `zy:fx/scan/anchor` | Dessine au sol le cercle de balayage coloré du sceau anchor (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/anchor |
| `zy:fx/scan/erase` | Dessine au sol le cercle de balayage coloré du sceau erase (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/erase |
| `zy:fx/scan/essence` | Dessine au sol le cercle de balayage coloré du sceau essence (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/essence |
| `zy:fx/scan/life` | Dessine au sol le cercle de balayage coloré du sceau life (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/life |
| `zy:fx/scan/momentum` | Dessine au sol le cercle de balayage coloré du sceau momentum (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/momentum |
| `zy:fx/scan/relay` | Dessine au sol le cercle de balayage coloré du sceau relay (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/relay |
| `zy:fx/scan/reveal` | Dessine au sol le cercle de balayage coloré du sceau reveal (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/reveal |
| `zy:fx/scan/siphon` | Dessine au sol le cercle de balayage coloré du sceau siphon (une particule par point du cercle, coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points). | zy:seal/apply/siphon |
| `zy:fx/tag_mine` | Marque (zy.fxt) les sceaux actifs du joueur pour un effet visuel. | pouvoir fx/ambient |

## `hud/`

Affichage tête haute : calcul des valeurs, envoi aux ressources Apoli, chronos animés, plaque de notification.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:hud/chrono` | Minuteurs autour du réticule, à chaque tick. L'anneau et l'arc haut-gauche sont animés par le client : on n'envoie qu'une fois le début, la durée et le mode, et le client anime seul (beaucoup moins de trafic). Les trois autres arcs changent une fois par seconde. Une valeur n'est renvoyée que si elle a changé (comparaison avec les scores zy.q*, qui gardent la dernière valeur envoyée). | zy:core/tick |
| `zy:hud/chrono/drift` | Arc bas-gauche : allumé en rouge pendant une Dérive de Sync (il n'y a plus de compte à rebours, la Dérive arrive au hasard). | zy:hud/chrono |
| `zy:hud/chrono/enc` | Encode un minuteur (couleur, unité, nombre de crans, crans remplis) en un seul entier pour une ressource Apoli. Entrées : #ct temps restant, #cm durée totale, #cn nombre de crans, #cr sens. Sortie : #ce. | zy:hud/chrono/drift, zy:hud/chrono/event, zy:hud/chrono/integ |
| `zy:hud/chrono/event` | Arc haut-droit : temps restant de l'événement réseau en cours. Renvoie 1 s'il y a quelque chose à afficher (« return 1 »), 0 sinon : l'appelant le lit avec « execute store result ». | zy:hud/chrono |
| `zy:hud/chrono/integ` | Arc bas-droit : intégrité du sceau le plus faible, quand il lui reste 30 s ou moins. | zy:hud/chrono |
| `zy:hud/chrono/push_bl` | Envoie l'arc bl à sa ressource Apoli et retient la valeur envoyée. | zy:hud/chrono |
| `zy:hud/chrono/push_br` | Envoie l'arc br à sa ressource Apoli et retient la valeur envoyée. | zy:hud/chrono |
| `zy:hud/chrono/push_tr` | Envoie l'arc tr à sa ressource Apoli et retient la valeur envoyée. | zy:hud/chrono |
| `zy:hud/chrono/s_ring` | Choisit le minuteur de l'anneau, par priorité : verrou, Serment, Impulsion, recharge, Transfusion, prêt. Le premier « t_* » qui renvoie 1 gagne. | zy:hud/chrono |
| `zy:hud/chrono/s_ring_push` | Envoie l'anneau au client seulement s'il a changé : début (temps de jeu + restant), mode et durée. Le client anime ensuite seul. | zy:hud/chrono/s_ring |
| `zy:hud/chrono/s_tl` | Choisit le minuteur de l'arc haut-gauche (main chargée). | zy:hud/chrono |
| `zy:hud/chrono/s_tl_push` | Envoie l'arc haut-gauche au client s'il a changé (même principe que s_ring_push). | zy:hud/chrono/s_tl |
| `zy:hud/chrono/t_charge` | Candidat « charge » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_tl |
| `zy:hud/chrono/t_ess` | Candidat « ess » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_tl |
| `zy:hud/chrono/t_lock` | Candidat « lock » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_ring |
| `zy:hud/chrono/t_oath` | Candidat « oath » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_ring |
| `zy:hud/chrono/t_pcd` | Candidat « pcd » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_ring |
| `zy:hud/chrono/t_pulse` | Candidat « pulse » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_ring |
| `zy:hud/chrono/t_ready` | Candidat « ready » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il est actif, sinon 0. | zy:hud/chrono/s_ring |
| `zy:hud/chrono_ready` | Impulsion rechargée : l'anneau extérieur clignote blanc 1 s et un carillon sonne. | zy:hud/chrono |
| `zy:hud/plate` | Plaque décorative derrière les notifications du haut de l'écran, à chaque tick : ouverture, balayage, fondu. Rien si aucun message n'est affiché. | zy:core/tick |
| `zy:hud/plate_lookup` | Table « numéro de notification → largeur de la plaque en pixels » (#pw), calculée par zy_plate.py en mesurant le texte anglais et français. Une table de « return run » est la façon la plus rapide de faire un switch en mcfunction. | zy:hud/plate_new |
| `zy:hud/plate_new` | Nouvelle notification : remet l'animation à zéro et cherche la largeur de la plaque. | zy:hud/plate |
| `zy:hud/plate_off` | Aucune notification : cache la plaque. | zy:hud/plate |
| `zy:hud/state` | Envoie l'état du ZyoN au HUD. Le HUD est dessiné par Apoli à partir de « ressources » (pouvoirs de type resource) : ce fichier recopie chaque score utile dans sa ressource avec « apoli:resource operation ». Le dessin lui-même est dans powers/hud/*.json. | zy:dial/close, zy:dial/open, zy:emitter/fire, zy:hud/update, zy:input/act_clear, zy:input/charge_lost, et 4 autres |
| `zy:hud/update` | Recalcule les pourcentages du HUD (Résonance dans le palier, jauge du sceau, Impulsion / Serment) puis appelle hud/state. | zy:core/death, zy:core/half, zy:core/pulse, zy:core/sever, zy:debug/reset, zy:debug/seal_dummies, et 21 autres |

## `input/`

Touches (pouvoirs Apoli de pression de touche) traduites en actions.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:input/act_clear` | Efface l'action en attente. | pouvoir place |
| `zy:input/charge_lost` | La charge est perdue (temps écoulé). | zy:input/charge_tick |
| `zy:input/charge_seal` | Charge la main pour sceller (5 s, 10 s avec l'augmentation Main tenace). | zy:dial/close, zy:input/p_release |
| `zy:input/charge_shatter` | Charge la main pour briser un sceau. | zy:input/p_release |
| `zy:input/charge_tick` | Main chargée, à chaque tick : décompte et particules près de la main. | zy:core/tick |
| `zy:input/p_armed_dissolve` | Son : la dissolution est armée. | zy:input/p_hold |
| `zy:input/p_armed_shatter` | Son : la rupture est armée. | zy:input/p_hold |
| `zy:input/p_hold` | Touche maintenue, à chaque tick : 0,5 s arme la rupture, 1,5 s arme la dissolution, 10 s annule. | zy:core/tick |
| `zy:input/p_press` | Touche principale enfoncée : commence à compter la durée d'appui. | pouvoir place |
| `zy:input/p_release` | Touche relâchée : la durée d'appui choisit l'action (zy.act) : 1 charger un sceau, 2 briser, 3 dissoudre, 4 se sceller soi-même (accroupi). | pouvoir place |
| `zy:input/p_reset` | Arrête le comptage de l'appui. | zy:debug/cooldowns, zy:input/p_hold, zy:input/p_release |

## `link/`

Le régleur : lecture et écriture des canaux d'un sceau visé avec l'Émetteur.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:link/aim` | Le régleur, à chaque tick. Émetteur en main principale = réglage (zy.tmode 1) ; touche V maintenue = lecture seule (zy.tmode 2). Lance un rayon depuis les yeux pour trouver le porteur visé, lit ses canaux, calcule quelles jauges il possède (zy.tch, un masque : 1 ENTRÉE, 2 SORTIE, 4 OPTION) puis envoie la carte au HUD. | zy:core/tick, zy:tune/down, zy:tune/next_seal, zy:tune/up |
| `zy:link/bopt/t3` | Option de l'Élan pour CE porteur : attirer, repousser ou laisse. | zy:link/opt_do, zy:tune/opt |
| `zy:link/bopt/t5` | Perception de ce porteur : passe d'Effacer à Révéler (change le tag de type zy.s5 → zy.s8). | zy:link/opt_do, zy:tune/opt |
| `zy:link/bopt/t6` | Transfusion de ce porteur : statistique cédée, armure, attaque ou PV max (palier 6 et Empreinte). | zy:link/opt_do, zy:tune/opt |
| `zy:link/bopt/t8` | Perception de ce porteur : passe de Révéler à Effacer (zy.s8 → zy.s5). | zy:link/opt_do, zy:tune/opt |
| `zy:link/digits` | Découpe #v1 / #v2 en chiffres (centaines, dizaines, unités) : le HUD dessine des chiffres, pas des nombres. | zy:link/aim, zy:link/net |
| `zy:link/ld` | Copie les canaux du sceau affiché (zy.i* / zy.o*) dans le brouillon du régleur (zy.lin / zy.lout). | zy:link/aim, zy:tune/down, zy:tune/up |
| `zy:link/net` | Rien en vue : carte « réseau », où seul le verrou de surcharge se règle. | zy:link/aim |
| `zy:link/opt` | Touche V + touche principale, ou jauge OPTION : change l'option du sceau visé (ou le verrou de surcharge si rien n'est visé). | zy:tune/opt |
| `zy:link/opt/p12` | Option du Relais : portée relayée à 50, 75 ou 100 %. | zy:link/opt_do |
| `zy:link/opt/p15` | Option de l'Ancre à la rupture : rappel ou échange de place. | zy:link/opt_do |
| `zy:link/opt/p16` | Verrou de surcharge : autorisée (un 4e sceau sur un être explose) ou bloquée (3 maximum). | zy:link/opt_do, zy:tune/down, zy:tune/up |
| `zy:link/opt/p3` | Option de la Vie : toi lié au partage des blessures (envoi et réception), ou isolé (envoi seul). | zy:link/opt_do |
| `zy:link/opt/p6` | Option de l'Altération : partager les effets néfastes, bénéfiques ou tous. | zy:link/opt_do |
| `zy:link/opt_do` | Aiguillage de l'option selon le type de sceau affiché (zy.lct) : options du réseau entier (p3, p6, p12, p15, p16) ou option propre au porteur (bopt/t3, t5, t6, t8). | zy:link/opt |
| `zy:link/optb/p12` | Même option que link/opt/p12, dans l'autre sens (molette vers le bas). | zy:tune/opt |
| `zy:link/optb/p15` | Même option que link/opt/p15, dans l'autre sens (molette vers le bas). | zy:tune/opt |
| `zy:link/optb/p3` | Même option que link/opt/p3, dans l'autre sens (molette vers le bas). | zy:tune/opt |
| `zy:link/optb/p6` | Même option que link/opt/p6, dans l'autre sens (molette vers le bas). | zy:tune/opt |
| `zy:link/read` | Lit le sceau affiché du porteur visé : type (#lt), rang et nombre de ses sceaux (#li / #ln), mode (#lm) et valeurs en direct (#v1 / #v2) pour la ligne sous l'anneau. | zy:link/aim |
| `zy:link/step` | Un pas du rayon du régleur (0,5 bloc) : s'arrête sur le premier porteur (tag zy.tun) ou sur un bloc opaque ; les blocs de #zy:see_through sont traversés. | zy:link/aim |
| `zy:link/sv` | Réécrit le brouillon du régleur dans les canaux du sceau affiché. Le couple ld / sv permet d'écrire un seul code de réglage pour huit sceaux qui ont chacun leurs propres scores. | zy:tune/down, zy:tune/reset, zy:tune/up |
| `zy:link/val/life` | Valeur en direct affichée sous l'anneau pour un porteur de life (#v1, #v2), avec la même formule que l'effet réel pour que l'affichage ne mente pas. | zy:link/read |
| `zy:link/val/momentum` | Valeur en direct affichée sous l'anneau pour un porteur de momentum (#v1, #v2), avec la même formule que l'effet réel pour que l'affichage ne mente pas. | zy:link/read |
| `zy:link/val/siphon` | Valeur en direct affichée sous l'anneau pour un porteur de siphon (#v1, #v2), avec la même formule que l'effet réel pour que l'affichage ne mente pas. | zy:link/read |
| `zy:link/val/transfusion` | Valeur en direct affichée sous l'anneau pour un porteur de transfusion (#v1, #v2), avec la même formule que l'effet réel pour que l'affichage ne mente pas. | zy:link/read |

## `menu/`

Pages de la console graphique.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:menu/open` | Ouvre la console (fenêtre apoli:gui) : retire puis redonne le pouvoir zy:ui/open_menu, qui ouvre la fenêtre au moment où il est accordé. Astuce : « power revoke » puis « power grant » relance un pouvoir. | zy:cfg/run |

## `mr/`

Résistance magique d'un porteur, tirée de son armure.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:mr/calc` | Résistance magique de l'être : additionne des points selon chaque pièce d'armure (prédicats zy:mr/*), puis décide s'il résiste au sceau (tag zy.reject) ou s'il en atténue l'effet (zy.resist). | zy:core/second, zy:seal/place_check |

## `msg/`

Messages et notifications.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:msg/aim_none` | Notification « aim_none » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:aim/none |
| `zy:msg/anchor_none` | Notification « anchor_none » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:type/anchor/self |
| `zy:msg/backlash` | Notification « backlash » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:network/collapse |
| `zy:msg/blackout` | Notification « blackout » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/blackout |
| `zy:msg/boot` | Notification « boot » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:origin/fresh |
| `zy:msg/casc_fail` | Notification « casc_fail » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/casc_fail |
| `zy:msg/casc_ok` | Notification « casc_ok » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/casc_ok |
| `zy:msg/charge_lost` | Notification « charge_lost » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:input/charge_lost |
| `zy:msg/charge_seal` | Notification « charge_seal » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:input/charge_seal |
| `zy:msg/charge_shatter` | Notification « charge_shatter » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:input/charge_shatter |
| `zy:msg/critical` | Notification « critical » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/critical |
| `zy:msg/dissolved` | Notification « dissolved » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/dissolve |
| `zy:msg/drained` | Notification « drained » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | — |
| `zy:msg/drift` | Notification « drift » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/drift, zy:core/drift_roll |
| `zy:msg/drift_fail` | Notification « drift_fail » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/drift_fail |
| `zy:msg/drift_ok` | Notification « drift_ok » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/drift_ok |
| `zy:msg/echo_miss` | Notification « echo_miss » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/echo_miss |
| `zy:msg/echo_ok` | Notification « echo_ok » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/echo_ok |
| `zy:msg/ev_casc` | Notification « ev_casc » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/start |
| `zy:msg/ev_drift` | Notification « ev_drift » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/drift_begin |
| `zy:msg/ev_echo` | Notification « ev_echo » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/echo_begin |
| `zy:msg/ev_intr` | Notification « ev_intr » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/intr_begin |
| `zy:msg/ev_spike` | Notification « ev_spike » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/spike_begin |
| `zy:msg/foreign` | Notification « foreign » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:multi/team/interfere |
| `zy:msg/full` | Notification « full » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/full_siphon` | Notification « full_siphon » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/intr_fail` | Notification « intr_fail » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/intr_fail |
| `zy:msg/intr_ok` | Notification « intr_ok » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/intr_ok |
| `zy:msg/link_cut` | Notification « link_cut » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:network/link_cut |
| `zy:msg/link_restored` | Notification « link_restored » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:network/wake |
| `zy:msg/locked_oath` | Notification « locked_oath » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/locked_tier` | Notification « locked_tier » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/no_consent` | Notification « no_consent » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:pact/ask |
| `zy:msg/not_living` | Notification « not_living » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/not_mine` | Notification « not_mine » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/shatter_logic |
| `zy:msg/not_self` | Notification « not_self » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/oath` | Notification « oath » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/oath |
| `zy:msg/oath_end` | Notification « oath_end » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/oath_end |
| `zy:msg/overload` | Notification « overload » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:network/overload_start |
| `zy:msg/points` | Notification « points » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:aug/owe |
| `zy:msg/pulse` | Notification « pulse » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/pulse_logic |
| `zy:msg/pulse_cd` | Notification « pulse_cd » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/pulse_logic |
| `zy:msg/pulse_hunger` | Notification « pulse_hunger » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/pulse_logic |
| `zy:msg/pulse_tier` | Notification « pulse_tier » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/pulse_logic |
| `zy:msg/purged` | Notification « purged » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/death |
| `zy:msg/refreshed` | Notification « refreshed » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/refresh |
| `zy:msg/resisted` | Notification « resisted » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/rejected |
| `zy:msg/saturated` | Notification « saturated » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/place_check |
| `zy:msg/select/alteration` | Sélectionne le sceau « alteration » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/anchor` | Sélectionne le sceau « anchor » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/erase` | Sélectionne le sceau « erase » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/essence` | Sélectionne le sceau « essence » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/life` | Sélectionne le sceau « life » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/momentum` | Sélectionne le sceau « momentum » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/relay` | Sélectionne le sceau « relay » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step |
| `zy:msg/select/reveal` | Sélectionne le sceau « reveal » dans la roue (zy.sel), l'annonce et met le HUD à jour. | — |
| `zy:msg/select/siphon` | Sélectionne le sceau « siphon » dans la roue (zy.sel), l'annonce et met le HUD à jour. | zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step, zy:core/swap_to_siphon |
| `zy:msg/shattered` | Notification « shattered » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/shatter_logic |
| `zy:msg/signal_lost` | Notification « signal_lost » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:network/sleep |
| `zy:msg/signature` | Notification « signature » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:core/signature_lock |
| `zy:msg/source_drained` | Notification « source_drained » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | — |
| `zy:msg/spike_miss` | Notification « spike_miss » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/spike_miss |
| `zy:msg/spike_ok` | Notification « spike_ok » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:ev/spike_ok |
| `zy:msg/unstable` | Notification « unstable » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi » (un numéro) de l'affichage évite de répéter le texte partout. | zy:seal/wear |

## `multi/`

Multijoueur : équipes, pacte durable, piratage, contrats, boss Dérive, réactions aux autres origines.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:multi/bond/chat` | Bouton [LIEN DURABLE] du chat (/trigger zy.ok set -3) : demande un lien durable au ZyoN. | zy:pact/neg |
| `zy:multi/bond/level` | Le lien durable monte de niveau : message et son. | zy:multi/bond/tick |
| `zy:multi/bond/sworn` | Lien durable accepté : le joueur garde une part de Résonance en bonus passif. | zy:pact/accept |
| `zy:multi/bond/tick` | Porteur lié pour de bon, chaque seconde : compte le temps passé ensemble (zy.lres) et donne Chance (10 min), Célérité (1 h), Héros du village (4 h). | zy:multi/second |
| `zy:multi/boss/can` | Un événement Dérive vient d'être tiré : devient le boss du serveur s'il y a au moins 2 ZyoN connectés et aucun boss déjà sorti. | zy:ev/start |
| `zy:multi/boss/cap` | Retire du nombre de sceaux (zy.cap) les places volées par la Dérive, sans descendre sous 1. | zy:core/stats |
| `zy:multi/boss/escape` | La Dérive s'enfuit : boss retiré, places de sceau rendues. | zy:admin/drift_end, zy:multi/boss/missing, zy:multi/boss/second |
| `zy:multi/boss/gone_msg` | Message : la Dérive s'est dissipée. | zy:multi/boss/escape |
| `zy:multi/boss/hit` | Un joueur a frappé la Dérive (progrès caché zy:multi/drift_hit) : il compte comme combattant 10 s. Le progrès est aussitôt révoqué pour pouvoir se redéclencher : astuce classique pour détecter un événement. | — |
| `zy:multi/boss/missing` | La Dérive n'est plus trouvable : après 10 s, elle s'enfuit. | zy:multi/boss/second |
| `zy:multi/boss/reward` | Récompense : un ZyoN gagne 600 de Résonance + 400 par sceau volé et +30 de Sync ; les autres joueurs, de l'expérience. | zy:multi/boss/won |
| `zy:multi/boss/rise_msg` | Message : la Dérive a pris forme. | zy:multi/boss/spawn |
| `zy:multi/boss/second` | Chaque seconde tant que la Dérive est là : barre de vie, résistance sauf si deux joueurs frappent en 10 s, vague de vol de sceaux, fuite si on la laisse seule. | zy:multi/global |
| `zy:multi/boss/spawn` | La Dérive prend forme près d'un ZyoN : PV 60 + 40 par ZyoN en ligne (400 max). | zy:admin/drift_start, zy:ev/start |
| `zy:multi/boss/steal` | Arrache un sceau au hasard au réseau du ZyoN (3 au plus) : une place de sceau en moins tant que la Dérive vit (zy.stol). | zy:multi/boss/spawn, zy:multi/boss/wave |
| `zy:multi/boss/summon` | Invoque le vex géant et sa barre de boss. Fonction à MACRO : les lignes qui commencent par « $ » reçoivent $(hp) depuis le stockage zy:m boss (« function … with storage zy:m boss »). | zy:multi/boss/spawn |
| `zy:multi/boss/wave` | Vague : la Dérive vole un sceau à un ZyoN proche au hasard. | zy:multi/boss/second |
| `zy:multi/boss/won` | La Dérive est tuée (progrès caché zy:multi/drift_kill) : récompenses et retour des sceaux. | — |
| `zy:multi/ct/announce` | Annonce le contrat du jour dans le chat. | zy:multi/ct/reset |
| `zy:multi/ct/done` | Contrat rempli : Résonance payée, ×1,5 si le partenaire de pacte est à moins de 48 blocs. | zy:multi/ct/second |
| `zy:multi/ct/new` | Nouveau jour Minecraft : tire le contrat du jour (type et objectif) pour tous les ZyoN. | zy:admin/contract_new, zy:multi/global |
| `zy:multi/ct/reset` | Le ZyoN découvre le contrat du jour : remet sa progression à zéro et l'annonce. | zy:multi/ct/second |
| `zy:multi/ct/rew` | Calcule la récompense du contrat : base + 300 par palier (#rw). | zy:multi/ct/announce, zy:multi/ct/done, zy:multi/ct/status |
| `zy:multi/ct/second` | Chaque seconde : vérifie si le contrat du jour est rempli. | zy:multi/second |
| `zy:multi/ct/status` | /trigger zy.cfg set 6 : affiche le contrat du jour et sa progression. | zy:cfg/run |
| `zy:multi/global` | Multijoueur, une fois par seconde pour tout le serveur : appariement des partenaires de pacte, nouveau contrat à chaque nouveau jour Minecraft, boss de la Dérive. | zy:global_second |
| `zy:multi/hack/aim` | Piratage en PvP : le ZyoN vise à l'Émetteur le porteur d'un autre ZyoN et reste accroupi 3 s (5 s contre un Pare-feu). Le compteur zy.hkp repart de zéro si la cible change. | zy:link/aim |
| `zy:multi/hack/alarm` | Alarme d'intrusion chez la victime. | zy:multi/hack/alert |
| `zy:multi/hack/alert` | Prévient la victime au premier tick du piratage. | zy:multi/hack/aim |
| `zy:multi/hack/cut` | Coupure : le sceau piraté est détruit. | zy:multi/hack/done |
| `zy:multi/hack/cut_msg` | Message : pas de place, lien coupé. | zy:multi/hack/done |
| `zy:multi/hack/done` | Piratage terminé : le sceau est volé si ton réseau a la place (jamais une Transfusion), sinon le lien est coupé. | zy:multi/hack/aim |
| `zy:multi/hack/hint` | Indice : « accroupis-toi pour pirater ». | zy:multi/hack/aim |
| `zy:multi/hack/steal` | Vol : le sceau et son anneau changent de propriétaire (zy.owner) et rejoignent ton réseau. | zy:multi/hack/done |
| `zy:multi/hack/victim` | Message et perte de Sync chez la victime du piratage. | zy:multi/hack/done |
| `zy:multi/prof/apply_all` | Applique le profil actif à tous les porteurs du ZyoN. | zy:multi/prof/use1, zy:multi/prof/use2, zy:multi/prof/use3 |
| `zy:multi/prof/cycle` | Émetteur en main, rien de visé, clic droit : profil suivant. | zy:tune/click |
| `zy:multi/prof/fresh` | Applique le profil actif à un sceau qui vient d'être posé. | zy:seal/apply |
| `zy:multi/prof/grab` | Lit les jauges du dernier porteur réglé dans #c0 … #c8. | zy:multi/prof/save |
| `zy:multi/prof/init` | Valeurs d'usine des 3 profils d'Émetteur, la première fois (« unless score … matches 0.. » = seulement si le score n'existe pas encore). | zy:multi/prof/apply_all, zy:multi/prof/fresh, zy:multi/prof/receive, zy:multi/prof/save, zy:multi/prof/share |
| `zy:multi/prof/load` | Charge le profil n° #sp dans les variables #c0 … #c8 (une par jauge). | zy:multi/prof/apply_all, zy:multi/prof/fresh, zy:multi/prof/save, zy:multi/prof/share |
| `zy:multi/prof/msg_noaim` | Refus (noaim) : notification et son. | zy:multi/prof/save |
| `zy:multi/prof/msg_nomate` | Refus (nomate) : notification et son. | zy:multi/prof/share |
| `zy:multi/prof/msg_none` | Refus (none) : notification et son. | zy:multi/prof/save, zy:multi/prof/share |
| `zy:multi/prof/off` | Désactive les profils. | pouvoir menu, zy:cfg/run |
| `zy:multi/prof/receive` | Reçoit le profil du partenaire. | zy:multi/prof/share |
| `zy:multi/prof/save` | Enregistre les réglages du dernier porteur réglé dans le profil actif. | pouvoir menu, zy:cfg/run |
| `zy:multi/prof/set` | Applique #c0 … #c8 à toutes les jauges d'un porteur. | zy:multi/prof/apply_all, zy:seal/apply |
| `zy:multi/prof/share` | Envoie le profil actif au partenaire de pacte. | pouvoir menu, zy:cfg/run |
| `zy:multi/prof/store` | Écrit #c0 … #c8 dans le profil n° #sp. | zy:multi/prof/receive, zy:multi/prof/save |
| `zy:multi/prof/use1` | Active le profil 1 et l'applique à tout le réseau. | pouvoir menu, zy:cfg/run, zy:multi/prof/cycle |
| `zy:multi/prof/use2` | Active le profil 2 et l'applique à tout le réseau. | pouvoir menu, zy:cfg/run, zy:multi/prof/cycle |
| `zy:multi/prof/use3` | Active le profil 3 et l'applique à tout le réseau. | pouvoir menu, zy:cfg/run, zy:multi/prof/cycle |
| `zy:multi/react/far` | Les porteurs d'Ancre marqués zy.far rejoignent le réseau à portée double. Fonction à macro : $(rx) vient du stockage zy:m r. | zy:network/links |
| `zy:multi/react/reveal` | Révèle un être invisible (lueur 2 s, tag zy.revd). | zy:multi/react/second |
| `zy:multi/react/second` | Réactions aux autres origines, d'après leur comportement et non leur nom : téléporteurs → Ancre à portée double ; immunisés au feu → pas de feu par l'Altération ; planeurs → l'Élan laisse leur vol ; invisibles sous Perception → révélés. | zy:multi/second |
| `zy:multi/react/tp` | Joueur scellé, chaque tick : un saut de 12 blocs ou plus en un tick = téléportation (perle ou pouvoir d'origine). Compare la position avec celle du tick précédent. La position est lue une seule fois (copie dans le stockage zy:m tp) au lieu de trois lectures NBT du joueur. | zy:tick |
| `zy:multi/react/tp_cmp` | Calcule l'écart de position (valeurs absolues) avec le tick précédent et marque zy.xtp. | zy:multi/react/tp |
| `zy:multi/second` | Multijoueur, chaque seconde, pour un ZyoN : réactions aux autres origines, liens durables, partage de Flux avec le partenaire, contrat du jour. | zy:core/second |
| `zy:multi/team/give` | Transfert de Flux entre partenaires (coût d'un côté, gain de l'autre) et particules. | zy:multi/team/share |
| `zy:multi/team/interfere` | Tu vises un être déjà scellé par un autre ZyoN : message d'interférence, ou « porteur du partenaire » si c'est ton partenaire. | zy:seal/place_check |
| `zy:multi/team/interfered` | Message chez le propriétaire : un autre ZyoN a visé ton porteur. | zy:multi/team/interfere |
| `zy:multi/team/mate_bearer` | Message : c'est un porteur de ton partenaire, règle-le à l'Émetteur. | zy:multi/team/interfere |
| `zy:multi/team/pair` | Cherche le partenaire de ce ZyoN. | zy:multi/team/pairs |
| `zy:multi/team/pair2` | Inscrit le lien de partenaires des deux côtés. | zy:multi/team/pair |
| `zy:multi/team/pairs` | Partenaires : deux ZyoN dont l'un fait confiance à l'autre (zy.trust = identifiant de pacte). Remplit zy.mate (pacte du partenaire) et zy.mid (son zy.id). | zy:multi/global |
| `zy:multi/team/share` | Toutes les 2 s, à moins de 48 blocs : le partenaire le plus riche donne 1 Flux, l'autre en reçoit 0,8. | zy:multi/second |
| `zy:multi/team/tun` | Émetteur en main : marque les êtres que le rayon du régleur peut choisir. zy.tun = tes porteurs ; zy.tunm = ceux du partenaire (réglables) ; zy.tunx = ceux des autres en PvP (piratables). | zy:link/aim |

## `network/`

Le réseau : propagation par sauts, Relais, câbles, signal, surcharge.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:network/backlash` | Contrecoup : le réseau blesse le ZyoN (2 dégâts, 1 avec l'augmentation Pare-chocs) et coûte 2 Flux. Type de dégât zy:backlash, pour que le message de mort soit le bon. | zy:core/blackout, zy:ev/casc_fail, zy:ev/intr_fail, zy:network/collapse, zy:network/link_cut |
| `zy:network/blast` | Inflige $(d) dégâts de surcharge à @s de la part du ZyoN. Fonction à macro : « damage » n'accepte pas un score, alors on passe par un stockage. | zy:network/explode |
| `zy:network/cable` | Câble d'un porteur vers le nœud vers lequel il est relié (zy.up). | zy:network/cables |
| `zy:network/cable_step` | Un pas de particule du câble, jusqu'au nœud amont (récursif). | zy:network/cable |
| `zy:network/cable_up` | Marque le nœud amont (un saut de moins) le plus proche. Macro : $(h). | zy:network/cable, zy:network/flow_link |
| `zy:network/cables` | Dessine les câbles visibles du réseau (une fois par seconde). | zy:core/second |
| `zy:network/collapse` | Effondrement : contrecoup, coût et effets. | zy:network/dormant_tick, zy:seal/wear |
| `zy:network/dormant_tick` | Sceau endormi, chaque seconde : particules grises ; au bout de 30 s (sauf augmentation Persistance) le lien casse et le réseau mord. | zy:network/links |
| `zy:network/explode` | Explosion de surcharge : dégâts autour (zy.blast), progrès, sceaux retirés. Passe la valeur des dégâts par le stockage zy:m b.d pour l'utiliser dans la macro network/blast. | zy:network/overload_tick |
| `zy:network/flow` | Impulsions animées le long des liens, tous les 2 ticks, visibles par le ZyoN seul : couleur = sceau, sens = sens du flux, état = surcharge / incident / extinction. | zy:core/tick |
| `zy:network/flow_col` | Choisit la couleur et le sens des impulsions de ce lien (#dir : 0 vers le porteur, 1 vers le ZyoN, 2 les deux). | zy:network/flow_link |
| `zy:network/flow_link` | Impulsions d'un lien : trouve le nœud amont et la distance. | zy:network/flow |
| `zy:network/flow_p` | Une particule colorée. Macro : la couleur $(r) $(g) $(b) et la taille $(s) viennent du stockage. | zy:network/flow_step |
| `zy:network/flow_step` | Un pas des impulsions le long du lien (récursif). | zy:network/flow_link |
| `zy:network/join` | Le porteur rejoint le réseau : son nombre de sauts = celui du voisin relié le plus proche + 1. | zy:multi/react/far, zy:network/spread |
| `zy:network/join_relay` | Le porteur rejoint le réseau par un Relais (portée relayée). | zy:network/spread |
| `zy:network/link_cut` | Prévient le ZyoN que le lien est coupé (contrecoup et message). | zy:network/link_report |
| `zy:network/link_report` | Un sceau a cassé hors du contexte de son ZyoN : retrouve le propriétaire pour le prévenir. | zy:ring/follow |
| `zy:network/links` | Recalcule chaque seconde qui est relié au ZyoN. Le ZyoN est la source (zy.hop = -1) ; network/spread est appelé 6 fois : chaque appel ajoute un « saut » (un porteur proche d'un porteur déjà relié rejoint le réseau). C'est une propagation en largeur sans boucle, plafonnée à 6 sauts. Les porteurs non joints s'endorment, ceux qui reviennent se réveillent. | zy:core/second |
| `zy:network/overload_check` | Un être porte 4 sceaux ou plus : lance la surcharge (si elle est autorisée). | zy:core/second |
| `zy:network/overload_start` | Début de la surcharge : 2 s de bourdonnement avant l'explosion. | zy:network/overload_check |
| `zy:network/overload_tick` | Surcharge en cours, à chaque tick : pulsation de particules ; à zéro, explosion. | zy:core/tick |
| `zy:network/relay_check` | Accorde le progrès « Relais » quand un porteur relié est au-delà de la portée directe. | zy:network/links |
| `zy:network/signal` | Force du signal d'un porteur : baisse de 20 % par saut (10 % avec l'augmentation Antenne). | zy:network/links |
| `zy:network/sleep` | Le porteur sort de portée : son sceau s'endort (tag zy.dormant), il ne coûte ni ne rapporte plus. | zy:core/critical, zy:debug/collapse, zy:network/links |
| `zy:network/spread` | Un saut de propagation : tout porteur à portée (zy.range) d'un porteur relié, ou à portée relayée (r2) d'un Relais relié, rejoint le réseau. Fonction à macro : $(r) et $(r2) viennent du stockage zy:m r. | zy:network/links |
| `zy:network/wake` | Le porteur revient à portée : son sceau se réveille et reprend ses PV de référence. | zy:network/links |

## `origin/`

Gain et perte de l'origine : nettoyage complet du joueur.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:origin/added` | L'origine ZyoN vient d'être (re)donnée : initialise si besoin, puis statistiques et HUD. | pouvoir lifecycle |
| `zy:origin/cleanup` | Nettoyage complet quand l'origine est retirée ou remplacée (appelé à la fin de origin/wipe) : coupe les liens que les autres joueurs gardaient vers ce ZyoN (pacte, demande en attente, lien durable, partenaire), remet à zéro ses scores d'opérateur, retire ses modificateurs d'Élan / Transfusion et ses tags temporaires. S'il est lui-même porteur d'un autre ZyoN (tag zy.m), ses scores de porteur sont gardés. | zy:origin/wipe |
| `zy:origin/fresh` | Premier choix de l'origine : identifiant, réglages par défaut, premier événement dans 1-2 jours. | pouvoir lifecycle, zy:origin/added |
| `zy:origin/wipe` | L'origine est retirée : coupe le réseau, puis efface tous les scores du joueur (wipe_all), ou seulement ceux d'opérateur s'il porte lui-même un sceau d'un autre ZyoN (wipe_op). | pouvoir lifecycle |
| `zy:origin/wipe_all` | Efface tous les scores, tags et progrès ZyoN du joueur (« scoreboard players reset »). | zy:origin/wipe |
| `zy:origin/wipe_op` | Efface les scores d'opérateur du joueur mais garde ceux de porteur : il reste scellé par un autre ZyoN. | zy:origin/wipe |

## `pact/`

Le pacte entre deux joueurs : demande, acceptation, refus, révocation.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:pact/accept` | Pacte accepté (/trigger zy.ok set <pacte>) : le joueur fait confiance au ZyoN (zy.trust). | zy:multi/bond/chat, zy:tick |
| `zy:pact/ask` | Le joueur visé n'a pas encore accepté de pacte avec ce ZyoN : lui envoie une demande. | zy:seal/place_check |
| `zy:pact/ask_msg` | Message de demande de pacte avec boutons cliquables. Macro : identifiant du pacte. | zy:pact/ask_target |
| `zy:pact/ask_target` | Reçoit la demande de pacte (une seule fois par 5 s) et ouvre la fenêtre ACCEPTER / REFUSER. | zy:pact/ask |
| `zy:pact/neg` | Valeurs négatives de /trigger zy.ok : -1 rompre le pacte, -2 refuser, -3 lien durable. | zy:tick |
| `zy:pact/pid` | Identifiant de pacte permanent : zy.id change à chaque mort, le pacte ne doit pas changer. | zy:core/begin |
| `zy:pact/rearm` | Remet le trigger zy.ok à zéro et l'autorise de nouveau (un trigger se désactive après usage). | zy:multi/bond/chat, zy:pact/accept, zy:pact/neg |
| `zy:pact/refuse` | Refus : prévient le ZyoN. | zy:pact/neg |
| `zy:pact/revoke` | Le joueur rompt le pacte : son sceau tombe (en PvP il reste, avec un avertissement). | zy:pact/neg |
| `zy:pact/sealed_msg` | Prévient un joueur qu'il vient d'être scellé, avec le bouton pour rompre. | zy:seal/apply |
| `zy:pact/told_ok` | Confirme au ZyoN que le pacte est accepté. | zy:pact/accept |

## `prog/`

Progression : Empreintes, découvertes, usure du Siphon, clefs de l'arbre.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:prog/av/c2` | Étape n° 2 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, 7 Wither ou cité antique) : la marque zy.av2 si elle est atteinte maintenant. | zy:prog/av/detect |
| `zy:prog/av/c3` | Étape n° 3 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, 7 Wither ou cité antique) : la marque zy.av3 si elle est atteinte maintenant. | zy:prog/av/detect |
| `zy:prog/av/c4` | Étape n° 4 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, 7 Wither ou cité antique) : la marque zy.av4 si elle est atteinte maintenant. | zy:prog/av/detect |
| `zy:prog/av/c5` | Étape n° 5 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, 7 Wither ou cité antique) : la marque zy.av5 si elle est atteinte maintenant. | zy:prog/av/detect |
| `zy:prog/av/c6` | Étape n° 6 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, 7 Wither ou cité antique) : la marque zy.av6 si elle est atteinte maintenant. | zy:prog/av/detect |
| `zy:prog/av/c7` | Étape n° 7 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, 7 Wither ou cité antique) : la marque zy.av7 si elle est atteinte maintenant. | zy:prog/av/detect |
| `zy:prog/av/capped` | Première fois que la Résonance bute à ce palier : notification « signal plafonné » et énigme de l'étape qui ouvre la suite (zy.avn). | zy:prog/gate |
| `zy:prog/av/detect` | Chaque seconde : vérifie les étapes de l'aventure pas encore atteintes (prog/av/c2 à c7). | zy:prog/second |
| `zy:prog/av/migrate` | Une seule fois par ZyoN (zy.avv) : donne les étapes des paliers déjà atteints, pour que personne ne perde de palier. | zy:prog/second |
| `zy:prog/av/open` | Une étape vient d'être atteinte : le plafond peut se lever (prog/gate décide), notification si la Résonance était plafonnée (zy.avn). | zy:prog/av/c2, zy:prog/av/c3, zy:prog/av/c4, zy:prog/av/c5, zy:prog/av/c6, zy:prog/av/c7 |
| `zy:prog/av/open_note` | Notification « le réseau s'ouvre » quand une étape débloque la Résonance. | zy:prog/av/open |
| `zy:prog/count` | Compte les Empreintes obtenues (zy.prn). | zy:prog/migrate, zy:prog/print/g2, zy:prog/print/g3, zy:prog/print/g4, zy:prog/print/g5, zy:prog/print/g6, et 7 autres |
| `zy:prog/detect` | Surveille les Empreintes qui manquent encore, chaque seconde : chacune est liée à un exploit du joueur (2 porteurs à 48 blocs de toi et l'un de l'autre pendant 60 s, élytres ou cheval 30 s, 4 effets, noir 3 min, 100 PV soignés, perle à 30 blocs après le Nether). Chaque exploit réussi appelle prog/print/trN (une trace). Décompte aussi les recharges zy.pcN et zy.pcg (1 h de jeu entre deux traces). | zy:prog/second |
| `zy:prog/disc/b` | Découverte d'un biome rare : Résonance (#rw), Sync, notification. | zy:prog/disc/r/b_bamboo, zy:prog/disc/r/b_basalt, zy:prog/disc/r/b_cherry, zy:prog/disc/r/b_deep_dark, zy:prog/disc/r/b_end_islands, zy:prog/disc/r/b_eroded, et 6 autres |
| `zy:prog/disc/r/b_bamboo` | Récompense de l'avancement caché zy:disc/b_bamboo (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_basalt` | Récompense de l'avancement caché zy:disc/b_basalt (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_cherry` | Récompense de l'avancement caché zy:disc/b_cherry (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_deep_dark` | Récompense de l'avancement caché zy:disc/b_deep_dark (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_end_islands` | Récompense de l'avancement caché zy:disc/b_end_islands (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_eroded` | Récompense de l'avancement caché zy:disc/b_eroded (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_flower_forest` | Récompense de l'avancement caché zy:disc/b_flower_forest (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_ice_spikes` | Récompense de l'avancement caché zy:disc/b_ice_spikes (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_jagged` | Récompense de l'avancement caché zy:disc/b_jagged (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_mangrove` | Récompense de l'avancement caché zy:disc/b_mangrove (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_mushroom` | Récompense de l'avancement caché zy:disc/b_mushroom (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/b_warped` | Récompense de l'avancement caché zy:disc/b_warped (première visite de ce biome rare) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_ancient_city` | Récompense de l'avancement caché zy:disc/s_ancient_city (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_bastion` | Récompense de l'avancement caché zy:disc/s_bastion (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_desert_pyramid` | Récompense de l'avancement caché zy:disc/s_desert_pyramid (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_end_city` | Récompense de l'avancement caché zy:disc/s_end_city (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_fortress` | Récompense de l'avancement caché zy:disc/s_fortress (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_igloo` | Récompense de l'avancement caché zy:disc/s_igloo (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_jungle_pyramid` | Récompense de l'avancement caché zy:disc/s_jungle_pyramid (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_mansion` | Récompense de l'avancement caché zy:disc/s_mansion (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_monument` | Récompense de l'avancement caché zy:disc/s_monument (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_ocean_ruin` | Récompense de l'avancement caché zy:disc/s_ocean_ruin (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_outpost` | Récompense de l'avancement caché zy:disc/s_outpost (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_shipwreck` | Récompense de l'avancement caché zy:disc/s_shipwreck (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_stronghold` | Récompense de l'avancement caché zy:disc/s_stronghold (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_swamp_hut` | Récompense de l'avancement caché zy:disc/s_swamp_hut (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_trail_ruins` | Récompense de l'avancement caché zy:disc/s_trail_ruins (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/r/s_trial_chambers` | Récompense de l'avancement caché zy:disc/s_trial_chambers (première visite de cette structure) : seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard. | — |
| `zy:prog/disc/s` | Découverte d'une structure : Résonance (#rw), Sync, notification. | zy:prog/disc/r/s_ancient_city, zy:prog/disc/r/s_bastion, zy:prog/disc/r/s_desert_pyramid, zy:prog/disc/r/s_end_city, zy:prog/disc/r/s_fortress, zy:prog/disc/r/s_igloo, et 10 autres |
| `zy:prog/explore` | Rangs d'explorateur : 3, 10 et 20 découvertes. | zy:prog/disc/b, zy:prog/disc/s |
| `zy:prog/explore_note` | Notification : nouveau rang d'explorateur. | zy:prog/explore |
| `zy:prog/gate` | Verrous d'aventure, juste après le calcul du palier (core/stats) : le palier k (2 à 7) demande l'étape zy.avk. Sans elle, le palier est ramené au dernier permis et la Résonance s'arrête juste sous le seuil suivant. Rien tant que la migration (zy.avv) n'a pas eu lieu. | zy:core/stats |
| `zy:prog/heal` | Résonance pour les soins de Vie donnés à un allié (pas à un monstre ni à soi), ×2 par dixième de PV. | zy:type/life/spread |
| `zy:prog/key/burst` | Clef Surcharge : la charge en réserve déclenche l'Impulsion pendant sa recharge. | zy:core/pulse_logic |
| `zy:prog/key/overcharge` | Clef Surcharge : 3 Flux de surplus rechargent l'Impulsion 10 s plus vite, ou mettent une deuxième charge en réserve. | zy:type/siphon/overflow |
| `zy:prog/key/vital` | Clef Écho vital : tu récupères un tiers de ce que la Vie a donné à l'allié (pouvoir zy:prog/keyheal). | zy:prog/heal |
| `zy:prog/kill_unseen` | Un être invisible ou effacé a été tué (progrès caché zy:disc/kill_unseen) : Empreinte de Perception. Le progrès est révoqué pour pouvoir resservir. | — |
| `zy:prog/migrate` | Une seule fois par ZyoN (zy.prv) : donne les Empreintes que son ancien palier donnait avant leur arrivée, sans notifications en rafale. Exemple de migration de sauvegarde après un changement de règles. | zy:prog/second |
| `zy:prog/pearl_check` | Quelques secondes plus tard : arrivé à 30 blocs ou plus ? Empreinte de l'Ancre. | zy:prog/detect |
| `zy:prog/pearl_start` | Perle lancée : retient la position de départ. | zy:prog/detect |
| `zy:prog/print/g2` | Accorde l'Empreinte n° 2 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score zy.pr2, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête). | zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr2 |
| `zy:prog/print/g3` | Accorde l'Empreinte n° 3 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score zy.pr3, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête). | zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr3 |
| `zy:prog/print/g4` | Accorde l'Empreinte n° 4 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score zy.pr4, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête). | zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr4 |
| `zy:prog/print/g5` | Accorde l'Empreinte n° 5 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score zy.pr5, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête). | zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr5 |
| `zy:prog/print/g6` | Accorde l'Empreinte n° 6 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score zy.pr6, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête). | zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr6 |
| `zy:prog/print/g7` | Accorde l'Empreinte n° 7 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score zy.pr7, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête). | zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr7 |
| `zy:prog/print/give` | Aiguillage : accorde l'Empreinte n° #pn (admin/print_give). | zy:admin/print_give |
| `zy:prog/print/near2` | Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de l'Empreinte n° 2 (zy.qx2, zy.qz2). Appelée seulement dans la même dimension. | zy:prog/print/tr2 |
| `zy:prog/print/near3` | Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de l'Empreinte n° 3 (zy.qx3, zy.qz3). Appelée seulement dans la même dimension. | zy:prog/print/tr3 |
| `zy:prog/print/near4` | Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de l'Empreinte n° 4 (zy.qx4, zy.qz4). Appelée seulement dans la même dimension. | zy:prog/print/tr4 |
| `zy:prog/print/near5` | Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de l'Empreinte n° 5 (zy.qx5, zy.qz5). Appelée seulement dans la même dimension. | zy:prog/print/tr5 |
| `zy:prog/print/near6` | Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de l'Empreinte n° 6 (zy.qx6, zy.qz6). Appelée seulement dans la même dimension. | zy:prog/print/tr6 |
| `zy:prog/print/near7` | Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de l'Empreinte n° 7 (zy.qx7, zy.qz7). Appelée seulement dans la même dimension. | zy:prog/print/tr7 |
| `zy:prog/print/same2` | L'exploit de l'Empreinte n° 2 a été refait trop près de sa dernière trace : rien n'est enregistré, notification « écho déjà entendu ici » une fois par trace (zy.qw2), puis 60 s sans nouvel essai. | zy:prog/print/tr2 |
| `zy:prog/print/same3` | L'exploit de l'Empreinte n° 3 a été refait trop près de sa dernière trace : rien n'est enregistré, notification « écho déjà entendu ici » une fois par trace (zy.qw3), puis 60 s sans nouvel essai. | zy:prog/print/tr3 |
| `zy:prog/print/same4` | L'exploit de l'Empreinte n° 4 a été refait trop près de sa dernière trace : rien n'est enregistré, notification « écho déjà entendu ici » une fois par trace (zy.qw4), puis 60 s sans nouvel essai. | zy:prog/print/tr4 |
| `zy:prog/print/same5` | L'exploit de l'Empreinte n° 5 a été refait trop près de sa dernière trace : rien n'est enregistré, notification « écho déjà entendu ici » une fois par trace (zy.qw5), puis 60 s sans nouvel essai. | zy:prog/print/tr5 |
| `zy:prog/print/same6` | L'exploit de l'Empreinte n° 6 a été refait trop près de sa dernière trace : rien n'est enregistré, notification « écho déjà entendu ici » une fois par trace (zy.qw6), puis 60 s sans nouvel essai. | zy:prog/print/tr6 |
| `zy:prog/print/same7` | L'exploit de l'Empreinte n° 7 a été refait trop près de sa dernière trace : rien n'est enregistré, notification « écho déjà entendu ici » une fois par trace (zy.qw7), puis 60 s sans nouvel essai. | zy:prog/print/tr7 |
| `zy:prog/print/soon2` | L'exploit de l'Empreinte n° 2 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel essai. | zy:prog/print/tr2 |
| `zy:prog/print/soon3` | L'exploit de l'Empreinte n° 3 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel essai. | zy:prog/print/tr3 |
| `zy:prog/print/soon4` | L'exploit de l'Empreinte n° 4 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel essai. | zy:prog/print/tr4 |
| `zy:prog/print/soon5` | L'exploit de l'Empreinte n° 5 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel essai. | zy:prog/print/tr5 |
| `zy:prog/print/soon6` | L'exploit de l'Empreinte n° 6 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel essai. | zy:prog/print/tr6 |
| `zy:prog/print/soon7` | L'exploit de l'Empreinte n° 7 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel essai. | zy:prog/print/tr7 |
| `zy:prog/print/t2` | Retire l'Empreinte n° 2 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin. | zy:prog/print/take |
| `zy:prog/print/t3` | Retire l'Empreinte n° 3 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin. | zy:prog/print/take |
| `zy:prog/print/t4` | Retire l'Empreinte n° 4 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin. | zy:prog/print/take |
| `zy:prog/print/t5` | Retire l'Empreinte n° 5 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin. | zy:prog/print/take |
| `zy:prog/print/t6` | Retire l'Empreinte n° 6 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin. | zy:prog/print/take |
| `zy:prog/print/t7` | Retire l'Empreinte n° 7 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin. | zy:prog/print/take |
| `zy:prog/print/take` | Aiguillage : retire l'Empreinte n° #pn (admin/print_take). | zy:admin/print_take |
| `zy:prog/print/tr2` | Une trace de plus pour l'Empreinte n° 2 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins de 60 s (zy.pc2) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak2 ; trop près de la dernière trace : same2 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes confondues (zy.pcg) : soon2. 3 traces donnent l'Empreinte (prog/print/g2). | zy:prog/detect |
| `zy:prog/print/tr3` | Une trace de plus pour l'Empreinte n° 3 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins de 60 s (zy.pc3) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak3 ; trop près de la dernière trace : same3 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes confondues (zy.pcg) : soon3. 3 traces donnent l'Empreinte (prog/print/g3). | zy:prog/detect |
| `zy:prog/print/tr4` | Une trace de plus pour l'Empreinte n° 4 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins de 60 s (zy.pc4) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak4 ; trop près de la dernière trace : same4 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes confondues (zy.pcg) : soon4. 3 traces donnent l'Empreinte (prog/print/g4). | zy:prog/detect |
| `zy:prog/print/tr5` | Une trace de plus pour l'Empreinte n° 5 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins de 60 s (zy.pc5) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak5 ; trop près de la dernière trace : same5 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes confondues (zy.pcg) : soon5. 3 traces donnent l'Empreinte (prog/print/g5). | zy:prog/detect, zy:prog/kill_unseen |
| `zy:prog/print/tr6` | Une trace de plus pour l'Empreinte n° 6 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins de 60 s (zy.pc6) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak6 ; trop près de la dernière trace : same6 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes confondues (zy.pcg) : soon6. 3 traces donnent l'Empreinte (prog/print/g6). | zy:prog/detect |
| `zy:prog/print/tr7` | Une trace de plus pour l'Empreinte n° 7 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins de 60 s (zy.pc7) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak7 ; trop près de la dernière trace : same7 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes confondues (zy.pcg) : soon7. 3 traces donnent l'Empreinte (prog/print/g7). | zy:prog/pearl_check |
| `zy:prog/print/weak2` | L'exploit de l'Empreinte n° 2 a été réussi sous le palier requis : rien n'est enregistré, notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc2). | zy:prog/print/tr2 |
| `zy:prog/print/weak3` | L'exploit de l'Empreinte n° 3 a été réussi sous le palier requis : rien n'est enregistré, notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc3). | zy:prog/print/tr3 |
| `zy:prog/print/weak4` | L'exploit de l'Empreinte n° 4 a été réussi sous le palier requis : rien n'est enregistré, notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc4). | zy:prog/print/tr4 |
| `zy:prog/print/weak5` | L'exploit de l'Empreinte n° 5 a été réussi sous le palier requis : rien n'est enregistré, notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc5). | zy:prog/print/tr5 |
| `zy:prog/print/weak6` | L'exploit de l'Empreinte n° 6 a été réussi sous le palier requis : rien n'est enregistré, notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc6). | zy:prog/print/tr6 |
| `zy:prog/print/weak7` | L'exploit de l'Empreinte n° 7 a été réussi sous le palier requis : rien n'est enregistré, notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc7). | zy:prog/print/tr7 |
| `zy:prog/second` | Progression, chaque seconde : migration unique des anciens ZyoN, remboursement unique de l'arbre, détection des Empreintes, exploration, usure du Siphon. | zy:core/second |
| `zy:prog/siph_res` | Résonance tirée d'une source de Siphon, réduite par l'usure : #g × (100 − usure %) / 100. | zy:type/siphon/second |
| `zy:prog/status` | /trigger zy.cfg set 8 : bilan de progression dans le chat. | zy:cfg/run |
| `zy:prog/support` | Transfusion en soutien (sur soi) : +3 de Résonance par porteur aidé et par seconde (4 au plus). | zy:type/essence/support |
| `zy:prog/tree1` | L'arbre d'augmentations a changé de forme : remboursement unique, étape 1 (vider l'arbre). | zy:prog/second |
| `zy:prog/tree2` | Remboursement, étape 2 (une seconde plus tard) : rendre les points. | zy:prog/second |
| `zy:prog/wear_clear` | Usure revenue à zéro : notification. | zy:prog/wear_down, zy:prog/wear_rest |
| `zy:prog/wear_down` | Résonance venue d'autre chose que le Siphon : l'usure baisse de 1 % par 25. | zy:prog/second |
| `zy:prog/wear_rest` | Une minute sans siphonner : usure −10 %. | zy:prog/second |
| `zy:prog/wear_up` | Siphon utilisé seul pendant une minute : usure +10 % (60 % au plus). | zy:prog/second |
| `zy:prog/where` | Où se tient le ZyoN : #wx et #wz (blocs entiers), #wd = dimension (0 Surface, 1 Nether, 2 End, 3 autre). Remet #near à 0. | zy:prog/print/tr2, zy:prog/print/tr3, zy:prog/print/tr4, zy:prog/print/tr5, zy:prog/print/tr6, zy:prog/print/tr7 |

## `rcon/`

Console de réglage rapide (3e touche) et valeurs par défaut des options.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:rcon/defaults` | Remet dans leurs bornes les options du réseau (zy.p*) : une valeur absente ou hors limites prend sa valeur par défaut. Motif « unless score … matches 0..2 run set » = valider une entrée. | zy:core/second, zy:origin/added, zy:origin/fresh |
| `zy:rcon/hold` | 3e touche maintenue : après 6 ticks, ouvre la vue des liens (carte sous le réticule). | zy:core/tick |
| `zy:rcon/open` | Ouvre la vue des liens (zy.con = 1), lue par link/aim. | zy:rcon/hold |
| `zy:rcon/press` | 3e touche enfoncée : commence à compter. | pouvoir swap |
| `zy:rcon/release` | 3e touche relâchée : un appui court fait l'échange rapide de sceau, un appui long ferme la vue. | pouvoir swap, zy:rcon/hold |

## `ring/`

Anneaux visuels autour des porteurs : création, suivi, rotation, éclatement.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:ring/add` | Crée l'anneau d'un nouveau sceau sous le porteur : un item_display (flèche à pointe colorée avec un modèle personnalisé), une couche de plus par sceau déjà présent. | zy:link/bopt/t5, zy:link/bopt/t8, zy:seal/apply |
| `zy:ring/burst` | Animation de disparition (l'anneau éclate puis meurt dans ring/dying). | zy:ring/burst_all, zy:ring/remove_type |
| `zy:ring/burst_all` | Fait éclater tous les anneaux d'un porteur. | zy:seal/clear |
| `zy:ring/dying` | Compte à rebours avant de supprimer l'anneau éclaté. | zy:ring/follow |
| `zy:ring/follow` | Chaque tick, l'anneau suit son porteur. Chemin rapide : l'anneau CHEVAUCHE son porteur (ride), la vérification du lien, le recalage en hauteur (deux lectures NBT) et le masquage ne se font alors qu'un tick sur 5, décalé selon zy.uid pour étaler la charge. Un anneau qui grandit ou se pose, ou qui suit un joueur par téléportation (pas de ride possible), travaille à chaque tick. Si le porteur a perdu son sceau, l'anneau est retiré. | zy:tick |
| `zy:ring/glyph` | Choisit la couleur et le modèle de l'anneau selon le type de sceau (#type) et la couche (#lay), dans le stockage zy:m ring. | zy:ring/add, zy:ring/burst, zy:ring/recolor_one, zy:ring/shift_in |
| `zy:ring/grow` | Animation d'apparition : l'anneau grossit. | zy:ring/follow |
| `zy:ring/hide` | Cache l'anneau (porteur effacé par la Perception) : view_range à 0. | zy:ring/follow |
| `zy:ring/loose` | L'anneau ne chevauche pas (cas d'un joueur porteur) : le suit par téléportation. | zy:ring/follow |
| `zy:ring/migrate` | Migration : les anneaux des toutes premières versions utilisaient une armure de cheval en cuir, ils passent à la flèche à pointe. | zy:global_second |
| `zy:ring/mount_done` | Montage terminé : retire les tags de préparation. | pouvoir emitter, pouvoir place, pouvoir touch, pouvoir touch_through |
| `zy:ring/offset` | Applique un décalage vertical à l'anneau (via util/dec_signed et une macro). | zy:ring/seat |
| `zy:ring/offset_apply` | Macro : translation verticale $(s) de l'anneau. | zy:ring/offset |
| `zy:ring/offset_zero` | Annule le décalage vertical. | zy:ring/loose |
| `zy:ring/queue_mount` | Prépare le montage de l'anneau sur un joueur : seul un pouvoir Apoli peut faire monter une entité sur un joueur, d'où les tags zy.mountme / zy.mounthost lus par zy:place. | zy:ring/setup |
| `zy:ring/recolor` | Recolore tous les anneaux d'un porteur (événement en cours, changement de mode). | zy:ev/casc_begin, zy:ev/clear, zy:ev/drift_begin, zy:ev/echo_begin, zy:ev/intr_begin, zy:ev/spike_begin, et 3 autres |
| `zy:ring/recolor_one` | Recolore un anneau. | zy:ring/recolor |
| `zy:ring/remove_type` | Retire l'anneau d'un type de sceau précis et resserre les couches restantes. | zy:link/bopt/t5, zy:link/bopt/t8 |
| `zy:ring/scale` | Change la taille de l'anneau avec une interpolation de 5 ticks. Macro : $(s). | zy:ring/grow |
| `zy:ring/scale_slow` | Change la taille de l'anneau avec une interpolation de 6 ticks. Macro : $(s). | zy:ring/burst, zy:ring/settle |
| `zy:ring/seat` | Ajuste la hauteur de l'anneau aux pieds du porteur qu'il chevauche (décalage en centièmes). | zy:ring/follow |
| `zy:ring/settle` | Fin d'apparition : l'anneau prend lentement sa taille finale. | zy:ring/follow |
| `zy:ring/setup` | Initialise l'anneau tout juste invoqué : identifiant du porteur (zy.uid), couche, type, taille, puis le fait chevaucher son porteur. | zy:ring/add |
| `zy:ring/shift_in` | Une couche intérieure a disparu : l'anneau descend d'une couche. | zy:ring/remove_type |
| `zy:ring/show` | Montre de nouveau l'anneau. | zy:ring/follow |
| `zy:ring/spin` | Fait tourner l'anneau d'un quart de tour par seconde, dans un sens ou l'autre selon la couche. La rotation est interpolée par le client (interpolation_duration 20) : un seul ordre par seconde suffit pour une animation fluide. | zy:global_second |
| `zy:ring/text` | Applique le modèle et la couleur choisis à l'item de l'anneau. Macro : $(m) modèle, $(c) couleur. | zy:ring/burst, zy:ring/recolor_one, zy:ring/setup, zy:ring/shift_in |

## `seal/`

Les sceaux : vérifications avant la pose, pose, mesure du porteur, retrait.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:seal/apply` | Pose effective : propriétaire, intégrité 120 s, Sync, puis seal/apply/<type> selon le sceau sélectionné, la couche de l'anneau et les canaux par défaut (4 = 100 %). | zy:debug/force_apply, zy:seal/place_check |
| `zy:seal/apply/alteration` | Pose le sceau alteration : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/anchor` | Pose le sceau anchor : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/erase` | Pose le sceau erase : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/essence` | Pose le sceau essence : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/life` | Pose le sceau life : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/momentum` | Pose le sceau momentum : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/relay` | Pose le sceau relay : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/reveal` | Pose le sceau reveal : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/apply/siphon` | Pose le sceau siphon : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau. | zy:seal/apply |
| `zy:seal/check_owner` | Si le propriétaire du sceau n'est plus connecté, retire le sceau. | zy:global_second |
| `zy:seal/clear` | Retire complètement tous les sceaux d'un être : tags, scores, effets, anneaux. C'est la fonction de nettoyage à appeler dans tous les cas de fin. | zy:core/blackout, zy:core/death, zy:core/oath_end, zy:core/remove, zy:core/sever, zy:debug/reset, et 12 autres |
| `zy:seal/clear_if_empty` | Nettoie l'être s'il ne porte plus aucun sceau. | — |
| `zy:seal/dissolve` | Dissout tout le réseau (appui long). | zy:seal/dissolve_all, zy:seal/shatter_logic |
| `zy:seal/dissolve_all` | Dissolution complète, avec ouverture et fermeture du contexte. | pouvoir place, zy:debug/clear |
| `zy:seal/has_it` | Le sceau sélectionné est-il déjà sur la cible ? (#d = 1 si oui). | zy:seal/place_check |
| `zy:seal/has_it_self` | Même question, vue depuis l'être lui-même. | zy:debug/force_apply |
| `zy:seal/measure` | Mesure la demi-largeur de la hitbox de l'être, au vingtième de bloc, pour adapter la taille de l'anneau. Astuce : @s[dx=0,dy=0,dz=0] ne réussit que si la hitbox touche le volume testé ; on décale le volume de 0,05 en 0,05 et on garde le dernier qui touche. | zy:seal/new |
| `zy:seal/new` | Premier sceau sur cet être : le mesure, lui donne le tag zy.m et un identifiant unique zy.uid. | zy:seal/apply |
| `zy:seal/place` | Pose d'un sceau : ouvre le contexte, compte, vérifie, ferme. | zy:seal/place_self, zy:seal/touch |
| `zy:seal/place_check` | Toutes les vérifications avant de sceller, dans l'ordre, chacune sort avec « return run » et son message : pas vivant, verrou du Serment, sceau verrouillé, soi-même interdit, joueur sans pacte, être d'un autre ZyoN, déjà scellé (= rafraîchir), être saturé, trop de Siphons, réseau plein, résistance magique. Si tout passe : seal/apply. Lire ce fichier de haut en bas, c'est lire les règles du jeu. | zy:seal/place |
| `zy:seal/place_self` | Se sceller soi-même (accroupi) : la cible est le ZyoN. | pouvoir place |
| `zy:seal/refresh` | Sceau déjà présent : on le rafraîchit (intégrité à 120 s) et on gagne un peu de Sync. | zy:seal/place_check |
| `zy:seal/rejected` | L'être résiste (résistance magique de son armure) : particules rouges et message. | zy:seal/place_check |
| `zy:seal/release` | Effet de rupture propre à chaque sceau (fronde de l'Élan, explosion d'Altération, rappel de l'Ancre…), avant de retirer le sceau. | zy:core/oath_end, zy:seal/shatter_logic |
| `zy:seal/required` | Le sceau sélectionné est-il disponible ? Pose #req à 0 (oui) ou 99 (verrouillé). Siphon et Vie sont libres dès le départ, les autres demandent leur Empreinte. Les appelants comparent toujours « zy.tier < #req » : 99 n'est jamais atteint. | zy:core/cycle_next_step, zy:core/cycle_prev_step, zy:dial/close, zy:seal/place_check |
| `zy:seal/self_release` | Un porteur se libère lui-même (trigger) : son sceau tombe. | zy:pact/revoke |
| `zy:seal/shatter` | Rupture visée : ouvre le contexte, brise, recompte, met le HUD à jour. | zy:seal/touch |
| `zy:seal/shatter_logic` | Rien de visé = tout dissoudre ; pas à toi = refus ; sinon effet de rupture puis retrait. | zy:seal/shatter |
| `zy:seal/stack` | Compte combien de sceaux porte cet être (zy.stack). | zy:debug/force_apply, zy:link/bopt/t5, zy:link/bopt/t8, zy:link/read, zy:network/overload_check, zy:seal/apply, et 1 autres |
| `zy:seal/touch` | Main chargée qui touche un être : réussit un événement réseau s'il y en a un, sinon pose (charge de sceau) ou brise (charge de rupture). | pouvoir place, pouvoir touch, pouvoir touch_through, zy:aim/shatter, zy:emitter/apply |
| `zy:seal/wear` | Usure d'un sceau, chaque seconde : l'intégrité baisse (deux fois plus vite pendant la Dérive) ; à 20 s, avertissement ; à 0, effondrement. Les premières lignes donnent leur valeur par défaut aux canaux qui n'existent pas encore. | zy:core/pressure |

## `sigilite/`

La Sigilite : éclats tirés des minerais de deepslate, monnaie des Émetteurs.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:sigilite/amethyst` | Grappe d'améthyste : 3 % de chance de Sigilite. | pouvoir sigilite |
| `zy:sigilite/debris` | Débris antiques : une Sigilite sûre, et une deuxième une fois sur deux. | pouvoir sigilite |
| `zy:sigilite/drop` | Fait apparaître un éclat de Sigilite au centre du bloc (« align xyz positioned ~0.5 ~0.5 ~0.5 »), avec particules et son. | zy:sigilite/amethyst, zy:sigilite/debris, zy:sigilite/ore |
| `zy:sigilite/ore` | Minerai de deepslate ou bloc d'améthyste cassé par un ZyoN : 8 % de chance de Sigilite. | pouvoir sigilite |

## `slots/`

Multijoueur : places ZyoN limitées par l'admin.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:slots/claim` | Le joueur prend l'origine : il prend une place ZyoN s'il en reste, sinon il est refusé. | pouvoir slot |
| `zy:slots/deny` | Plus de place : notification, puis 3 s pour la lire. | zy:slots/claim |
| `zy:slots/deny_tick` | Après 3 s, l'origine est retirée et l'écran de choix se rouvre (origin revoke puis origin gui). | zy:tick |
| `zy:slots/name` | Récupère le pseudo du joueur dans un stockage : on lui fait « lâcher » sa propre tête (table de butin zy:slots/head) dans un item_display, puis on lit le nom inscrit sur la tête. Astuce connue pour obtenir un pseudo sous forme de texte. | zy:slots/release, zy:slots/take |
| `zy:slots/release` | Le joueur quitte l'origine : sa place est libérée. | pouvoir slot |
| `zy:slots/take` | Prend une place : zy.slot = 1, compteur global #held, nom retiré de la liste des absents. | zy:admin/slots_reset, zy:slots/claim |
| `zy:slots/unlist` | Retire un nom de la liste zy:slots names. Macro : $(n). | zy:slots/release, zy:slots/take |

## `tune/`

Le régleur, côté jauges : monter, descendre, passer au sceau suivant.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:tune/binary` | Canal tout-ou-rien (Perception) : 0 ou 4. | zy:tune/out |
| `zy:tune/bits` | Lit le masque des jauges (zy.tch) bit par bit (#b1 ENTRÉE, #b2 SORTIE, #b4 OPTION) avec % et /. | zy:tune/click, zy:tune/fixsel, zy:tune/pack |
| `zy:tune/click` | Clic droit avec l'Émetteur en main principale : jauge suivante (ENTRÉE → SORTIE → OPTION), puis sceau suivant du même porteur. Rien de visé : profil suivant. | zy:emitter/tick |
| `zy:tune/down` | Molette vers le bas (accroupi) : baisse la jauge sélectionnée d'un cran. | pouvoir input/tune_down |
| `zy:tune/fixsel` | Garde la jauge sélectionnée sur une jauge que ce sceau possède vraiment. | zy:link/aim, zy:tune/click |
| `zy:tune/in` | ENTRÉE ± un cran (0 à 4 = 0 à 100 %) sur le brouillon zy.lin. | zy:tune/down, zy:tune/up |
| `zy:tune/next_seal` | Le porteur a plusieurs sceaux : passe au suivant, sur sa première jauge. | zy:tune/click |
| `zy:tune/opt` | OPTION du sceau visé, dans un sens ou dans l'autre. | zy:tune/down, zy:tune/up |
| `zy:tune/out` | SORTIE ± un cran sur le brouillon zy.lout (canal tout-ou-rien pour la Perception). | zy:tune/down, zy:tune/up |
| `zy:tune/pack` | Range tout l'état du régleur dans un seul entier pour le HUD. | zy:tune/push |
| `zy:tune/push` | Envoie l'état du régleur à la ressource Apoli zy:hud/tune_v, seulement s'il a changé (zy.qtune). | zy:link/aim, zy:link/net, zy:multi/hack/aim, zy:multi/hack/hint, zy:tune/click, zy:tune/down, et 2 autres |
| `zy:tune/reset` | Remet les deux canaux du porteur visé à 100 % (fonction orpheline : plus appelée depuis la refonte). | — |
| `zy:tune/up` | Molette vers le haut (accroupi) : augmente la jauge sélectionnée d'un cran (25 %). | pouvoir input/tune_up |

## `type/`

Ce que fait chaque type de sceau, un sous-dossier par sceau.

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:type/alteration/apply` | Macro : « effect give @s $(id) $(sec) $(amp) ». | zy:type/alteration/give |
| `zy:type/alteration/cat` | Lit la catégorie de l'effet dans la table zy:alt cat (posée par load). Macro : $(id). | zy:type/alteration/pick |
| `zy:type/alteration/each` | Parcourt la liste zy:alt fx élément par élément : prend le premier, le retire, le traite, se rappelle. C'est la façon standard d'itérer sur une liste NBT en mcfunction. | zy:type/alteration/source |
| `zy:type/alteration/give` | Porteur qui reçoit : calcule la durée (ticks × ENTRÉE/4 × SORTIE/4) et donne l'effet. | zy:type/alteration/pick |
| `zy:type/alteration/ignite` | Propage le feu au porteur (sauf être immunisé au feu, voir multi/react). | zy:type/alteration/second |
| `zy:type/alteration/pick` | Décide si cet effet est partagé selon sa catégorie (1 néfaste, 2 bénéfique, 3 jamais, 0 inconnu = effet moddé, partagé seulement en mode TOUS) et l'option du réseau. | zy:type/alteration/each |
| `zy:type/alteration/release` | Rupture au palier 7 : les effets néfastes du porteur éclatent sur tous les êtres à moins de 4 blocs (pas toi). | zy:seal/release |
| `zy:type/alteration/second` | Altération, chaque seconde : chaque porteur qui ENVOIE partage ses effets réels (même ceux d'autres mods) avec chaque porteur qui REÇOIT. Copie = même niveau, durée × ENTRÉE/4 × SORTIE/4 (60 s max). La source garde son effet ; les effets à particules cachées ne sont pas repartagés (sinon boucle). | zy:core/second |
| `zy:type/alteration/source` | Porteur qui envoie : copie sa liste d'effets (active_effects) dans le stockage zy:alt fx. | zy:type/alteration/release, zy:type/alteration/second |
| `zy:type/anchor/release` | Rupture de l'Ancre : le porteur est rappelé devant toi, ou échange sa place avec toi (option, palier 7 et Empreinte). | zy:seal/release |
| `zy:type/anchor/self` | Ta propre Ancre brisée : tu échanges ta place avec ton autre porteur d'Ancre le plus proche. | zy:type/anchor/release |
| `zy:type/anchor/swap` | Échange de deux positions : un marqueur retient la première, on téléporte A sur B, puis B sur le marqueur. Méthode classique pour échanger deux entités. | zy:type/anchor/release, zy:type/anchor/self |
| `zy:type/essence/apply/arm` | Macro : pose le modificateur d'attribut de Transfusion du ZyoN (arm). $(s) est la valeur décimale préparée par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une macro : $(s) y est remplacé par l'argument avant l'exécution. | zy:type/essence/update/arm |
| `zy:type/essence/apply/atk` | Macro : pose le modificateur d'attribut de Transfusion du ZyoN (atk). $(s) est la valeur décimale préparée par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une macro : $(s) y est remplacé par l'argument avant l'exécution. | zy:type/essence/update/atk |
| `zy:type/essence/apply/hp` | Macro : pose le modificateur d'attribut de Transfusion du ZyoN (hp). $(s) est la valeur décimale préparée par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une macro : $(s) y est remplacé par l'argument avant l'exécution. | zy:type/essence/update/hp |
| `zy:type/essence/apply/tx_armor` | Macro : pose le modificateur de Transfusion d'un porteur (armor) avec la valeur $(s) du stockage zy:m dec. | zy:type/essence/bset |
| `zy:type/essence/apply/tx_attack` | Macro : pose le modificateur de Transfusion d'un porteur (attack) avec la valeur $(s) du stockage zy:m dec. | zy:type/essence/bset |
| `zy:type/essence/apply/tx_health` | Macro : pose le modificateur de Transfusion d'un porteur (health) avec la valeur $(s) du stockage zy:m dec. | zy:type/essence/bset |
| `zy:type/essence/bset` | Pose le modificateur d'attribut de Transfusion du porteur (#new centièmes ; négatif = il donne) sur la statistique choisie (zy.xs). | zy:link/bopt/t6, zy:type/essence/give, zy:type/essence/take |
| `zy:type/essence/clean` | Retire tous les modificateurs de Transfusion du ZyoN. | zy:core/oath_end, zy:core/remove, zy:core/sever, zy:debug/reset, zy:origin/wipe, zy:type/essence/second |
| `zy:type/essence/drain` | Tu reçois : chaque porteur cède une part de sa statistique, du plus proche au plus loin, jusqu'à ton plafond (+6 armure, +2 attaque, +6 PV au palier 6). | zy:type/essence/second |
| `zy:type/essence/give` | Un porteur reçoit de ta réserve (mode soutien). | zy:type/essence/support |
| `zy:type/essence/second` | Transfusion, chaque seconde, à somme nulle : ce qu'un être gagne, un autre le perd. Calcule ce que tu gagnes (#ta armure, #tt attaque, #th PV max, en centièmes ; négatif si tu donnes) puis l'applique. | zy:core/second |
| `zy:type/essence/support` | Transfusion posée sur toi-même : c'est toi qui DONNES. Ta réserve est partagée entre tes autres porteurs de Transfusion, du plus proche au plus loin. | zy:type/essence/second |
| `zy:type/essence/take` | Part cédée par un porteur : statistique × efficacité × ENTRÉE/4 × débit, sans dépasser ce qu'il reste du plafond. Ce qu'il donne déjà est rajouté pour lire sa vraie valeur. | zy:type/essence/drain |
| `zy:type/essence/unbear` | Le sceau est parti : rend au porteur ce que la Transfusion et l'Élan lui avaient pris. | zy:seal/clear |
| `zy:type/essence/update/arm` | Bonus de Transfusion du ZyoN (arm) : retire l'ancien modificateur d'attribut, mémorise la nouvelle valeur, puis pose le nouveau modificateur via type/essence/apply/arm (macro). Appelée seulement quand la valeur a changé. | zy:type/essence/second |
| `zy:type/essence/update/atk` | Bonus de Transfusion du ZyoN (atk) : retire l'ancien modificateur d'attribut, mémorise la nouvelle valeur, puis pose le nouveau modificateur via type/essence/apply/atk (macro). Appelée seulement quand la valeur a changé. | zy:type/essence/second |
| `zy:type/essence/update/hp` | Bonus de Transfusion du ZyoN (hp) : retire l'ancien modificateur d'attribut, mémorise la nouvelle valeur, puis pose le nouveau modificateur via type/essence/apply/hp (macro). Appelée seulement quand la valeur a changé. | zy:type/essence/second |
| `zy:type/life/decay` | Les dégâts accumulés (zy.acc) baissent de 20 % par seconde. | zy:core/second |
| `zy:type/life/heal_done` | Retire les tags de bits une fois le soin appliqué. | pouvoir lifeheal |
| `zy:type/life/heal_mark` | Rend des PV au porteur source : le montant est décomposé en bits (tags zy.hb128 … zy.hb1) parce que le pouvoir Apoli zy:lifeheal ne lit que des conditions, pas de nombre. 8 tags suffisent pour 0 à 255. | zy:type/life/spread |
| `zy:type/life/hit` | Inflige la part de blessure. Macro : « damage » prend $(s) depuis le stockage zy:m dec. | zy:type/life/receive, zy:type/life/release |
| `zy:type/life/read` | Lit les PV du porteur (une seule lecture par tick) : zy.dmg = PV précédents − PV actuels, puis zy.hp = PV actuels. | zy:type/life/tick |
| `zy:type/life/receive` | Un porteur reçoit sa part de la blessure, selon son efficacité et sa SORTIE. | zy:type/life/spread |
| `zy:type/life/release` | Rupture d'un sceau de Vie : les dégâts accumulés reviennent ×3 (×6 au palier 6). | zy:seal/release |
| `zy:type/life/safeguard` | Garde-fou : un joueur ne reçoit jamais assez pour descendre sous 2 PV. | zy:type/life/receive |
| `zy:type/life/spread` | Le porteur vient d'être blessé : il envoie (débit × ENTRÉE) de la blessure, partagée entre les porteurs qui reçoivent (SORTIE > 0), et récupère ce qui a vraiment été livré. Redistribution pure : le réseau n'ajoute aucun dégât. | zy:type/life/tick |
| `zy:type/life/tick` | Sceau de Vie, à chaque tick : lit les PV des porteurs et répartit les blessures de tous ceux qui en ont pris, y compris un ZyoN isolé (zy.iso) : isolé = sens unique, il envoie ses blessures mais n'en reçoit jamais (type/life/spread l'exclut des receveurs). Un porteur qui reçoit sa part relit ses PV dans type/life/receive. | zy:core/tick |
| `zy:type/momentum/apply_drain` | Macro : ajoute le modificateur de vitesse $(s) au porteur. | zy:type/momentum/drain |
| `zy:type/momentum/apply_gain` | Macro : ajoute le modificateur de vitesse $(s) au ZyoN. | zy:type/momentum/gain |
| `zy:type/momentum/drain` | Applique au porteur le malus de vitesse (modificateur d'attribut zy:momentum_drain). | zy:type/momentum/take |
| `zy:type/momentum/drift` | Toutes les demi-secondes : décide d'attirer (#dir 1) ou de repousser (#dir -1) le porteur selon son mode (attirer au-delà de 4 m, repousser sous 7 m, laisse entre 3 et 6 m). | zy:core/half |
| `zy:type/momentum/gain` | Applique au ZyoN le bonus de vitesse (zy:momentum_gain). Les valeurs d'attribut sont décimales : util/dec4 fabrique le texte, une macro l'injecte. | zy:type/momentum/second |
| `zy:type/momentum/pull` | Pousse le porteur vers le ZyoN ou à l'opposé, sans dégât ni agressivité. Créature : on pose un marqueur à 1 bloc dans la direction du ZyoN pour obtenir un vecteur, puis on écrit Motion. Joueur : Motion ne marche pas, on pose un tag lu par le pouvoir zy:momentum_drift (apoli:add_velocity). | zy:type/momentum/drift |
| `zy:type/momentum/second` | Élan, chaque seconde : chaque porteur cède jusqu'à 30 % de sa vitesse (× efficacité × ENTRÉE), le ZyoN la gagne, du plus proche au plus loin, jusqu'à +30 %. À somme nulle. | zy:core/second |
| `zy:type/momentum/sling` | Fronde (rupture, palier 4) : marque le porteur pour le pouvoir zy:sling, qui le projette. | zy:seal/release |
| `zy:type/momentum/sling_done` | Fin de la fronde : retire les marques. | pouvoir sling |
| `zy:type/momentum/tag_pull` | Joueur porteur : tag d'attraction zy.mp1 … mp4 selon la force (SORTIE). | zy:type/momentum/pull |
| `zy:type/momentum/tag_push` | Joueur porteur : tag de répulsion zy.mq1 … mq4 selon la force. | zy:type/momentum/pull |
| `zy:type/momentum/take` | Part de vitesse cédée par un porteur, sans dépasser ce qu'il reste à prendre. | zy:type/momentum/second |
| `zy:type/momentum/untag` | Retire les 10 tags d'Élan (zy.mpull, zy.mpush, zy.mp1-4, zy.mq1-4) d'un joueur porteur, avant leur recalcul. Ces tags ne sont posés que sur des joueurs : une boucle sur les joueurs remplace dix parcours de toutes les entités. | zy:core/half |
| `zy:type/perception/clean` | Fin de l'effacement : retire le pouvoir et l'ancienne équipe zy.ghost. | zy:core/second, zy:link/bopt/t5, zy:link/bopt/t8, zy:seal/clear |
| `zy:type/perception/erase` | Effacer, chaque seconde : les monstres ignorent l'être (pouvoir zy:erased, apoli:mobs_ignore) et il est caché (apoli:invisibility) ; il ne peut plus foncer (lenteur / pas de sprint). | zy:core/second |
| `zy:type/perception/ghost` | Premier passage en mode effacé : accorde le pouvoir zy:erased. | zy:type/perception/erase |
| `zy:type/perception/release` | Rupture d'une Perception : l'être brille 10 s et est aveuglé 2 s. | zy:seal/release |
| `zy:type/perception/reveal` | Révéler, chaque seconde : l'être brille et perd son invisibilité. | zy:core/second |
| `zy:type/siphon/overflow` | 3 Flux de surplus à faim pleine : bouclier d'Absorption (palier 5+), et clef Surcharge. | zy:core/second |
| `zy:type/siphon/second` | Siphon, chaque seconde : la source donne du Flux au ZyoN (selon son ENTRÉE) et le paie : Faiblesse et Lenteur pour une créature, Faim pour un joueur. Le surplus à Flux plein s'accumule (zy.ovf). | zy:core/second |
| `zy:type/siphon/yield` | Rendement d'une source, en dixièmes de point de faim par seconde (#g) : plus pour un monstre, beaucoup plus pour un colosse, réduit par la fatigue de la source (#fat %). Partagé avec l'affichage du régleur (link/val/siphon) : une seule formule pour l'effet et l'affichage. | zy:link/val/siphon, zy:type/siphon/second |

## `util/`

Petits outils réutilisables (conversion en texte décimal, etc.).

| Fonction | Rôle | Appelée par |
|---|---|---|
| `zy:util/dec` | Convertit un entier en centièmes (#v) en texte décimal dans zy:m dec.s (ex. 125 → « 1.25 »). Les scores sont entiers : pour écrire un nombre à virgule dans un NBT, on fabrique le texte avec une macro. | zy:ring/burst, zy:ring/grow, zy:ring/settle, zy:type/life/receive, zy:type/life/release, zy:util/dec_signed |
| `zy:util/dec4` | Même conversion avec 4 décimales (#v en dix-millièmes). | zy:type/momentum/drain, zy:type/momentum/gain |
| `zy:util/dec4_p0` | Écrit « $(w).$(f) » avec 0 zéro(s) de remplissage après la virgule. Macro. | zy:util/dec4 |
| `zy:util/dec4_p1` | Écrit « $(w).$(f) » avec 1 zéro(s) de remplissage après la virgule. Macro. | zy:util/dec4 |
| `zy:util/dec4_p2` | Écrit « $(w).$(f) » avec 2 zéro(s) de remplissage après la virgule. Macro. | zy:util/dec4 |
| `zy:util/dec4_p3` | Écrit « $(w).$(f) » avec 3 zéro(s) de remplissage après la virgule. Macro. | zy:util/dec4 |
| `zy:util/dec_neg` | Ajoute le signe moins devant le texte. Macro. | zy:type/momentum/drain, zy:util/dec_signed |
| `zy:util/dec_nopad` | Écrit « $(w).$(f) ». Macro. | zy:util/dec |
| `zy:util/dec_pad` | Écrit « $(w).0$(f) » (partie décimale sur un seul chiffre). Macro. | zy:util/dec |
| `zy:util/dec_signed` | Comme util/dec, mais accepte les nombres négatifs. | zy:ring/offset, zy:type/essence/bset, zy:type/essence/update/arm, zy:type/essence/update/atk, zy:type/essence/update/hp |
