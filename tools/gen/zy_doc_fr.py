# ZyoN — textes de la documentation pédagogique, lus par zy_doc.py.
# Tout ce qui est écrit ici finit en commentaire dans le datapack ou dans docs/*.md : corrige ou complète ici,
# puis relance zy_doc.py. Aucune commande du jeu n'est générée par ce fichier.
#
# Contenu :
#   FONCTIONS   rôle de chaque fonction (clé = chemin sous data/zy/function, sans .mcfunction)
#   MOTIFS      même chose pour des familles de fonctions (expression régulière -> gabarit)
#   CONTEXTE    « Exécutée … » : qui est @s et où (quand ce n'est pas évident)
#   NOTES       notes posées au-dessus d'une ligne précise (début exact de la ligne -> texte)
#   TRAD        traduction des commentaires d'origine, ligne par ligne (anglais -> français)
#   SCORES, CONSTANTES, TAGS, STOCKAGES   glossaire
#   DOSSIERS, DOSSIERS_JSON, JSONS, MOTIFS_JSON   textes des pages docs/FONCTIONS.md et docs/FICHIERS_JSON.md
#   FICHIERS_MORTS   doublons supprimés par zy_doc.py s'ils ne sont toujours référencés nulle part

SCEAUX = {"0": "Siphon", "1": "Vie", "2": "Relais", "3": "Élan", "4": "Altération", "5": "Perception",
          "6": "Transfusion", "7": "Ancre", "8": "Perception (mode Révéler, ancien sceau Révéler)"}
NOMS = {"siphon": "Siphon", "life": "Vie", "relay": "Relais", "momentum": "Élan", "alteration": "Altération",
        "erase": "Perception · Effacer", "reveal": "Perception · Révéler", "perception": "Perception",
        "essence": "Transfusion (ancien nom : Essence)", "anchor": "Ancre"}

FONCTIONS = {}
MOTIFS = []
CONTEXTE = {}
NOTES = {}
TRAD = {}


def D(chemin, texte, contexte=None):
    FONCTIONS[chemin] = texte
    if contexte: CONTEXTE[chemin] = contexte


class _Noms(dict):
    def __missing__(self, k): return k


def M(motif, gabarit):
    """Famille de fonctions : {0}, {1}… = groupes du motif ; {nom0} = nom français du groupe 0."""
    MOTIFS.append((motif, gabarit))


# ======================================================================= racine
D("load", "Lancée au chargement du pack et à chaque /reload (tag #minecraft:load). Crée tous les scores, "
  "pose les constantes de calcul et prépare les stockages. Chaque score est expliqué juste au-dessus de sa ligne. "
  "Les sections ont été ajoutées par plusieurs générateurs successifs, d'où leur ordre et quelques lignes répétées "
  "(sans effet : poser deux fois la même valeur ne change rien).")
D("tick", "Boucle principale, 20 fois par seconde (tag #minecraft:tick). Elle ne fait presque rien elle-même : "
  "elle choisit QUI doit travailler (« execute as … run function ») et délègue. C'est le modèle à retenir : une "
  "boucle courte qui distribue, et des fonctions spécialisées. Toute la logique d'un ZyoN passe par zy:core/tick.")
D("global_second", "Travail global fait une fois par seconde pour tout le monde (pas par ZyoN) : nettoyage des "
  "sceaux orphelins, rotation des anneaux, autorisation des /trigger, mode multijoueur.")

# ======================================================================= core
D("core/announce", "Annonce le sceau sélectionné (message + son) après un échange rapide de sceau.")
D("core/beat", "Battement de cœur : le pouvoir zy:engine l'appelle tant que le joueur a l'origine ZyoN. "
  "Remet zy.alive à 40 ticks ; si le battement s'arrête (origine perdue), zy:core/heartbeat finit par nettoyer.",
  "en tant que le joueur ZyoN, par le pouvoir Apoli zy:engine.")
D("core/begin", "Ouvre le « contexte » d'un ZyoN. Pose le tag zy.cur sur lui, zy.owned sur toutes les entités qu'il a "
  "scellées et zy.mine sur celles qui sont actives (pas en sommeil). Ensuite, n'importe quelle fonction peut écrire "
  "@e[tag=zy.mine] au lieu de recomparer les identifiants. Toujours fermé par zy:core/end : c'est un couple "
  "ouvrir / fermer, comme des parenthèses.", "en tant que le joueur ZyoN.")
D("core/end", "Ferme le contexte ouvert par zy:core/begin : retire zy.cur, zy.owned, zy.mine, zy.tgt et zy.iso. "
  "Sans cette fonction, le ZyoN suivant traité dans le même tick verrait les sceaux du précédent comme les siens.")
D("core/blackout", "Panne totale : Flux à zéro avec des sceaux posés. Tous les sceaux tombent et le réseau renvoie "
  "deux contrecoups au ZyoN.")
D("core/count", "Compte les sceaux du ZyoN, par type (zy.n0 … zy.n8 via count_detail) et au total (zy.count), "
  "pour le HUD, le coût d'entretien et les limites.")
D("core/count_detail", "Détail du comptage : un score par type de sceau (zy.n0 Siphon … zy.n8 Révéler).")
D("core/critical", "Flux critique (1 à 6 points de faim) : un dégât de contrecoup toutes les 3 s et, toutes les 5 s, "
  "le sceau le plus lointain s'endort. Le joueur est poussé à se nourrir par le réseau.")
D("core/cycle_next", "Molette ou touche : sceau suivant dans la roue. Recalcule d'abord les statistiques.")
D("core/cycle_next_step", "Avance d'un cran et recommence tant que le sceau tombé dessus est verrouillé (palier ou "
  "Empreinte manquants). Fonction récursive : elle s'appelle elle-même avec « return run ».")
D("core/cycle_prev", "Sceau précédent dans la roue (symétrique de cycle_next).")
D("core/cycle_prev_step", "Recule d'un cran et recommence tant que le sceau est verrouillé (récursif).")
D("core/death", "Mort d'un joueur (score zy.death, critère deathCount). Si c'est un ZyoN : coupe tout son réseau, "
  "remet ses minuteurs à zéro et affiche « purgé ». Si c'est un porteur : retire son sceau.")
D("core/drift", "Dérive : Sync à zéro depuis 10 s. Le ZyoN perd 20 de Résonance par seconde, sans jamais redescendre "
  "sous le seuil de son palier actuel (d'où une ligne par palier).")
D("core/half", "Travail fait toutes les demi-secondes (tick 10 et tick 20) : traction de l'Élan, état de vol plané, "
  "mise à jour du HUD. Les tags zy.mp*/zy.mq* d'Élan sont remis à zéro ici avant d'être recalculés.")
D("core/heartbeat", "Décompte de zy.alive à chaque tick ; à zéro, le joueur n'est plus ZyoN : son réseau est retiré.")
D("core/init", "Premier passage d'un nouveau ZyoN : lui donne un identifiant unique (zy.id), sa Résonance et son "
  "sceau de départ.")
D("core/oath", "Déclenche le Serment (palier 7, 6 sceaux) : 8 secondes de réseau parfait (zy.oath = 160 ticks).")
D("core/oath_end", "Fin du Serment : tous les sceaux se brisent, coût de 15 Flux et verrou de 60 s (30 s avec "
  "l'augmentation Serment stable).")
D("core/pressure", "Pression du réseau, chaque seconde : la Sync baisse de 3, le Flux bas fait mal, la saturation "
  "ralentit, et les minuteurs de signature hostile et d'événement réseau avancent.")
D("core/pulse", "Touche de l'Impulsion (pouvoir zy:pulse) : ouvre le contexte, compte les sceaux, décide.",
  "en tant que le joueur ZyoN, par le pouvoir Apoli zy:pulse.")
D("core/pulse_logic", "Décide ce que fait l'Impulsion : Serment si palier 7 et 6 sceaux, sinon refus (palier, "
  "recharge, faim), sinon 5 s d'Impulsion et 30 s de recharge. Chaque refus sort avec « return run ».")
D("core/remove", "Le joueur a quitté l'origine : retire tous ses sceaux et ses effets de Transfusion.")
D("core/second", "Travail fait une fois par seconde pour un ZyoN : liens, câbles, effets de chaque sceau, coût, "
  "pression, progression. Appelée par core/tick quand le compteur zy.sec atteint 20.")
D("core/sever", "Coupe tout le réseau d'un ZyoN (à sa mort) : retire chaque sceau qui porte son identifiant.")
D("core/signature", "Signature hostile : un monstre à moins de 24 blocs « verrouille » le réseau, puis le prochain "
  "verrou est tiré au hasard entre 90 et 150 s (240-360 s avec le Brouilleur).")
D("core/signature_lock", "Le monstre choisi prend un dégât symbolique de la part du ZyoN : il le prend pour cible.",
  "en tant que le monstre choisi.")
D("core/stats", "Recalcule le palier à partir de la Résonance, puis toutes les valeurs qui en dépendent : nombre de "
  "sceaux (zy.cap), portée (zy.range), débit, multiplicateurs. Les augmentations (zy.a*) ajustent ensuite.")
D("core/swap", "Échange rapide entre le Siphon et le dernier sceau utilisé (zy.last).")
D("core/swap_to_siphon", "Mémorise le sceau courant puis passe au Siphon.")
D("core/sweep", "Nettoyage : si le propriétaire d'un sceau n'est plus connecté, le sceau est retiré.",
  "en tant que chaque entité scellée, une fois par seconde.")
D("core/tick", "Cœur d'un ZyoN, à chaque tick : ouvre le contexte, gère les entrées (touches maintenues, main "
  "chargée), les minuteurs, le HUD, le flux, l'Émetteur, et appelle core/second une fois par seconde. Se termine "
  "par core/end.", "en tant que et à la position de chaque joueur ZyoN (tag zy.z), depuis zy:tick.")
D("core/tier_up", "Passage de palier : progrès, notification, sons et particules.")
D("core/upkeep", "Coût d'entretien du réseau, chaque seconde : chaque sceau coûte du Flux selon son type. Le total "
  "s'accumule dans zy.cost, que network/flow retire ensuite de la faim.")

# ======================================================================= adv
D("adv/init", "Donne les progrès de départ la première fois (tag zy.adv pour ne le faire qu'une fois).")
D("adv/tiers", "Accorde les progrès de palier déjà atteints (utile après une mise à jour ou un retour en arrière).")

# ======================================================================= aim
D("aim/none", "Rien n'est visé : message « aucune cible ».")
D("aim/remote", "Contact à distance (augmentation) : lance un rayon depuis les yeux pour trouver le premier être "
  "vivant à moins de 6 blocs, en traversant les blocs du tag #zy:see_through.", "en tant que le ZyoN.")
D("aim/remote_step", "Un pas du rayon de Contact à distance (0,25 bloc). S'arrête sur un être vivant, sur un bloc "
  "opaque, ou après 24 pas. Technique classique du rayon récursif en mcfunction : chaque appel avance avec "
  "« positioned ^ ^ ^0.25 » puis se rappelle lui-même.")
D("aim/shatter", "Visée de rupture : cherche, dans la direction du regard, un de TES sceaux à briser.")
D("aim/step", "Un pas du rayon de rupture (0,5 bloc, 96 pas au plus) ; ne retient que les sceaux du ZyoN (#ao).")
D("aim/touch", "Main chargée + clic droit sur une herbe, une vitre… : touche l'être juste derrière (3,5 blocs).",
  "en tant que le ZyoN, par le pouvoir zy:touch_through.")
D("aim/touch_step", "Un pas du rayon de toucher à travers (0,25 bloc, 14 pas au plus).")

# ======================================================================= aug
D("aug/owe", "Il manque des points d'augmentation au joueur : les ajoute à sa réserve et l'en informe.")
D("aug/points", "Calcule les points d'augmentation mérités (2 par palier + 1 par exploit, Empreinte et rang "
  "d'explorateur) et donne la différence avec ce qui a déjà été donné.")
D("aug/refresh", "Force l'existence du score zy.a0 (un score jamais posé ne peut pas être testé par Apoli).")

# ======================================================================= cfg (réglages par /trigger zy.cfg)
D("cfg/run", "Réglages du joueur par /trigger zy.cfg set <n> : 1 HUD, 2-5 pages de la console, 4 aide, 6 contrat, "
  "7 onglet Équipe, 8 Empreintes, 20-25 profils d'Émetteur. Un trigger est le seul score qu'un joueur non-opérateur "
  "peut modifier : c'est la façon standard d'offrir des boutons dans le chat.")
D("cfg/help", "Affiche les commandes et les touches dans le chat.")
D("cfg/hud_auto", "Rend le HUD de supervision visible.")
D("cfg/hud_cycle", "Bascule le HUD de supervision entre visible et caché.")
D("cfg/hud_guide", "Guide de lecture du HUD dans le chat.")
D("cfg/hud_off", "Cache le HUD de supervision.")

# ======================================================================= dial (roue des sceaux)
D("dial/open", "Ouvre la roue des sceaux (touche maintenue).")
D("dial/close", "Ferme la roue et charge la main avec le sceau choisi s'il est déverrouillé.")

# ======================================================================= debug
D("debug/help", "Menu de débogage cliquable (/function zy:debug/help). Réservé aux tests.")
D("debug/guard", "Refuse la commande si le joueur n'est pas ZyoN (les autres fonctions debug commencent par elle).")
D("debug/clear", "Dissout tout le réseau et supprime les mannequins de test.")
D("debug/collapse", "Force l'endormissement de tous les sceaux (test du réveil).")
D("debug/cooldowns", "Remet à zéro toutes les recharges.")
D("debug/dummies", "Fait apparaître des mannequins immobiles (vache, zombie, villageois, golem…) pour tester.")
D("debug/event", "Déclenche tout de suite un événement réseau.")
D("debug/flux_full", "Remplit le Flux (saturation).")
D("debug/flux_low", "Vide le Flux (faim).")
D("debug/force_apply", "Pose le sceau sélectionné sur l'entité, sans les vérifications habituelles.")
D("debug/gear", "Donne les 4 Émetteurs et 16 éclats de Sigilite.")
D("debug/hud", "Raccourci vers cfg/hud_cycle.")
D("debug/info", "Affiche l'état du réseau dans le chat.")
D("debug/keys", "Raccourci vers cfg/help.")
D("debug/max", "Palier 7, Flux plein, recharges à zéro.")
D("debug/oath_ready", "Prépare un Serment : palier max, mannequins scellés.")
D("debug/overload", "Prépare une surcharge pour la tester.")
D("debug/points", "Donne 5 points d'augmentation.")
D("debug/relay_line", "Aligne des vaches à 5, 12, 19, 26 blocs pour tester la chaîne de Relais.")
D("debug/reset", "Remet le ZyoN à zéro (réseau, Résonance, augmentations).")
D("debug/resonance_add", "Ajoute 1 000 de Résonance.")
D("debug/seal_dummies", "Scelle tous les mannequins avec le sceau sélectionné.")
D("debug/sidebar", "Affiche ou cache le tableau latéral de débogage.")
D("debug/sidebar_off", "Cache le tableau latéral de débogage.")
D("debug/sidebar_tick", "Recopie les valeurs du ZyoN dans le tableau latéral zy.dbg (les noms de lignes sont des "
  "joueurs factices : « tier », « resonance »…).")
D("debug/sync", "Met la Sync à 100.")
M(r"debug/tier/(\d)", "Place le ZyoN au palier {0} (Résonance au seuil exact).")

# ======================================================================= emitter (Émetteur de lien)
D("emitter/tick", "Émetteur, à chaque tick : en main principale c'est le régleur (clic droit = jauge suivante), en "
  "main secondaire le lanceur (clic droit = tirer un paquet). Gère aussi la recharge des paquets et l'affichage.",
  "en tant que chaque ZyoN, depuis core/tick.")
D("emitter/tier", "Lit quel Émetteur (Mk I à IV) est en main secondaire, d'après son custom_model_data "
  "(7311 à 7314), puis en déduit portée, recharge et nombre de paquets.")
D("emitter/try", "Tentative de tir : refuse si la main n'est pas chargée, s'il n'y a plus de paquet ou si le Flux "
  "est trop bas ; sinon consomme un paquet et tire.")
D("emitter/fire", "Fait apparaître le paquet (un item_display) devant le joueur et lui transmet propriétaire, mode "
  "et portée via des joueurs factices (#po, #pm, #pr).")
D("emitter/packet_init", "Initialise le paquet qui vient d'apparaître : tags, propriétaire, mode, portée, direction.",
  "en tant que le paquet (item_display) tout juste invoqué.")
D("emitter/packet_tick", "Fait avancer un paquet d'un bloc par tick, en deux pas de 0,5 bloc pour ne rien traverser.",
  "en tant que et à la position de chaque paquet.")
D("emitter/packet_step", "Un pas de 0,5 bloc : disparaît contre un bloc solide ; s'arrête sur un être vivant.")
D("emitter/packet_hit", "Le paquet a touché un être : le désigne comme cible et prévient le ZyoN qui l'a tiré.")
D("emitter/packet_fizzle", "Le paquet s'éteint (portée atteinte ou bloc) : particules et disparition.")
D("emitter/owner_hit", "Prévient le tireur : sa main est rechargée pour 2 ticks pour que le pouvoir zy:emitter_hit "
  "pose le sceau à distance.")
D("emitter/apply", "Pose le sceau sur la cible du paquet, comme un toucher (seal/touch).")
D("emitter/gain", "Un paquet de plus est prêt.")
D("emitter/recharge", "Avance la recharge des paquets.")
D("emitter/none", "Pas d'Émetteur en main : efface l'indicateur.")
D("emitter/ui", "Encode l'état de l'Émetteur (max, paquets, recharge) dans un seul nombre pour le HUD.")
D("emitter/ui_push", "Envoie ce nombre dans la ressource Apoli zy:emitter_ui, que le HUD lit.")
M(r"emitter/deny_(\w+)", "Tir refusé ({0}) : notification et son d'échec.")

# ======================================================================= ev (événements réseau)
D("ev/start", "Choisit et lance un événement réseau sur un porteur au hasard. Le prochain est programmé entre 1 et 2 "
  "jours Minecraft (plus souvent aux hauts paliers). Les types débloqués dépendent du palier.")
D("ev/tick", "Chaque seconde, sur un porteur en événement : particules et compte à rebours ; à zéro, échec.",
  "en tant que et à la position du porteur qui a l'événement.")
D("ev/clear", "Retire tous les tags d'événement du porteur.")
D("ev/spike_begin", "Pic de signal (or) : touche le porteur avec une main chargée avant 10 s.")
D("ev/spike_ok", "Pic réussi : Résonance, gain et Sync.")
D("ev/spike_miss", "Pic manqué : la Sync baisse.")
D("ev/intr_begin", "Intrusion Oméga (rouge) : touche le porteur avant 10 s ou le sceau saute.")
D("ev/intr_ok", "Intrusion repoussée : Sync.")
D("ev/intr_fail", "Intrusion réussie : Wither, contrecoup, et le sceau du porteur tombe.")
D("ev/drift_begin", "Dérive (violet) : reste à moins de 6 blocs du porteur pendant 5 s.")
D("ev/drift_ok", "Dérive stabilisée : sceau régénéré, Résonance, Sync.")
D("ev/drift_fail", "Dérive perdue : le sceau perd de l'intégrité.")
D("ev/echo_begin", "Écho (cyan) : touche le porteur avec un paquet de l'Émetteur.")
D("ev/echo_ok", "Écho réussi : paquets rechargés, Flux et Résonance.")
D("ev/echo_miss", "Écho manqué.")
D("ev/casc_begin", "Cascade (rose) : deux porteurs à toucher en moins de 15 s.")
D("ev/casc_hit", "Un des porteurs de la Cascade est touché ; si c'était le dernier, réussite.")
D("ev/casc_ok", "Cascade réussie : tous les sceaux régénérés, gros bonus.")
D("ev/casc_fail", "Cascade ratée : Sync et contrecoup.")

# ======================================================================= fx
M(r"fx/scan/(\w+)", "Dessine au sol le cercle de balayage coloré du sceau {0} (une particule par point du cercle, "
  "coordonnées précalculées par le générateur : un cercle en mcfunction, c'est simplement une liste de points).")
D("fx/tag_mine", "Marque (zy.fxt) les sceaux actifs du joueur pour un effet visuel.")

# ======================================================================= hud (affichage autour du réticule)
D("hud/update", "Recalcule les pourcentages du HUD (Résonance dans le palier, jauge du sceau, Impulsion / Serment) "
  "puis appelle hud/state.")
D("hud/state", "Envoie l'état du ZyoN au HUD. Le HUD est dessiné par Apoli à partir de « ressources » "
  "(pouvoirs de type resource) : ce fichier recopie chaque score utile dans sa ressource avec "
  "« apoli:resource operation ». Le dessin lui-même est dans powers/hud/*.json.")
D("hud/chrono", "Minuteurs autour du réticule, à chaque tick. L'anneau et l'arc haut-gauche sont animés par le "
  "client : on n'envoie qu'une fois le début, la durée et le mode, et le client anime seul (beaucoup moins de "
  "trafic). Les trois autres arcs changent une fois par seconde. Une valeur n'est renvoyée que si elle a changé "
  "(comparaison avec les scores zy.q*, qui gardent la dernière valeur envoyée).")
D("hud/chrono_ready", "Impulsion rechargée : l'anneau extérieur clignote blanc 1 s et un carillon sonne.")
D("hud/chrono/enc", "Encode un minuteur (couleur, unité, nombre de crans, crans remplis) en un seul entier pour "
  "une ressource Apoli. Entrées : #ct temps restant, #cm durée totale, #cn nombre de crans, #cr sens. Sortie : #ce.")
D("hud/chrono/event", "Arc haut-droit : temps restant de l'événement réseau en cours. Renvoie 1 s'il y a quelque "
  "chose à afficher (« return 1 »), 0 sinon : l'appelant le lit avec « execute store result ».")
D("hud/chrono/drift", "Arc bas-gauche : compte à rebours avant la Dérive (Sync à zéro).")
D("hud/chrono/integ", "Arc bas-droit : intégrité du sceau le plus faible, quand il lui reste 30 s ou moins.")
M(r"hud/chrono/push_(\w+)", "Envoie l'arc {0} à sa ressource Apoli et retient la valeur envoyée.")
D("hud/chrono/s_ring", "Choisit le minuteur de l'anneau, par priorité : verrou, Serment, Impulsion, recharge, "
  "Transfusion, prêt. Le premier « t_* » qui renvoie 1 gagne.")
D("hud/chrono/s_ring_push", "Envoie l'anneau au client seulement s'il a changé : début (temps de jeu + restant), "
  "mode et durée. Le client anime ensuite seul.")
D("hud/chrono/s_tl", "Choisit le minuteur de l'arc haut-gauche (main chargée).")
D("hud/chrono/s_tl_push", "Envoie l'arc haut-gauche au client s'il a changé (même principe que s_ring_push).")
M(r"hud/chrono/t_(\w+)", "Candidat « {0} » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm "
  "(mode et couleur) s'il est actif, sinon 0.")
D("hud/plate", "Plaque décorative derrière les notifications du haut de l'écran, à chaque tick : ouverture, "
  "balayage, fondu. Rien si aucun message n'est affiché.")
D("hud/plate_new", "Nouvelle notification : remet l'animation à zéro et cherche la largeur de la plaque.")
D("hud/plate_lookup", "Table « numéro de notification → largeur de la plaque en pixels » (#pw), calculée par "
  "zy_plate.py en mesurant le texte anglais et français. Une table de « return run » est la façon la plus rapide "
  "de faire un switch en mcfunction.")
D("hud/plate_off", "Aucune notification : cache la plaque.")

# ======================================================================= input (touches)
D("input/p_press", "Touche principale enfoncée : commence à compter la durée d'appui.",
  "en tant que le ZyoN, par le pouvoir zy:place (apoli:action_on_key_press).")
D("input/p_hold", "Touche maintenue, à chaque tick : 0,5 s arme la rupture, 1,5 s arme la dissolution, 10 s annule.")
D("input/p_release", "Touche relâchée : la durée d'appui choisit l'action (zy.act) : 1 charger un sceau, 2 briser, "
  "3 dissoudre, 4 se sceller soi-même (accroupi).")
D("input/p_reset", "Arrête le comptage de l'appui.")
D("input/p_armed_shatter", "Son : la rupture est armée.")
D("input/p_armed_dissolve", "Son : la dissolution est armée.")
D("input/act_clear", "Efface l'action en attente.")
D("input/charge_seal", "Charge la main pour sceller (5 s, 10 s avec l'augmentation Main tenace).")
D("input/charge_shatter", "Charge la main pour briser un sceau.")
D("input/charge_tick", "Main chargée, à chaque tick : décompte et particules près de la main.")
D("input/charge_lost", "La charge est perdue (temps écoulé).")

# ======================================================================= link (le régleur : Émetteur en main principale, ou V)
D("link/aim", "Le régleur, à chaque tick. Émetteur en main principale = réglage (zy.tmode 1) ; touche V maintenue = "
  "lecture seule (zy.tmode 2). Lance un rayon depuis les yeux pour trouver le porteur visé, lit ses canaux, "
  "calcule quelles jauges il possède (zy.tch, un masque : 1 ENTRÉE, 2 SORTIE, 4 OPTION) puis envoie la carte "
  "au HUD.", "en tant que le ZyoN, depuis core/tick.")
D("link/step", "Un pas du rayon du régleur (0,5 bloc) : s'arrête sur le premier porteur (tag zy.tun) ou sur un bloc "
  "opaque ; les blocs de #zy:see_through sont traversés.")
D("link/net", "Rien en vue : carte « réseau », où seul le verrou de surcharge se règle.")
D("link/read", "Lit le sceau affiché du porteur visé : type (#lt), rang et nombre de ses sceaux (#li / #ln), mode "
  "(#lm) et valeurs en direct (#v1 / #v2) pour la ligne sous l'anneau.", "en tant que le porteur visé.")
D("link/ld", "Copie les canaux du sceau affiché (zy.i* / zy.o*) dans le brouillon du régleur (zy.lin / zy.lout).")
D("link/sv", "Réécrit le brouillon du régleur dans les canaux du sceau affiché. Le couple ld / sv permet d'écrire un "
  "seul code de réglage pour huit sceaux qui ont chacun leurs propres scores.")
D("link/digits", "Découpe #v1 / #v2 en chiffres (centaines, dizaines, unités) : le HUD dessine des chiffres, pas "
  "des nombres.")
D("link/opt", "Touche V + touche principale, ou jauge OPTION : change l'option du sceau visé (ou le verrou de "
  "surcharge si rien n'est visé).")
D("link/opt_do", "Aiguillage de l'option selon le type de sceau affiché (zy.lct) : options du réseau entier "
  "(p3, p6, p12, p15, p16) ou option propre au porteur (bopt/t3, t5, t6, t8).")
D("link/opt/p3", "Option de la Vie : toi lié au partage des blessures, ou isolé.")
D("link/opt/p6", "Option de l'Altération : partager les effets néfastes, bénéfiques ou tous.")
D("link/opt/p12", "Option du Relais : portée relayée à 50, 75 ou 100 %.")
D("link/opt/p15", "Option de l'Ancre à la rupture : rappel ou échange de place.")
D("link/opt/p16", "Verrou de surcharge : autorisée (un 4e sceau sur un être explose) ou bloquée (3 maximum).")
M(r"link/optb/p(\d+)", "Même option que link/opt/p{0}, dans l'autre sens (molette vers le bas).")
D("link/bopt/t3", "Option de l'Élan pour CE porteur : attirer, repousser ou laisse.", "en tant que le porteur visé.")
D("link/bopt/t5", "Perception de ce porteur : passe d'Effacer à Révéler (change le tag de type zy.s5 → zy.s8).",
  "en tant que le porteur visé.")
D("link/bopt/t6", "Transfusion de ce porteur : statistique cédée, armure, attaque ou PV max (palier 6 et Empreinte).",
  "en tant que le porteur visé.")
D("link/bopt/t8", "Perception de ce porteur : passe de Révéler à Effacer (zy.s8 → zy.s5).", "en tant que le porteur visé.")
M(r"link/val/(\w+)", "Valeur en direct affichée sous l'anneau pour un porteur de {0} (#v1, #v2), avec la même "
  "formule que l'effet réel pour que l'affichage ne mente pas.")

# ======================================================================= msg (notifications)
M(r"msg/select/(?P<s>\w+)", "Sélectionne le sceau « {s} » dans la roue (zy.sel), l'annonce et met le HUD à jour.")
M(r"msg/(.+)", "Notification « {0} » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), "
  "puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le "
  "« quoi » (un numéro) de l'affichage évite de répéter le texte partout.")

# ======================================================================= multi (multijoueur, zy_multi.py)
D("multi/global", "Multijoueur, une fois par seconde pour tout le serveur : appariement des partenaires de pacte, "
  "nouveau contrat à chaque nouveau jour Minecraft, boss de la Dérive.")
D("multi/second", "Multijoueur, chaque seconde, pour un ZyoN : réactions aux autres origines, liens durables, "
  "partage de Flux avec le partenaire, contrat du jour.", "en tant que le ZyoN, contexte de core/second ouvert.")
D("multi/bond/chat", "Bouton [LIEN DURABLE] du chat (/trigger zy.ok set -3) : demande un lien durable au ZyoN.")
D("multi/bond/level", "Le lien durable monte de niveau : message et son.")
D("multi/bond/sworn", "Lien durable accepté : le joueur garde une part de Résonance en bonus passif.")
D("multi/bond/tick", "Porteur lié pour de bon, chaque seconde : compte le temps passé ensemble (zy.lres) et donne "
  "Chance (10 min), Célérité (1 h), Héros du village (4 h).", "en tant que le porteur lié, depuis multi/second.")
D("multi/boss/can", "Un événement Dérive vient d'être tiré : devient le boss du serveur s'il y a au moins 2 ZyoN "
  "connectés et aucun boss déjà sorti.")
D("multi/boss/spawn", "La Dérive prend forme près d'un ZyoN : PV 60 + 40 par ZyoN en ligne (400 max).")
D("multi/boss/summon", "Invoque le vex géant et sa barre de boss. Fonction à MACRO : les lignes qui commencent par "
  "« $ » reçoivent $(hp) depuis le stockage zy:m boss (« function … with storage zy:m boss »).")
D("multi/boss/second", "Chaque seconde tant que la Dérive est là : barre de vie, résistance sauf si deux joueurs "
  "frappent en 10 s, vague de vol de sceaux, fuite si on la laisse seule.")
D("multi/boss/wave", "Vague : la Dérive vole un sceau à un ZyoN proche au hasard.")
D("multi/boss/steal", "Arrache un sceau au hasard au réseau du ZyoN (3 au plus) : une place de sceau en moins tant "
  "que la Dérive vit (zy.stol).", "en tant que le ZyoN visé.")
D("multi/boss/cap", "Retire du nombre de sceaux (zy.cap) les places volées par la Dérive, sans descendre sous 1.",
  "en tant que le ZyoN, depuis core/stats.")
D("multi/boss/hit", "Un joueur a frappé la Dérive (progrès caché zy:multi/drift_hit) : il compte comme combattant "
  "10 s. Le progrès est aussitôt révoqué pour pouvoir se redéclencher : astuce classique pour détecter un événement.")
D("multi/boss/won", "La Dérive est tuée (progrès caché zy:multi/drift_kill) : récompenses et retour des sceaux.",
  "en tant que le joueur qui a porté le coup fatal.")
D("multi/boss/reward", "Récompense : un ZyoN gagne 600 de Résonance + 400 par sceau volé et +30 de Sync ; les "
  "autres joueurs, de l'expérience.")
D("multi/boss/missing", "La Dérive n'est plus trouvable : après 10 s, elle s'enfuit.")
D("multi/boss/escape", "La Dérive s'enfuit : boss retiré, places de sceau rendues.")
D("multi/boss/gone_msg", "Message : la Dérive s'est dissipée.")
D("multi/boss/rise_msg", "Message : la Dérive a pris forme.")
D("multi/ct/new", "Nouveau jour Minecraft : tire le contrat du jour (type et objectif) pour tous les ZyoN.")
D("multi/ct/reset", "Le ZyoN découvre le contrat du jour : remet sa progression à zéro et l'annonce.")
D("multi/ct/announce", "Annonce le contrat du jour dans le chat.")
D("multi/ct/second", "Chaque seconde : vérifie si le contrat du jour est rempli.")
D("multi/ct/done", "Contrat rempli : Résonance payée, ×1,5 si le partenaire de pacte est à moins de 48 blocs.")
D("multi/ct/rew", "Calcule la récompense du contrat : base + 300 par palier (#rw).")
D("multi/ct/status", "/trigger zy.cfg set 6 : affiche le contrat du jour et sa progression.")
D("multi/hack/aim", "Piratage en PvP : le ZyoN vise à l'Émetteur le porteur d'un autre ZyoN et reste accroupi "
  "3 s (5 s contre un Pare-feu). Le compteur zy.hkp repart de zéro si la cible change.",
  "en tant que le ZyoN, depuis link/aim.")
D("multi/hack/alert", "Prévient la victime au premier tick du piratage.")
D("multi/hack/alarm", "Alarme d'intrusion chez la victime.")
D("multi/hack/hint", "Indice : « accroupis-toi pour pirater ».")
D("multi/hack/done", "Piratage terminé : le sceau est volé si ton réseau a la place (jamais une Transfusion), "
  "sinon le lien est coupé.")
D("multi/hack/steal", "Vol : le sceau et son anneau changent de propriétaire (zy.owner) et rejoignent ton réseau.")
D("multi/hack/cut", "Coupure : le sceau piraté est détruit.", "en tant que le porteur piraté.")
D("multi/hack/cut_msg", "Message : pas de place, lien coupé.")
D("multi/hack/victim", "Message et perte de Sync chez la victime du piratage.")
D("multi/prof/init", "Valeurs d'usine des 3 profils d'Émetteur, la première fois (« unless score … matches 0.. » = "
  "seulement si le score n'existe pas encore).")
D("multi/prof/load", "Charge le profil n° #sp dans les variables #c0 … #c8 (une par jauge).")
D("multi/prof/store", "Écrit #c0 … #c8 dans le profil n° #sp.")
D("multi/prof/grab", "Lit les jauges du dernier porteur réglé dans #c0 … #c8.", "en tant que ce porteur.")
D("multi/prof/set", "Applique #c0 … #c8 à toutes les jauges d'un porteur.", "en tant que le porteur.")
D("multi/prof/apply_all", "Applique le profil actif à tous les porteurs du ZyoN.")
D("multi/prof/fresh", "Applique le profil actif à un sceau qui vient d'être posé.")
D("multi/prof/cycle", "Émetteur en main, rien de visé, clic droit : profil suivant.")
M(r"multi/prof/use(\d)", "Active le profil {0} et l'applique à tout le réseau.")
D("multi/prof/off", "Désactive les profils.")
D("multi/prof/save", "Enregistre les réglages du dernier porteur réglé dans le profil actif.")
D("multi/prof/share", "Envoie le profil actif au partenaire de pacte.")
D("multi/prof/receive", "Reçoit le profil du partenaire.")
M(r"multi/prof/msg_(\w+)", "Refus ({0}) : notification et son.")
D("multi/react/second", "Réactions aux autres origines, d'après leur comportement et non leur nom : téléporteurs → "
  "Ancre à portée double ; immunisés au feu → pas de feu par l'Altération ; planeurs → l'Élan laisse leur vol ; "
  "invisibles sous Perception → révélés.")
D("multi/react/reveal", "Révèle un être invisible (lueur 2 s, tag zy.revd).")
D("multi/react/far", "Les porteurs d'Ancre marqués zy.far rejoignent le réseau à portée double. Fonction à macro : "
  "$(rx) vient du stockage zy:m r.")
D("multi/react/tp", "Joueur scellé, chaque tick : un saut de 12 blocs ou plus en un tick = téléportation (perle ou "
  "pouvoir d'origine). Compare la position avec celle du tick précédent.")
D("multi/react/tp_cmp", "Calcule l'écart de position (valeurs absolues) avec le tick précédent et marque zy.xtp.")
D("multi/team/pairs", "Partenaires : deux ZyoN dont l'un fait confiance à l'autre (zy.trust = identifiant de pacte). "
  "Remplit zy.mate (pacte du partenaire) et zy.mid (son zy.id).")
D("multi/team/pair", "Cherche le partenaire de ce ZyoN.")
D("multi/team/pair2", "Inscrit le lien de partenaires des deux côtés.")
D("multi/team/share", "Toutes les 2 s, à moins de 48 blocs : le partenaire le plus riche donne 1 Flux, l'autre en "
  "reçoit 0,8.")
D("multi/team/give", "Transfert de Flux entre partenaires (coût d'un côté, gain de l'autre) et particules.")
D("multi/team/tun", "Émetteur en main : marque les êtres que le rayon du régleur peut choisir. zy.tun = tes porteurs ; "
  "zy.tunm = ceux du partenaire (réglables) ; zy.tunx = ceux des autres en PvP (piratables).")
D("multi/team/interfere", "Tu vises un être déjà scellé par un autre ZyoN : message d'interférence, ou « porteur du "
  "partenaire » si c'est ton partenaire.", "en tant que l'être visé.")
D("multi/team/interfered", "Message chez le propriétaire : un autre ZyoN a visé ton porteur.")
D("multi/team/mate_bearer", "Message : c'est un porteur de ton partenaire, règle-le à l'Émetteur.")

# ======================================================================= network (le réseau : portée, relais, sommeil, flux)
D("network/links", "Recalcule chaque seconde qui est relié au ZyoN. Le ZyoN est la source (zy.hop = -1) ; "
  "network/spread est appelé 6 fois : chaque appel ajoute un « saut » (un porteur proche d'un porteur déjà relié "
  "rejoint le réseau). C'est une propagation en largeur sans boucle, plafonnée à 6 sauts. Les porteurs non joints "
  "s'endorment, ceux qui reviennent se réveillent.", "en tant que le ZyoN, depuis core/second.")
D("network/spread", "Un saut de propagation : tout porteur à portée (zy.range) d'un porteur relié, ou à portée "
  "relayée (r2) d'un Relais relié, rejoint le réseau. Fonction à macro : $(r) et $(r2) viennent du stockage zy:m r.")
D("network/join", "Le porteur rejoint le réseau : son nombre de sauts = celui du voisin relié le plus proche + 1.",
  "en tant que le porteur qui rejoint.")
D("network/join_relay", "Le porteur rejoint le réseau par un Relais (portée relayée).", "en tant que le porteur.")
D("network/signal", "Force du signal d'un porteur : baisse de 20 % par saut (10 % avec l'augmentation Antenne).")
D("network/relay_check", "Accorde le progrès « Relais » quand un porteur relié est au-delà de la portée directe.")
D("network/sleep", "Le porteur sort de portée : son sceau s'endort (tag zy.dormant), il ne coûte ni ne rapporte plus.",
  "en tant que le porteur.")
D("network/wake", "Le porteur revient à portée : son sceau se réveille et reprend ses PV de référence.",
  "en tant que le porteur.")
D("network/dormant_tick", "Sceau endormi, chaque seconde : particules grises ; au bout de 30 s (sauf augmentation "
  "Persistance) le lien casse et le réseau mord.", "en tant que le porteur endormi.")
D("network/link_report", "Un sceau a cassé hors du contexte de son ZyoN : retrouve le propriétaire pour le prévenir.")
D("network/link_cut", "Prévient le ZyoN que le lien est coupé (contrecoup et message).")
D("network/backlash", "Contrecoup : le réseau blesse le ZyoN (2 dégâts, 1 avec l'augmentation Pare-chocs) et coûte "
  "2 Flux. Type de dégât zy:backlash, pour que le message de mort soit le bon.")
D("network/collapse", "Effondrement : contrecoup, coût et effets.")
D("network/overload_check", "Un être porte 4 sceaux ou plus : lance la surcharge (si elle est autorisée).",
  "en tant que l'être scellé.")
D("network/overload_start", "Début de la surcharge : 2 s de bourdonnement avant l'explosion.")
D("network/overload_tick", "Surcharge en cours, à chaque tick : pulsation de particules ; à zéro, explosion.")
D("network/explode", "Explosion de surcharge : dégâts autour (zy.blast), progrès, sceaux retirés. Passe la valeur "
  "des dégâts par le stockage zy:m b.d pour l'utiliser dans la macro network/blast.")
D("network/blast", "Inflige $(d) dégâts de surcharge à @s de la part du ZyoN. Fonction à macro : « damage » "
  "n'accepte pas un score, alors on passe par un stockage.")
D("network/cables", "Dessine les câbles visibles du réseau (une fois par seconde).")
D("network/cable", "Câble d'un porteur vers le nœud vers lequel il est relié (zy.up).", "en tant que le porteur.")
D("network/cable_up", "Marque le nœud amont (un saut de moins) le plus proche. Macro : $(h).")
D("network/cable_step", "Un pas de particule du câble, jusqu'au nœud amont (récursif).")
D("network/flow", "Impulsions animées le long des liens, tous les 2 ticks, visibles par le ZyoN seul : couleur = "
  "sceau, sens = sens du flux, état = surcharge / incident / extinction.")
D("network/flow_link", "Impulsions d'un lien : trouve le nœud amont et la distance.", "en tant que le porteur.")
D("network/flow_col", "Choisit la couleur et le sens des impulsions de ce lien (#dir : 0 vers le porteur, 1 vers le "
  "ZyoN, 2 les deux).")
D("network/flow_step", "Un pas des impulsions le long du lien (récursif).")
D("network/flow_p", "Une particule colorée. Macro : la couleur $(r) $(g) $(b) et la taille $(s) viennent du stockage.")

# ======================================================================= origin (choisir / quitter l'origine)
D("origin/added", "L'origine ZyoN vient d'être (re)donnée : initialise si besoin, puis statistiques et HUD.",
  "en tant que le joueur, par le pouvoir zy:lifecycle.")
D("origin/fresh", "Premier choix de l'origine : identifiant, réglages par défaut, premier événement dans 1-2 jours.",
  "en tant que le joueur, par le pouvoir zy:lifecycle.")
D("origin/wipe", "L'origine est retirée : coupe le réseau, puis efface tous les scores du joueur (wipe_all), ou "
  "seulement ceux d'opérateur s'il porte lui-même un sceau d'un autre ZyoN (wipe_op).",
  "en tant que le joueur, par le pouvoir zy:lifecycle.")
D("origin/wipe_all", "Efface tous les scores, tags et progrès ZyoN du joueur (« scoreboard players reset »).")
D("origin/wipe_op", "Efface les scores d'opérateur du joueur mais garde ceux de porteur : il reste scellé par un autre "
  "ZyoN.")

# ======================================================================= pact (consentement entre joueurs)
D("pact/ask", "Le joueur visé n'a pas encore accepté de pacte avec ce ZyoN : lui envoie une demande.",
  "en tant que le ZyoN.")
D("pact/ask_target", "Reçoit la demande de pacte (une seule fois par 5 s) et ouvre la fenêtre ACCEPTER / REFUSER.",
  "en tant que le joueur visé.")
D("pact/ask_msg", "Message de demande de pacte avec boutons cliquables. Macro : identifiant du pacte.")
D("pact/accept", "Pacte accepté (/trigger zy.ok set <pacte>) : le joueur fait confiance au ZyoN (zy.trust).")
D("pact/neg", "Valeurs négatives de /trigger zy.ok : -1 rompre le pacte, -2 refuser, -3 lien durable.")
D("pact/refuse", "Refus : prévient le ZyoN.")
D("pact/revoke", "Le joueur rompt le pacte : son sceau tombe (en PvP il reste, avec un avertissement).")
D("pact/rearm", "Remet le trigger zy.ok à zéro et l'autorise de nouveau (un trigger se désactive après usage).")
D("pact/pid", "Identifiant de pacte permanent : zy.id change à chaque mort, le pacte ne doit pas changer.")
D("pact/sealed_msg", "Prévient un joueur qu'il vient d'être scellé, avec le bouton pour rompre.")
D("pact/told_ok", "Confirme au ZyoN que le pacte est accepté.")

# ======================================================================= rcon (3e touche : vue des liens)
D("rcon/press", "3e touche enfoncée : commence à compter.", "en tant que le ZyoN, par un pouvoir de touche.")
D("rcon/hold", "3e touche maintenue : après 6 ticks, ouvre la vue des liens (carte sous le réticule).")
D("rcon/open", "Ouvre la vue des liens (zy.con = 1), lue par link/aim.")
D("rcon/release", "3e touche relâchée : un appui court fait l'échange rapide de sceau, un appui long ferme la vue.")
D("rcon/defaults", "Remet dans leurs bornes les options du réseau (zy.p*) : une valeur absente ou hors limites prend "
  "sa valeur par défaut. Motif « unless score … matches 0..2 run set » = valider une entrée.")

# ======================================================================= prog (Empreintes et progression, zy_prints.py)
D("prog/second", "Progression, chaque seconde : migration unique des anciens ZyoN, remboursement unique de l'arbre, "
  "détection des Empreintes, exploration, usure du Siphon.", "en tant que le ZyoN, depuis core/second.")
D("prog/detect", "Surveille chaque seconde l'étape en cours (zy.ptN) de chaque Empreinte manquante. Relais : 2 porteurs "
  "lointains, puis un porteur dans un village, puis dans un avant-poste / chambres / manoir. Élan : monture rapide, nage sous la "
  "Grâce du dauphin, élytres. Altération : 2 effets, 4 effets, effet de balise ou de conduit. Perception : 10 monstres tués dans "
  "le noir sous la couche 0, un être invisible tué, 60 s dans une cité antique. Transfusion : 100 PV soignés, un animal "
  "apprivoisé soigné, un raid gagné. Ancre : perle de 30 blocs dans le Nether, l'End, une passerelle de l'End. Chaque étape "
  "réussie appelle prog/print/trN.",
  "en tant que et à la position du ZyoN.")
D("prog/count", "Compte les Empreintes obtenues (zy.prn).")
M(r"prog/print/g(\d)", "Accorde l'Empreinte n° {0} (" + ", ".join(f"{k} {v}" for k, v in SCEAUX.items() if k in "234567")
  + ") : score zy.pr{0}, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête).")
M(r"prog/print/tr(\d)", "L'étape en cours de l'Empreinte n° {0} vient d'être réussie : on passe à la suivante (zy.pt{0}). "
  "Rien si l'essai précédent a moins de quelques secondes (zy.pc{0}) ; si ton palier est trop bas pour ta prochaine Empreinte "
  "(palier = nombre d'Empreintes + 1), l'étape ne compte pas (weak{0}). 3 étapes donnent l'Empreinte (prog/print/g{0}).")
D("prog/gate", "Verrous d'aventure, juste après le calcul du palier (core/stats) : le palier k (2 à 7) demande l'étape zy.avk. "
  "Sans elle, le palier est ramené au dernier permis et la Résonance s'arrête juste sous le seuil suivant. Rien tant que la migration (zy.avv) n'a pas eu lieu.")
D("prog/av/capped", "Première fois que la Résonance bute à ce palier : notification « signal plafonné » et énigme de l'étape qui ouvre la suite (zy.avn).")
D("prog/av/detect", "Chaque seconde : vérifie les étapes de l'aventure pas encore atteintes (prog/av/c2 à c7).")
M(r"prog/av/c(\d)", "Étape n° {0} de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de l'End, "
  "7 Wither ou cité antique) : la marque zy.av{0} si elle est atteinte maintenant.")
D("prog/av/open", "Une étape vient d'être atteinte : le plafond peut se lever (prog/gate décide), notification si la Résonance était plafonnée (zy.avn).")
D("prog/av/open_note", "Notification « le réseau s'ouvre » quand une étape débloque la Résonance.")
D("prog/av/migrate", "Une seule fois par ZyoN (zy.avv) : donne les étapes des paliers déjà atteints, pour que personne ne perde de palier.")
D("admin/adventure_all", "Commande d'op, sur soi : toutes les étapes de l'aventure (pour tester les hauts paliers).")
M(r"prog/print/weak(\d)", "L'exploit de l'Empreinte n° {0} a été réussi sous le palier requis : rien n'est enregistré, "
  "notification « signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc{0}).")
M(r"prog/print/t(\d)", "Retire l'Empreinte n° {0} (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.")
D("prog/print/give", "Aiguillage : accorde l'Empreinte n° #pn (admin/print_give).")
D("prog/print/take", "Aiguillage : retire l'Empreinte n° #pn (admin/print_take).")
D("prog/migrate", "Une seule fois par ZyoN (zy.prv) : donne les Empreintes que son ancien palier donnait avant leur "
  "arrivée, sans notifications en rafale. Exemple de migration de sauvegarde après un changement de règles.")
D("prog/explore", "Rangs d'explorateur : 3, 10 et 20 découvertes.")
D("prog/explore_note", "Notification : nouveau rang d'explorateur.")
D("prog/disc/b", "Découverte d'un biome rare : Résonance (#rw), Sync, notification.")
M(r"prog/disc/r/s_(\w+)", "Récompense de l'avancement caché zy:disc/s_{0} (première visite de cette structure) : "
  "seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard.")
M(r"prog/disc/r/b_(\w+)", "Récompense de l'avancement caché zy:disc/b_{0} (première visite de ce biome rare) : "
  "seul un ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard.")
D("prog/disc/s", "Découverte d'une structure : Résonance (#rw), Sync, notification.")
D("prog/heal", "Résonance pour les soins de Vie donnés à un allié (pas à un monstre ni à soi), ×2 par dixième de PV.",
  "en tant que le porteur soigné ; #tot = dixièmes de PV soignés.")
D("prog/support", "Transfusion en soutien (sur soi) : +3 de Résonance par porteur aidé et par seconde (4 au plus).")
D("prog/siph_res", "Résonance tirée d'une source de Siphon, réduite par l'usure : #g × (100 − usure %) / 100.",
  "en tant que la source.")
D("prog/wear_up", "Siphon utilisé seul pendant une minute : usure +10 % (60 % au plus).")
D("prog/wear_down", "Résonance venue d'autre chose que le Siphon : l'usure baisse de 1 % par 25.")
D("prog/wear_rest", "Une minute sans siphonner : usure −10 %.")
D("prog/wear_clear", "Usure revenue à zéro : notification.")
D("prog/kill_unseen", "Un être invisible ou effacé a été tué (progrès caché zy:disc/kill_unseen) : Empreinte de "
  "Perception. Le progrès est révoqué pour pouvoir resservir.")
D("prog/pearl_start", "Perle lancée : retient la position de départ.")
D("prog/pearl_check", "Quelques secondes plus tard : arrivé à 30 blocs ou plus ? Empreinte de l'Ancre.")
D("prog/key/burst", "Clef Surcharge : la charge en réserve déclenche l'Impulsion pendant sa recharge.")
D("prog/key/overcharge", "Clef Surcharge : 3 Flux de surplus rechargent l'Impulsion 10 s plus vite, ou mettent une "
  "deuxième charge en réserve.")
D("prog/key/vital", "Clef Écho vital : tu récupères un tiers de ce que la Vie a donné à l'allié (pouvoir "
  "zy:prog/keyheal).")
D("prog/status", "/trigger zy.cfg set 8 : bilan de progression dans le chat.")
D("prog/tree1", "L'arbre d'augmentations a changé de forme : remboursement unique, étape 1 (vider l'arbre).")
D("prog/tree2", "Remboursement, étape 2 (une seconde plus tard) : rendre les points.")

# ======================================================================= ring (anneaux lumineux sous les porteurs)
D("ring/add", "Crée l'anneau d'un nouveau sceau sous le porteur : un item_display (flèche à pointe colorée avec un "
  "modèle personnalisé), une couche de plus par sceau déjà présent.", "en tant que et à la position du porteur.")
D("ring/setup", "Initialise l'anneau tout juste invoqué : identifiant du porteur (zy.uid), couche, type, taille, "
  "puis le fait chevaucher son porteur.", "en tant que le nouvel anneau.")
D("ring/follow", "Chaque tick, l'anneau suit son porteur. Chemin rapide : l'anneau CHEVAUCHE son porteur (ride), "
  "« execute on vehicle » le retrouve sans parcourir toutes les entités. Sinon il le cherche par zy.uid ; s'il ne "
  "le trouve plus, il disparaît et signale le lien cassé.", "en tant que chaque anneau, depuis zy:tick.")
D("ring/spin", "Fait tourner l'anneau d'un quart de tour par seconde, dans un sens ou l'autre selon la couche. La "
  "rotation est interpolée par le client (interpolation_duration 20) : un seul ordre par seconde suffit pour une "
  "animation fluide.", "en tant que chaque anneau, une fois par seconde.")
D("ring/glyph", "Choisit la couleur et le modèle de l'anneau selon le type de sceau (#type) et la couche (#lay), dans "
  "le stockage zy:m ring.")
D("ring/text", "Applique le modèle et la couleur choisis à l'item de l'anneau. Macro : $(m) modèle, $(c) couleur.")
D("ring/recolor", "Recolore tous les anneaux d'un porteur (événement en cours, changement de mode).",
  "en tant que le porteur.")
D("ring/recolor_one", "Recolore un anneau.", "en tant que l'anneau.")
D("ring/grow", "Animation d'apparition : l'anneau grossit.")
D("ring/settle", "Fin d'apparition : l'anneau prend lentement sa taille finale.")
D("ring/scale", "Change la taille de l'anneau avec une interpolation de 5 ticks. Macro : $(s).")
D("ring/scale_slow", "Change la taille de l'anneau avec une interpolation de 6 ticks. Macro : $(s).")
D("ring/burst", "Animation de disparition (l'anneau éclate puis meurt dans ring/dying).")
D("ring/burst_all", "Fait éclater tous les anneaux d'un porteur.", "en tant que le porteur.")
D("ring/dying", "Compte à rebours avant de supprimer l'anneau éclaté.")
D("ring/remove_type", "Retire l'anneau d'un type de sceau précis et resserre les couches restantes.")
D("ring/shift_in", "Une couche intérieure a disparu : l'anneau descend d'une couche.")
D("ring/seat", "Ajuste la hauteur de l'anneau aux pieds du porteur qu'il chevauche (décalage en centièmes).")
D("ring/offset", "Applique un décalage vertical à l'anneau (via util/dec_signed et une macro).")
D("ring/offset_apply", "Macro : translation verticale $(s) de l'anneau.")
D("ring/offset_zero", "Annule le décalage vertical.")
D("ring/loose", "L'anneau ne chevauche pas (cas d'un joueur porteur) : le suit par téléportation.")
D("ring/queue_mount", "Prépare le montage de l'anneau sur un joueur : seul un pouvoir Apoli peut faire monter une "
  "entité sur un joueur, d'où les tags zy.mountme / zy.mounthost lus par zy:place.")
D("ring/mount_done", "Montage terminé : retire les tags de préparation.")
D("ring/hide", "Cache l'anneau (porteur effacé par la Perception) : view_range à 0.")
D("ring/show", "Montre de nouveau l'anneau.")
D("ring/migrate", "Migration : les anneaux des toutes premières versions utilisaient une armure de cheval en cuir, "
  "ils passent à la flèche à pointe.")

# ======================================================================= seal (poser, briser, entretenir un sceau)
D("seal/touch", "Main chargée qui touche un être : réussit un événement réseau s'il y en a un, sinon pose (charge "
  "de sceau) ou brise (charge de rupture).", "en tant que le ZyoN ; la cible porte le tag zy.tgt.")
D("seal/place", "Pose d'un sceau : ouvre le contexte, compte, vérifie, ferme.")
D("seal/place_check", "Toutes les vérifications avant de sceller, dans l'ordre, chacune sort avec « return run » et "
  "son message : pas vivant, verrou du Serment, sceau verrouillé, soi-même interdit, joueur sans pacte, être d'un "
  "autre ZyoN, déjà scellé (= rafraîchir), être saturé, trop de Siphons, réseau plein, résistance magique. Si tout "
  "passe : seal/apply. Lire ce fichier de haut en bas, c'est lire les règles du jeu.")
D("seal/place_self", "Se sceller soi-même (accroupi) : la cible est le ZyoN.")
D("seal/apply", "Pose effective : propriétaire, intégrité 120 s, Sync, puis seal/apply/<type> selon le sceau "
  "sélectionné, la couche de l'anneau et les canaux par défaut (4 = 100 %).", "en tant que la cible.")
M(r"seal/apply/(?P<s>\w+)", "Pose le sceau {s} : tag de type zy.s<n>, cercle de balayage coloré, son et réglages "
  "propres à ce sceau.")
D("seal/new", "Premier sceau sur cet être : le mesure, lui donne le tag zy.m et un identifiant unique zy.uid.")
D("seal/measure", "Mesure la demi-largeur de la hitbox de l'être, au vingtième de bloc, pour adapter la taille de "
  "l'anneau. Astuce : @s[dx=0,dy=0,dz=0] ne réussit que si la hitbox touche le volume testé ; on décale le volume "
  "de 0,05 en 0,05 et on garde le dernier qui touche.", "en tant que et à la position de l'être.")
D("seal/stack", "Compte combien de sceaux porte cet être (zy.stack).")
D("seal/has_it", "Le sceau sélectionné est-il déjà sur la cible ? (#d = 1 si oui).")
D("seal/has_it_self", "Même question, vue depuis l'être lui-même.")
D("seal/required", "Le sceau sélectionné est-il disponible ? Pose #req à 0 (oui) ou 99 (verrouillé). Siphon et Vie "
  "sont libres dès le départ, les autres demandent leur Empreinte. Les appelants comparent toujours "
  "« zy.tier < #req » : 99 n'est jamais atteint.")
D("seal/refresh", "Sceau déjà présent : on le rafraîchit (intégrité à 120 s) et on gagne un peu de Sync.")
D("seal/rejected", "L'être résiste (résistance magique de son armure) : particules rouges et message.")
D("seal/wear", "Usure d'un sceau, chaque seconde : l'intégrité baisse (deux fois plus vite pendant la Dérive) ; à "
  "20 s, avertissement ; à 0, effondrement. Les premières lignes donnent leur valeur par défaut aux canaux qui "
  "n'existent pas encore.", "en tant que chaque porteur actif.")
D("seal/release", "Effet de rupture propre à chaque sceau (fronde de l'Élan, explosion d'Altération, rappel de "
  "l'Ancre…), avant de retirer le sceau.", "en tant que le porteur.")
D("seal/clear", "Retire complètement tous les sceaux d'un être : tags, scores, effets, anneaux. C'est la fonction "
  "de nettoyage à appeler dans tous les cas de fin.", "en tant que l'être.")
D("seal/clear_if_empty", "Nettoie l'être s'il ne porte plus aucun sceau.")
D("seal/check_owner", "Si le propriétaire du sceau n'est plus connecté, retire le sceau.", "en tant que le porteur.")
D("seal/shatter", "Rupture visée : ouvre le contexte, brise, recompte, met le HUD à jour.")
D("seal/shatter_logic", "Rien de visé = tout dissoudre ; pas à toi = refus ; sinon effet de rupture puis retrait.")
D("seal/dissolve", "Dissout tout le réseau (appui long).")
D("seal/dissolve_all", "Dissolution complète, avec ouverture et fermeture du contexte.")
D("seal/self_release", "Un porteur se libère lui-même (trigger) : son sceau tombe.")

# ======================================================================= admin (commandes d'opérateur)
D("admin/help", "Liste cliquable des commandes d'administration.")
D("admin/slots", "Fixe le nombre de places ZyoN du serveur : /function zy:admin/slots {n:3} (0 = illimité). Fonction "
  "à macro : l'argument entre accolades remplace $(n).")
D("admin/slots_list", "Affiche les places prises et leurs titulaires.")
D("admin/slot_free", "Libère la place d'un joueur absent : /function zy:admin/slot_free {name:\"Pseudo\"}.")
D("admin/slots_reset", "Oublie toutes les places puis en donne une à chaque ZyoN connecté.")
D("admin/pvp_on", "Mode PvP : les joueurs peuvent être scellés sans pacte, et piratés.")
D("admin/pvp_off", "Fin du mode PvP : le pacte redevient obligatoire.")
D("admin/contract_new", "Tire tout de suite un nouveau contrat du jour.")
D("admin/drift_start", "Fait apparaître la Dérive ici, quel que soit le nombre de ZyoN (test).")
D("admin/drift_end", "Fait disparaître la Dérive et rend les places volées.")
D("admin/print_give", "Donne une Empreinte : {name:\"Pseudo\",n:3} (n = 2 Relais … 7 Ancre).")
D("admin/print_take", "Retire une Empreinte : {name:\"Pseudo\",n:3}.")
D("admin/print_all", "Donne toutes les Empreintes à un joueur : {name:\"Pseudo\"}.")

# ======================================================================= menu, mr, sigilite, slots
D("menu/open", "Ouvre la console (fenêtre apoli:gui) : retire puis redonne le pouvoir zy:ui/open_menu, qui ouvre la "
  "fenêtre au moment où il est accordé. Astuce : « power revoke » puis « power grant » relance un pouvoir.")
D("mr/calc", "Résistance magique de l'être : additionne des points selon chaque pièce d'armure (prédicats "
  "zy:mr/*), puis décide s'il résiste au sceau (tag zy.reject) ou s'il en atténue l'effet (zy.resist).",
  "en tant que l'être visé ou scellé.")
D("sigilite/ore", "Minerai de deepslate ou bloc d'améthyste cassé par un ZyoN : 8 % de chance de Sigilite.",
  "à la position du bloc cassé, par le pouvoir zy:sigilite.")
D("sigilite/amethyst", "Grappe d'améthyste : 3 % de chance de Sigilite.")
D("sigilite/debris", "Débris antiques : une Sigilite sûre, et une deuxième une fois sur deux.")
D("sigilite/drop", "Fait apparaître un éclat de Sigilite au centre du bloc (« align xyz positioned ~0.5 ~0.5 ~0.5 »), "
  "avec particules et son.")
D("slots/claim", "Le joueur prend l'origine : il prend une place ZyoN s'il en reste, sinon il est refusé.",
  "en tant que le joueur, par le pouvoir zy:slot (apoli:action_on_callback).")
D("slots/take", "Prend une place : zy.slot = 1, compteur global #held, nom retiré de la liste des absents.")
D("slots/release", "Le joueur quitte l'origine : sa place est libérée.", "en tant que le joueur, par zy:slot.")
D("slots/deny", "Plus de place : notification, puis 3 s pour la lire.")
D("slots/deny_tick", "Après 3 s, l'origine est retirée et l'écran de choix se rouvre (origin revoke puis origin gui).")
D("slots/name", "Récupère le pseudo du joueur dans un stockage : on lui fait « lâcher » sa propre tête (table de butin "
  "zy:slots/head) dans un item_display, puis on lit le nom inscrit sur la tête. Astuce connue pour obtenir un pseudo "
  "sous forme de texte.")
D("slots/unlist", "Retire un nom de la liste zy:slots names. Macro : $(n).")

# ======================================================================= tune (réglage des jauges au régleur)
D("tune/click", "Clic droit avec l'Émetteur en main principale : jauge suivante (ENTRÉE → SORTIE → OPTION), puis sceau "
  "suivant du même porteur. Rien de visé : profil suivant.")
D("tune/up", "Molette vers le haut (accroupi) : augmente la jauge sélectionnée d'un cran (25 %).")
D("tune/down", "Molette vers le bas (accroupi) : baisse la jauge sélectionnée d'un cran.")
D("tune/in", "ENTRÉE ± un cran (0 à 4 = 0 à 100 %) sur le brouillon zy.lin.", "en tant que le porteur visé.")
D("tune/out", "SORTIE ± un cran sur le brouillon zy.lout (canal tout-ou-rien pour la Perception).",
  "en tant que le porteur visé.")
D("tune/binary", "Canal tout-ou-rien (Perception) : 0 ou 4.")
D("tune/opt", "OPTION du sceau visé, dans un sens ou dans l'autre.")
D("tune/next_seal", "Le porteur a plusieurs sceaux : passe au suivant, sur sa première jauge.")
D("tune/fixsel", "Garde la jauge sélectionnée sur une jauge que ce sceau possède vraiment.")
D("tune/bits", "Lit le masque des jauges (zy.tch) bit par bit (#b1 ENTRÉE, #b2 SORTIE, #b4 OPTION) avec % et /.")
D("tune/pack", "Range tout l'état du régleur dans un seul entier pour le HUD.")
D("tune/push", "Envoie l'état du régleur à la ressource Apoli zy:hud/tune_v, seulement s'il a changé (zy.qtune).")
D("tune/reset", "Remet les deux canaux du porteur visé à 100 % (fonction orpheline : plus appelée depuis la refonte).")

# ======================================================================= util (outils génériques)
D("util/dec", "Convertit un entier en centièmes (#v) en texte décimal dans zy:m dec.s (ex. 125 → « 1.25 »). Les "
  "scores sont entiers : pour écrire un nombre à virgule dans un NBT, on fabrique le texte avec une macro.")
D("util/dec4", "Même conversion avec 4 décimales (#v en dix-millièmes).")
D("util/dec_signed", "Comme util/dec, mais accepte les nombres négatifs.")
D("util/dec_neg", "Ajoute le signe moins devant le texte. Macro.")
M(r"util/dec4_p(\d)", "Écrit « $(w).$(f) » avec {0} zéro(s) de remplissage après la virgule. Macro.")
D("util/dec_pad", "Écrit « $(w).0$(f) » (partie décimale sur un seul chiffre). Macro.")
D("util/dec_nopad", "Écrit « $(w).$(f) ». Macro.")

# ======================================================================= type (l'effet de chaque sceau)
# --- Siphon (sceau 0)
D("type/siphon/second", "Siphon, chaque seconde : la source donne du Flux au ZyoN (selon son ENTRÉE) et le paie : "
  "Faiblesse et Lenteur pour une créature, Faim pour un joueur. Le surplus à Flux plein s'accumule (zy.ovf).",
  "en tant que et à la position de chaque source de Siphon.")
D("type/siphon/yield", "Rendement d'une source, en dixièmes de point de faim par seconde (#g) : plus pour un monstre, "
  "beaucoup plus pour un colosse, réduit par la fatigue de la source (#fat %). Partagé avec l'affichage du régleur "
  "(link/val/siphon) : une seule formule pour l'effet et l'affichage.", "en tant que la source.")
D("type/siphon/overflow", "3 Flux de surplus à faim pleine : bouclier d'Absorption (palier 5+), et clef Surcharge.")
# --- Vie (sceau 1)
D("type/life/tick", "Vie, à chaque tick : lit les PV de chaque porteur, propage les blessures, retient les nouveaux PV.")
D("type/life/read", "Blessure du porteur depuis le tick précédent (zy.dmg, en dixièmes de PV).", "en tant que le porteur.")
D("type/life/spread", "Le porteur vient d'être blessé : il envoie (débit × ENTRÉE) de la blessure, partagée entre les "
  "porteurs qui reçoivent (SORTIE > 0), et récupère ce qui a vraiment été livré. Redistribution pure : le réseau "
  "n'ajoute aucun dégât.", "en tant que et à la position du porteur blessé (tag zy.src).")
D("type/life/receive", "Un porteur reçoit sa part de la blessure, selon son efficacité et sa SORTIE.",
  "en tant que le porteur qui reçoit.")
D("type/life/safeguard", "Garde-fou : un joueur ne reçoit jamais assez pour descendre sous 2 PV.")
D("type/life/hit", "Inflige la part de blessure. Macro : « damage » prend $(s) depuis le stockage zy:m dec.")
D("type/life/heal_mark", "Rend des PV au porteur source : le montant est décomposé en bits (tags zy.hb128 … zy.hb1) "
  "parce que le pouvoir Apoli zy:lifeheal ne lit que des conditions, pas de nombre. 8 tags suffisent pour 0 à 255.")
D("type/life/heal_done", "Retire les tags de bits une fois le soin appliqué.")
D("type/life/decay", "Les dégâts accumulés (zy.acc) baissent de 20 % par seconde.")
D("type/life/release", "Rupture d'un sceau de Vie : les dégâts accumulés reviennent ×3 (×6 au palier 6).")
# --- Élan (sceau 3)
D("type/momentum/second", "Élan, chaque seconde : chaque porteur cède jusqu'à 30 % de sa vitesse (× efficacité × "
  "ENTRÉE), le ZyoN la gagne, du plus proche au plus loin, jusqu'à +30 %. À somme nulle.",
  "en tant que le ZyoN.")
D("type/momentum/take", "Part de vitesse cédée par un porteur, sans dépasser ce qu'il reste à prendre.",
  "en tant que le porteur.")
D("type/momentum/drain", "Applique au porteur le malus de vitesse (modificateur d'attribut zy:momentum_drain).")
D("type/momentum/gain", "Applique au ZyoN le bonus de vitesse (zy:momentum_gain). Les valeurs d'attribut sont "
  "décimales : util/dec4 fabrique le texte, une macro l'injecte.")
D("type/momentum/apply_drain", "Macro : ajoute le modificateur de vitesse $(s) au porteur.")
D("type/momentum/apply_gain", "Macro : ajoute le modificateur de vitesse $(s) au ZyoN.")
D("type/momentum/drift", "Toutes les demi-secondes : décide d'attirer (#dir 1) ou de repousser (#dir -1) le porteur "
  "selon son mode (attirer au-delà de 4 m, repousser sous 7 m, laisse entre 3 et 6 m).", "en tant que le porteur.")
D("type/momentum/pull", "Pousse le porteur vers le ZyoN ou à l'opposé, sans dégât ni agressivité. Créature : on "
  "pose un marqueur à 1 bloc dans la direction du ZyoN pour obtenir un vecteur, puis on écrit Motion. Joueur : "
  "Motion ne marche pas, on pose un tag lu par le pouvoir zy:momentum_drift (apoli:add_velocity).")
D("type/momentum/tag_pull", "Joueur porteur : tag d'attraction zy.mp1 … mp4 selon la force (SORTIE).")
D("type/momentum/tag_push", "Joueur porteur : tag de répulsion zy.mq1 … mq4 selon la force.")
D("type/momentum/sling", "Fronde (rupture, palier 4) : marque le porteur pour le pouvoir zy:sling, qui le projette.")
D("type/momentum/sling_done", "Fin de la fronde : retire les marques.")
# --- Altération (sceau 4)
D("type/alteration/second", "Altération, chaque seconde : chaque porteur qui ENVOIE partage ses effets réels (même "
  "ceux d'autres mods) avec chaque porteur qui REÇOIT. Copie = même niveau, durée × ENTRÉE/4 × SORTIE/4 (60 s "
  "max). La source garde son effet ; les effets à particules cachées ne sont pas repartagés (sinon boucle).",
  "en tant que le ZyoN.")
D("type/alteration/source", "Porteur qui envoie : copie sa liste d'effets (active_effects) dans le stockage zy:alt fx.",
  "en tant que le porteur source.")
D("type/alteration/each", "Parcourt la liste zy:alt fx élément par élément : prend le premier, le retire, le traite, "
  "se rappelle. C'est la façon standard d'itérer sur une liste NBT en mcfunction.")
D("type/alteration/pick", "Décide si cet effet est partagé selon sa catégorie (1 néfaste, 2 bénéfique, 3 jamais, "
  "0 inconnu = effet moddé, partagé seulement en mode TOUS) et l'option du réseau.")
D("type/alteration/cat", "Lit la catégorie de l'effet dans la table zy:alt cat (posée par load). Macro : $(id).")
D("type/alteration/give", "Porteur qui reçoit : calcule la durée (ticks × ENTRÉE/4 × SORTIE/4) et donne l'effet.",
  "en tant que le porteur qui reçoit.")
D("type/alteration/apply", "Macro : « effect give @s $(id) $(sec) $(amp) ».")
D("type/alteration/ignite", "Propage le feu au porteur (sauf être immunisé au feu, voir multi/react).")
D("type/alteration/release", "Rupture au palier 7 : les effets néfastes du porteur éclatent sur tous les êtres à "
  "moins de 4 blocs (pas toi).")
# --- Perception (sceaux 5 et 8)
D("type/perception/erase", "Effacer, chaque seconde : les monstres ignorent l'être (pouvoir zy:erased, "
  "apoli:mobs_ignore) et il est caché (apoli:invisibility) ; il ne peut plus foncer (lenteur / pas de sprint).",
  "en tant que le porteur effacé.")
D("type/perception/ghost", "Premier passage en mode effacé : accorde le pouvoir zy:erased.")
D("type/perception/clean", "Fin de l'effacement : retire le pouvoir et l'ancienne équipe zy.ghost.")
D("type/perception/reveal", "Révéler, chaque seconde : l'être brille et perd son invisibilité.")
D("type/perception/release", "Rupture d'une Perception : l'être brille 10 s et est aveuglé 2 s.")
# --- Transfusion (sceau 6, fichiers « essence » : ancien nom du sceau)
D("type/essence/second", "Transfusion, chaque seconde, à somme nulle : ce qu'un être gagne, un autre le perd. Calcule "
  "ce que tu gagnes (#ta armure, #tt attaque, #th PV max, en centièmes ; négatif si tu donnes) puis l'applique.",
  "en tant que le ZyoN.")
D("type/essence/drain", "Tu reçois : chaque porteur cède une part de sa statistique, du plus proche au plus loin, "
  "jusqu'à ton plafond (+6 armure, +2 attaque, +6 PV au palier 6).")
D("type/essence/take", "Part cédée par un porteur : statistique × efficacité × ENTRÉE/4 × débit, sans dépasser ce "
  "qu'il reste du plafond. Ce qu'il donne déjà est rajouté pour lire sa vraie valeur.", "en tant que le porteur.")
D("type/essence/support", "Transfusion posée sur toi-même : c'est toi qui DONNES. Ta réserve est partagée entre tes "
  "autres porteurs de Transfusion, du plus proche au plus loin.")
D("type/essence/give", "Un porteur reçoit de ta réserve (mode soutien).", "en tant que le porteur qui reçoit.")
D("type/essence/bset", "Pose le modificateur d'attribut de Transfusion du porteur (#new centièmes ; négatif = il "
  "donne) sur la statistique choisie (zy.xs).", "en tant que le porteur.")
M(r"type/essence/update/(arm|atk|hp)", "Bonus de Transfusion du ZyoN ({0}) : retire l'ancien modificateur d'attribut, "
  "mémorise la nouvelle valeur, puis pose le nouveau modificateur via type/essence/apply/{0} (macro). "
  "Appelée seulement quand la valeur a changé.")
M(r"type/essence/apply/(arm|atk|hp)", "Macro : pose le modificateur d'attribut de Transfusion du ZyoN ({0}). $(s) est la "
  "valeur décimale préparée par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une "
  "macro : $(s) y est remplacé par l'argument avant l'exécution.")
M(r"type/essence/apply/tx_(armor|attack|health)", "Macro : pose le modificateur de Transfusion d'un porteur "
  "({0}) avec la valeur $(s) du stockage zy:m dec.")
D("type/essence/clean", "Retire tous les modificateurs de Transfusion du ZyoN.")
D("type/essence/unbear", "Le sceau est parti : rend au porteur ce que la Transfusion et l'Élan lui avaient pris.",
  "en tant que l'ancien porteur.")
# --- Ancre (sceau 7)
D("type/anchor/release", "Rupture de l'Ancre : le porteur est rappelé devant toi, ou échange sa place avec toi "
  "(option, palier 7 et Empreinte).", "en tant que le porteur.")
D("type/anchor/self", "Ta propre Ancre brisée : tu échanges ta place avec ton autre porteur d'Ancre le plus proche.")
D("type/anchor/swap", "Échange de deux positions : un marqueur retient la première, on téléporte A sur B, puis B sur "
  "le marqueur. Méthode classique pour échanger deux entités.")


# ======================================================================= glossaire : scores
# Un score Minecraft (« objectif ») est un tableau de nombres entiers : une valeur par entité ou par nom.
# Ici, chaque objectif a une phrase. Elle est recopiée au-dessus de sa ligne « objectives add » dans load,
# dans l'en-tête des fonctions qui l'utilisent, et dans docs/GLOSSAIRE.md.
_RESTE = "inutilisé, reste d'une ancienne version (seulement remis à zéro par origin/wipe_all)."
SCORES = {
    # --- identité et propriété
    "zy.id": "identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.",
    "zy.owner": "sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.",
    "zy.uid": "numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.",
    "zy.pid": "identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.",
    "zy.death": "compteur de morts de Minecraft (critère deathCount). Passe à 1 quand le joueur meurt.",
    "zy.alive": "battement de cœur : remis à 40 par le pouvoir zy:engine, décompté chaque tick. À 0, l'origine est perdue.",
    "zy.t": "horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute.",
    "zy.sec": "compteur de ticks propre au ZyoN, pour découper son travail en demi-secondes et secondes.",
    # --- sceaux et palier
    "zy.sel": "sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.",
    "zy.last": "dernier sceau choisi, pour y revenir après un échange rapide.",
    "zy.act": "action demandée par la touche du pouvoir zy:place (1 poser, 4 accroupi = retirer…).",
    "zy.res": "Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.",
    "zy.tier": "palier actuel, de 0 à 6. Il fixe le plafond de sceaux, la portée et la puissance.",
    "zy.tierold": "palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée.",
    "zy.cap": "nombre maximal de sceaux actifs autorisé par le palier.",
    "zy.range": "portée de pose en blocs.",
    "zy.rate": "pourcentage de transfert par seconde des sceaux.",
    "zy.mul": "multiplicateur de puissance (en dixièmes : 10 = ×1).",
    "zy.blast": "puissance de l'explosion de surcharge selon le palier.",
    "zy.count": "nombre de sceaux actifs posés par ce ZyoN.",
    "zy.siphons": "nombre de sources de Siphon actives.",
    "zy.stack": "sur une entité : nombre de sceaux qu'elle porte (4 au plus).",
    "zy.layer": "sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).",
    "zy.stype": "sur un sceau : son type (même numérotation que zy.sel).",
    "zy.given": "sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder.",
    "zy.drained": "sur une source : 1 quand elle est épuisée.",
    "zy.dorm": "sur un sceau : ticks restants avant le sommeil quand il est trop loin de son ZyoN.",
    "zy.ndorm": "nombre de sceaux en sommeil, pour l'alerte du HUD.",
    "zy.integ": "sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.",
    "zy.hw": "sur un porteur : demi-largeur mesurée de sa hitbox, en centièmes de bloc (voir seal/measure).",
    "zy.rs": "sur un porteur : rayon de l'anneau calculé à partir de zy.hw.",
    "zy.off": "sur un anneau : décalage vertical déjà appliqué, pour ne le recalculer que s'il change.",
    "zy.spin": "sur un anneau : angle de rotation, avancé chaque seconde.",
    "zy.age": "sur un anneau ou un effet : âge ou durée restante en ticks.",
    "zy.leave": "demande de détachement d'un sceau par son porteur (seal/self_release).",
    # --- Flux et énergie
    "zy.food": "Flux du ZyoN : c'est sa barre de faim (foodLevel), de 0 à 20.",
    "zy.gain": "Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine.",
    "zy.cost": "Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.",
    "zy.acc": "accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.",
    "zy.crit": "1 quand le Flux est critique (6 ou moins).",
    "zy.ovf": "Flux de trop accumulé à barre pleine. À 30, le Siphon déborde (type/siphon/overflow).",
    "zy.flux10": "Flux ramené sur 10, pour la jauge du HUD.",
    "zy.hp": "sur un porteur de Vie : ses PV relevés à la seconde précédente.",
    "zy.dmg": "sur un porteur de Vie : PV perdus depuis la seconde précédente.",
    # --- Impulsion, Serment, verrou
    "zy.pulse": "Impulsion : ticks restants de l'effet en cours.",
    "zy.pulsecd": "Impulsion : ticks restants avant de pouvoir la relancer.",
    "zy.oath": "Serment : secondes restantes de l'effet en cours.",
    "zy.lock": "verrou de surcharge : ticks pendant lesquels poser un sceau est interdit.",
    "zy.over": "1 quand le ZyoN est en surcharge (plus de sceaux que son plafond).",
    "zy.esskeep": "Transfusion : ticks restants des bonus gardés après le retrait du sceau.",
    "zy.mom": "1 quand un bonus d'Élan est appliqué au ZyoN.",
    "zy.hold": "ticks pendant lesquels la touche est maintenue.",
    "zy.hold3": "zy.hold ramené à 3 crans (0, 1 à 10 ticks, 2 à 30 ticks) pour le HUD.",
    "zy.charge": "1 pendant qu'un toucher chargé est armé.",
    "zy.cmode": "mode du toucher chargé (1 normal, 2 à travers les blocs…).",
    "zy.chold": "ticks de maintien du toucher chargé.",
    "zy.rtg": "1 si le toucher à travers vise bien une cible.",
    "zy.lheal": "1 quand le pouvoir zy:lifeheal doit soigner le ZyoN (sceau de Vie).",
    "zy.sling": "1 quand le pouvoir zy:sling doit propulser le ZyoN (sceau d'Élan).",
    # --- Transfusion (anciennement Essence) et Élan
    "zy.earm": "Transfusion : bonus d'armure appliqué (en points).",
    "zy.espd": "Transfusion : bonus de vitesse appliqué.",
    "zy.eatk": "Transfusion : bonus d'attaque appliqué.",
    "zy.ehp": "Transfusion : bonus de PV max appliqué.",
    "zy.xs": "sur un porteur de Transfusion : son modificateur, en centièmes (négatif = il perd).",
    "zy.xg": "sur un porteur de Transfusion : gain en cours à reverser au ZyoN.",
    "zy.mg": "sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN.",
    "zy.mgp": "Élan : vitesse de vol plané de la seconde précédente.",
    "zy.mm": "sur un porteur d'Élan : mode choisi au régleur (0 à 2).",
    # --- réseau
    "zy.hop": "sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).",
    "zy.sig": "sur un sceau : force du signal, en pourcentage (baisse avec les sauts et la distance).",
    "zy.sigmin": "sur le ZyoN : signal le plus faible de son réseau, affiché par le HUD.",
    "zy.eff": "sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).",
    "zy.mr": "sur un porteur : résistance magique, tirée de son armure (prédicats zy:mr/*).",
    "zy.rr2": "sur un Relais : carré de sa portée, pour comparer les distances sans racine carrée.",
    "zy.sigt": "sur un sceau : ticks avant le prochain incident de signal (tirage aléatoire 90 à 150).",
    # --- canaux des sceaux, réglés au régleur (valeurs 0 à 4 = 0 à 100 %)
    "zy.i0": "Siphon : débit d'entrée (0 à 4).",
    "zy.i1": "Vie : débit d'entrée (0 à 4).",
    "zy.o1": "Vie : débit de sortie (0 à 4).",
    "zy.i3": "Élan : débit d'entrée (0 à 4).",
    "zy.o3": "Élan : débit de sortie (0 à 4).",
    "zy.i4": "Altération : débit d'entrée (0 à 4).",
    "zy.o4": "Altération : débit de sortie (0 à 4).",
    "zy.o5": "Perception : débit de sortie (0 à 4).",
    "zy.i6": "Transfusion : débit d'entrée (0 à 4).",
    "zy.lin": "brouillon du régleur : entrée du sceau affiché, avant validation.",
    "zy.lout": "brouillon du régleur : sortie du sceau affiché, avant validation.",
    # --- régleur (Émetteur tenu en main principale)
    "zy.tmode": "1 quand le ZyoN tient l'Émetteur en main principale (mode régleur).",
    "zy.tsel": "ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).",
    "zy.tin": "valeur d'entrée affichée par le régleur.",
    "zy.tout": "valeur de sortie affichée par le régleur.",
    "zy.tch": "canaux présents sur le sceau affiché, en bits (1 entrée, 2 sortie, 4 option).",
    "zy.lct": "type du sceau affiché par le régleur (même numérotation que zy.sel).",
    "zy.lcard": "carte affichée par le régleur (1 sceau, 2 options du réseau…).",
    "zy.lop": "valeur de l'option du sceau affiché.",
    "zy.lmd": "mode d'affichage du régleur.",
    "zy.lsn": "nombre de sceaux du porteur visé.",
    "zy.lsi": "rang du sceau affiché parmi ceux du porteur (1 à zy.lsn).",
    "zy.lpu": "numéro (zy.uid) du porteur visé, pour savoir si la cible a changé.",
    "zy.lpk": "lequel des sceaux du porteur visé est affiché.",
    "zy.la0": "chiffre des unités de la valeur A affichée (le HUD dessine chaque chiffre).",
    "zy.la1": "chiffre des dizaines de la valeur A affichée.",
    "zy.la2": "chiffre des centaines de la valeur A affichée.",
    "zy.lb0": "chiffre des unités de la valeur B affichée.",
    "zy.lb1": "chiffre des dizaines de la valeur B affichée.",
    "zy.lb2": "chiffre des centaines de la valeur B affichée.",
    "zy.qtune": "dernière valeur du régleur envoyée au HUD (cache).",
    "zy.mtier": "niveau de l'Émetteur tenu en main principale (0 = aucun).",
    # --- Émetteur (main secondaire = lanceur)
    "zy.use": "clics droits avec un champignon biscornu sur bâton (l'objet de base de l'Émetteur).",
    "zy.etier": "niveau de l'Émetteur tenu en main secondaire (0 = aucun, 1 à 4 = Mk I à IV).",
    "zy.epk": "paquets chargés dans l'Émetteur.",
    "zy.ecd": "ticks écoulés depuis le dernier paquet rechargé.",
    "zy.ehit": "1 quand un paquet a touché, posé par le pouvoir zy:emitter.",
    "zy.pstep": "sur un paquet en vol : pas restants avant qu'il s'éteigne.",
    "zy.qemit": "dernier état de l'Émetteur envoyé au HUD (cache).",
    # --- HUD et notifications
    "zy.msg": "notification en cours, côté HUD : numéro du message affiché.",
    "zy.note": "numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.",
    "zy.mprev": "zy.msg déjà affiché, pour ne relancer l'animation que sur une nouvelle notification.",
    "zy.nlast": "zy.note déjà affichée.",
    "zy.nage": "âge en ticks de la plaque de notification.",
    "zy.qplt": "1 quand la plaque de notification est visible.",
    "zy.qplw": "largeur de la plaque envoyée au HUD.",
    "zy.view": "1 quand le HUD est affiché (0 avec le tag zy.hudoff).",
    "zy.mode": "état central du HUD : 0 normal, 1 Impulsion, 2 Serment, 3 verrou.",
    "zy.alert": "alerte du HUD : 0 aucune, 1 sceau en sommeil, 2 sceau survolé, 3 Flux critique.",
    "zy.hov": "nombre de sceaux sous le regard du joueur.",
    "zy.ntot": "total affiché : sceaux et sources.",
    "zy.rpct": "progression vers le palier suivant, en pour mille.",
    "zy.res10": "zy.rpct ramené sur 100, pour la jauge.",
    "zy.lpct": "remplissage de la jauge de sceaux, en pour cent du plafond.",
    "zy.ppct": "remplissage de la jauge d'Impulsion ou de Serment.",
    "zy.pready": "état de l'Impulsion pour le HUD (0 en recharge, 1 prête, 2 Serment possible).",
    "zy.dial": "1 quand le cadran de sélection des sceaux est ouvert.",
    "zy.con": "1 quand la console (menu) est ouverte : la plaque de notification se cache.",
    "zy.pcur": "page de la console envoyée au HUD.",
    "zy.hpcd": "recharge de l'Impulsion vue à la seconde précédente, pour annoncer « prête ».",
    "zy.hrdy": "ticks restants de l'annonce « prête ».",
    "zy.qtr": "valeur du chrono haut-droite déjà envoyée au HUD (cache).",
    "zy.qbl": "valeur du chrono bas-gauche déjà envoyée au HUD (cache).",
    "zy.qbr": "valeur du chrono bas-droite déjà envoyée au HUD (cache).",
    "zy.qtle": "arc haut-gauche : fin déjà envoyée (le client anime l'arc seul).",
    "zy.qtlm": "arc haut-gauche : durée totale déjà envoyée.",
    "zy.qtla": "arc haut-gauche : 1 quand une animation est en cours.",
    "zy.qringe": "anneau du HUD : fin déjà envoyée.",
    "zy.qringm": "anneau du HUD : durée totale déjà envoyée.",
    "zy.qringa": "anneau du HUD : 1 quand une animation est en cours.",
    # --- augmentations (arbre)
    "zy.spgiven": "points d'augmentation déjà donnés.",
    "zy.sppend": "points d'augmentation à dépenser.",
    "zy.spreset": "1 quand l'arbre doit être remis à zéro (points rendus).",
    "zy.sync": "Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.",
    "zy.idle": "secondes sans action, pour la baisse de Sync.",
    # --- événements de sceau
    "zy.evt": "sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).",
    "zy.evp": "sur un sceau : phase de l'événement en cours.",
    "zy.evcd": "sur un sceau : ticks avant le prochain événement possible.",
    # --- pacte
    "zy.ok": "/trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).",
    "zy.req": "demande de pacte en attente : identifiant (zy.pid) du demandeur.",
    "zy.reqt": "heure (en ticks de jeu) de la demande, pour la faire expirer.",
    "zy.trust": "partenaire de confiance : identifiant du pacte.",
    "zy.mate": "zy.pid du partenaire de pacte.",
    "zy.lbo": "lien durable : zy.pid du ZyoN auquel ce joueur est lié.",
    "zy.lres": "lien durable : secondes passées près du ZyoN lié.",
    "zy.lbl": "lien durable : niveau atteint (0 à 2).",
    # --- configuration, console, admin
    "zy.cfg": "/trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).",
    "zy.mpage": "page de la console à ouvrir.",
    "zy.prof": "profil d'Émetteur choisi (1 à 3, 0 = aucun).",
    "zy.slot": "multijoueur : 1 si ce joueur occupe une place ZyoN. #held = places prises, #max = places en tout.",
    "zy.dnt": "ticks restants du message « plus de place ZyoN ».",
    "zy.dbg": "affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.",
    # --- multijoueur
    "zy.mid": "équipe : numéro de la paire de partenaires.",
    "zy.fsh": "équipe : compteur pour le partage de Flux une seconde sur deux.",
    "zy.hkp": "piratage d'un sceau ennemi : progression en ticks.",
    "zy.hku": "piratage : numéro (zy.uid) de la cible, pour repartir de zéro si elle change.",
    "zy.ct": "contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).",
    "zy.ctp": "contrat du jour : progression du joueur.",
    "zy.ctd": "contrat du jour : 1 quand il est rempli.",
    "zy.ctday": "jour du contrat suivi par ce joueur ; s'il diffère de #cday, on repart à zéro.",
    "zy.rvt": "réaction Révéler : secondes restantes de la révélation.",
    "zy.tpk": "réaction Ancre : 1 quand la position de l'entité est mémorisée.",
    "zy.tpx": "réaction Ancre : X mémorisé.",
    "zy.tpy": "réaction Ancre : Y mémorisé.",
    "zy.tpz": "réaction Ancre : Z mémorisé.",
    "zy.tpt": "réaction Ancre : ticks de protection après une téléportation détectée.",
    "zy.stol": "boss Dérive : sceaux volés par le boss à ce joueur.",
    "zy.bft": "boss Dérive : ticks de recharge entre deux attaques.",
    "zy.gld": "1 quand le joueur plane avec des élytres (FallFlying).",
    # --- progression : Empreintes
    "zy.prn": "nombre d'Empreintes obtenues.",
    "zy.hlt": "Empreinte de la Transfusion : dixièmes de PV soignés aux alliés (1000 = une trace, remis à 0 ensuite).",
    "zy.avv": "1 quand la migration des étapes d'aventure a été faite.",
    "zy.avn": "palier où le joueur a déjà été prévenu que sa Résonance est plafonnée (0 = à revérifier).",
    "zy.pwt": "palier + 1 auquel le joueur a déjà été prévenu que son signal est trop faible pour une trace (0 = jamais).",
    "zy.rlt": "Empreinte du Relais : secondes d'affilée où l'étape en cours tient (porteurs lointains, village, avant-poste).",
    "zy.mvw": "distance à la nage depuis la dernière seconde (en cm).",
    "zy.kil": "monstres tués depuis la dernière seconde (statistique mob_kills).",
    "zy.dkt": "Empreinte de la Perception : monstres tués dans le noir (étape 1), puis secondes dans une cité antique (étape 3).",
    "zy.dvn": "Empreinte de l'Ancre : 1 après une visite du Nether.",
    "zy.dve": "Empreinte de l'Ancre : 1 après une visite de l'End.",
    "zy.mvt": "Empreinte de l'Élan : secondes d'affilée à grande vitesse.",
    "zy.ept": "perle lancée : secondes avant de vérifier la distance parcourue.",
    "zy.epx": "perle lancée : X de départ.",
    "zy.epz": "perle lancée : Z de départ.",
    "zy.mva": "distance en élytres depuis la dernière seconde (en cm).",
    "zy.mvh": "distance à cheval depuis la dernière seconde (en cm).",
    "zy.mvb": "distance en bateau depuis la dernière seconde (en cm).",
    "zy.mvm": "distance en wagonnet depuis la dernière seconde (en cm).",
    "zy.mvs": "distance en sprint depuis la dernière seconde (en cm).",
    "zy.pearl": "perles de l'Ender lancées (critère minecraft.used).",
    "zy.disc": "nombre de découvertes (biomes rares et structures).",
    "zy.sdim": "usure du Siphon, en pour cent : réduit la Résonance qu'il donne.",
    "zy.sact": "1 si le Siphon a donné du Flux pendant cette seconde.",
    "zy.sst": "secondes d'affilée à siphonner.",
    "zy.sid": "secondes d'affilée sans siphonner.",
    "zy.sgs": "Résonance venue du Siphon pendant la minute.",
    "zy.rlast": "Résonance relevée à la minute précédente.",
    "zy.khl": "clef Écho vital : soin à rendre au ZyoN (127 au plus, lu par le pouvoir zy:prog/keyheal).",
    "zy.pch": "clef Surcharge : 1 quand une charge est en réserve.",
    "zy.prv": "1 quand la migration vers les Empreintes a déjà été faite.",
    "zy.trv": "remboursement de l'ancien arbre : 1 étape 1 faite, 2 terminé.",
    # --- restes
    **{o: _RESTE for o in ("zy.vy", "zy.relmul", "zy.timer", "zy.rnd", "zy.hsec", "zy.qfx", "zy.qring", "zy.qtl",
                          "zy.lco", "zy.lci", "zy.conpg", "zy.conpt", "zy.p1", "zy.p4")},
}
for _i, _n in enumerate("0 1 2 3 4 5 6 7 8".split()):
    SCORES["zy.n" + _n] = f"nombre de sceaux de type {_n} ({SCEAUX[_n]}) posés par ce ZyoN."
for _i, _n in {2: "Relais", 3: "Élan", 4: "Altération", 5: "Perception", 6: "Vie", 7: "Ancre"}.items():
    SCORES[f"zy.pr{_i}"] = f"Empreinte n° {_i} ({_n}) : 1 si obtenue. Elle débloque ce sceau."
for _i, _n in {2: "Relais", 3: "Élan", 4: "Altération", 5: "Perception", 6: "Transfusion", 7: "Ancre"}.items():
    SCORES[f"zy.pt{_i}"] = f"Empreinte n° {_i} ({_n}) : traces déjà enregistrées (3 donnent l'Empreinte)."
    SCORES[f"zy.pc{_i}"] = f"Empreinte n° {_i} ({_n}) : secondes avant qu'une nouvelle trace puisse compter."
for _i, _n in {2: "sous la couche 0", 3: "Nether", 4: "forteresse ou bastion", 5: "fort", 6: "dragon ou cité de l'End", 7: "Wither ou cité antique"}.items():
    SCORES[f"zy.av{_i}"] = f"étape d'aventure n° {_i} ({_n}) : 1 si atteinte. Elle ouvre le palier {_i}."
AUGS = ["Tampon de Flux", "Régulateur thermique", "Brouilleur", "Disjoncteur", "Antenne", "Bande passante",
        "Amplificateur", "Redondance", "Siphon haut débit", "Lien vital", "Contact à distance", "Charge persistante",
        "Impulsion rapide", "Serment stable", "Pare-feu", "clef Écho vital", "clef Champ de contention",
        "clef Surcharge"]
for _i, _n in enumerate(AUGS):
    SCORES[f"zy.a{_i}"] = f"augmentation « {_n} » : rang acheté (0 = non prise)."
OPTIONS = {"zy.p3": "option du réseau, Vie : 0 liée (partagée), 1 isolée.",
           "zy.p6": "option du réseau, Altération : 0 néfastes, 1 bénéfiques, 2 tous les effets.",
           "zy.p12": "option du réseau, portée du Relais : 0 50 %, 1 75 %, 2 100 %.",
           "zy.p15": "option du réseau, Ancre : 0 rappel, 1 échange.",
           "zy.p16": "verrou de surcharge : 1 interdit de dépasser le plafond.",
           **{f"zy.p{_k}": "ancienne option, seulement remise à sa valeur par défaut (rcon/defaults)."
              for _k in (0, 2, 5, 7, 13, 14)}}
SCORES.update(OPTIONS)
for _p in range(1, 4):
    for _k in range(9):
        SCORES[f"zy.pf{_p}{_k}"] = (f"profil d'Émetteur n° {_p}, réglage n° {_k} mémorisé "
                                    "(copié dans les canaux par multi/prof/set).")
SCORES["zy.slot"] = ("multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, "
                     "le nombre de places est réglé sur #slots dans zy.cfg.")
SCORES["zy.tier"] = "palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance."
SCORES["zy.tmp"] = ("brouillon de calcul partagé. Ses « joueurs » sont des noms factices commençant par # "
                    "(#v, #x, #r…) : invisibles dans la liste des joueurs, ils servent de variables. "
                    "Une valeur de zy.tmp ne vaut que pendant la fonction qui l'a posée.")

# ======================================================================= glossaire : constantes
# Minecraft ne sait multiplier ou diviser un score que par un AUTRE score. Pour diviser par 10, il faut donc
# un joueur factice qui vaut 10 : ce sont les constantes ci-dessous, posées une fois dans load.
CONSTANTES = {
    "#10": "constante 10 : diviser ou multiplier par 10 (dixièmes, chiffres du HUD).",
    "#100": "constante 100 : passer en pourcentage.",
    "#m1": "constante −1 : changer le signe (valeur absolue d'un écart).",
    "#k5": "constante 5 : multiplicateur des gains et modulo 5.",
    "#k4": "constante 4 : diviser par 4 (canaux de 0 à 4, bits des options).",
    "#k20": "constante 20 : modulo 20 (ticks dans une seconde).",
    "#20": "constante 20 : ticks par seconde.",
    "#60": "constante 60 : secondes par minute (contrats chronométrés).",
    "#k8": "constante 8 : modulo 8 (8 sceaux, 8 phases d'animation).",
    "#2": "constante 2 : lire un bit (division et modulo par 2).",
    "#1m": "constante 1 000 000 : garder les six derniers chiffres de l'heure du jeu.",
    "#80": "constante 80 : diviser par 80 (conversion de durée du régleur).",
}
INTRO_CONSTANTES = ("Minecraft ne multiplie et ne divise un score que par un autre score. Pour diviser par 10, "
                    "on crée donc une fois pour toutes un joueur factice `#10` qui vaut 10 dans `zy.tmp`, puis on "
                    "écrit `scoreboard players operation #x zy.tmp /= #10 zy.tmp`. Les noms qui commencent par `#` "
                    "n'apparaissent jamais dans la liste des joueurs.")

# ======================================================================= glossaire : tags d'entité
# (porté par, rôle). Un tag est une étiquette posée par « tag @s add … » et lue par « @e[tag=…] ».
TAGS = {
    "zy.z": ("joueur", "a l'origine ZyoN. C'est le filtre de base de presque toutes les boucles."),
    "zy.cur": ("joueur", "le ZyoN « en cours » entre core/begin et core/end. Les fonctions écrivent @a[tag=zy.cur,limit=1] pour le retrouver."),
    "zy.owned": ("entité", "porte au moins un sceau du ZyoN en cours (posé par core/begin, retiré par core/end)."),
    "zy.mine": ("entité", "comme zy.owned, mais seulement les sceaux actifs (pas en sommeil)."),
    "zy.tgt": ("entité", "la cible visée par le ZyoN pendant ce tick (voir aim/*)."),
    "zy.iso": ("joueur", "le ZyoN en cours a choisi la Vie isolée (option p3)."),
    "zy.m": ("entité", "porte au moins un sceau, quel que soit son propriétaire."),
    "zy.s0 … zy.s8": ("entité", "porte un sceau de ce type (0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre, 8 Révéler)."),
    "zy.dormant": ("entité", "ses sceaux dorment : trop loin de leur ZyoN, ils ne font plus rien."),
    "zy.ring": ("text_display", "un anneau visuel de sceau autour d'un porteur."),
    "zy.ringhost": ("entité", "porte des anneaux visuels."),
    "zy.ringnew": ("text_display", "anneau qui vient d'être créé, à placer."),
    "zy.dying": ("text_display", "anneau en train de disparaître (animation d'éclatement)."),
    "zy.hidden": ("text_display", "anneau caché (porteur invisible ou trop loin)."),
    "zy.linked": ("entité", "marque temporaire : l'anneau a retrouvé son porteur."),
    "zy.mountme": ("text_display", "anneau à monter sur un joueur (en attente)."),
    "zy.mounthost": ("joueur", "porteur qui doit recevoir ses anneaux en attente."),
    "zy.live": ("entité", "sceau joint au réseau pendant la propagation (network/*)."),
    "zy.self": ("entité", "le sceau en cours de traitement dans une boucle du réseau."),
    "zy.up": ("entité", "le maillon suivant vers le ZyoN, pour tracer le câble."),
    "zy.viarel": ("entité", "joint au réseau par un Relais."),
    "zy.viapkt": ("entité", "sceau posé par un paquet d'Émetteur et pas par le toucher."),
    "zy.resist": ("entité", "sa résistance magique (zy.mr) bloque l'effet ce coup-ci."),
    "zy.reject": ("entité", "sa résistance magique refuse la pose d'un sceau."),
    "zy.pkt": ("marker", "un paquet d'Émetteur en vol."),
    "zy.pcand": ("entité", "touchée par un paquet : candidate, la plus proche devient zy.ptgt."),
    "zy.ptgt": ("entité", "cible choisie par le paquet."),
    "zy.lsel": ("entité", "le porteur affiché par le régleur."),
    "zy.tun": ("entité", "porteur visible au régleur (ses sceaux appartiennent au ZyoN ou à son partenaire)."),
    "zy.tunm": ("entité", "porteur d'un sceau du partenaire d'équipe, ajouté au régleur."),
    "zy.tunx": ("entité", "porteur d'un sceau ennemi, visible au régleur en mode PvP (piratage)."),
    "zy.hkt": ("entité", "cible d'un piratage en cours."),
    "zy.arx": ("entité", "touchée par l'Altération pendant cette seconde."),
    "zy.asrc": ("entité", "source d'effets pour l'Altération."),
    "zy.lit": ("entité", "enflammée par l'Altération (pour éteindre ensuite)."),
    "zy.src": ("entité", "source du soin pendant une propagation de Vie."),
    "zy.hb1 … zy.hb128": ("entité", "bits du soin de Vie : le soin est découpé en puissances de 2 pour l'appliquer avec des effets fixes."),
    "zy.mq1 … zy.mq4": ("entité", "Élan en poussée, cran 1 à 4."),
    "zy.mp1 … zy.mp4": ("entité", "Élan en traction, cran 1 à 4."),
    "zy.glide": ("joueur", "plane en élytres (réaction d'Élan)."),
    "zy.slingme": ("joueur", "à propulser par le pouvoir zy:sling."),
    "zy.fxt": ("entité", "sceau du ZyoN en cours pendant un effet visuel."),
    "zy.ghosted": ("entité", "effacée par la Perception : invisible pour les autres."),
    "zy.holdp": ("joueur", "la touche du pouvoir est tenue."),
    "zy.conp": ("joueur", "la touche de la console vient d'être pressée."),
    "zy.hudoff": ("joueur", "a caché son HUD."),
    "zy.rcs": ("joueur", "le toucher à distance a trouvé une cible."),
    "zy.deny": ("joueur", "a choisi l'origine sans place libre : l'écran d'origine sera rouvert."),
    "zy.nm": ("item_display", "tête de joueur temporaire, pour lire le pseudo (slots/name)."),
    "zy.pactme": ("joueur", "le joueur qui répond au pacte."),
    "zy.pme": ("joueur", "le joueur en cours dans la formation des paires d'équipe."),
    "zy.mfx": ("joueur", "partenaire proche qui reçoit le partage de Flux."),
    "zy.ctm": ("joueur", "partenaire proche qui profite du contrat rempli."),
    "zy.bme": ("joueur", "vient de prêter le lien durable."),
    "zy.far": ("entité", "s'est éloignée d'un coup (réaction d'Ancre)."),
    "zy.xtp": ("entité", "vient d'être téléportée : réaction d'Ancre en cours."),
    "zy.xfire": ("entité", "résiste au feu (réaction d'Altération)."),
    "zy.revd": ("entité", "révélée (contour lumineux) pour quelques secondes."),
    "zy.dboss": ("entité", "le boss Dérive."),
    "zy.bfight": ("joueur", "participe au combat contre la Dérive."),
    "zy.stc": ("entité", "sceau que la Dérive peut voler."),
    "zy.stl": ("entité", "sceau volé par la Dérive."),
    "zy.stme": ("joueur", "victime en cours d'un vol de sceau."),
    "zy.adv": ("joueur", "ses progrès ont été préparés (adv/init)."),
    "zy.trn": ("joueur", "attend le remboursement de l'ancien arbre."),
    "zy.debug": ("joueur", "voit le tableau de debug."),
    "zy.dbg": ("entité", "entité de test créée par une commande debug/*."),
}
INTRO_GLOSSAIRE = ("Ce glossaire est généré par `tools/gen/zy_doc.py` à partir de `tools/gen/zy_doc_fr.py`. "
                   "Pour corriger une définition, modifie zy_doc_fr.py puis relance la chaîne : la même phrase est "
                   "recopiée dans `load.mcfunction` et dans l'en-tête des fonctions qui utilisent le score.\n\n"
                   "Rappel : un **score** (objectif) associe un nombre entier à chaque entité ou à chaque nom. "
                   "`dummy` veut dire que seules les commandes le modifient ; `trigger` qu'un joueur sans droits "
                   "peut le changer avec `/trigger` ; les autres critères (`deathCount`, `minecraft.used:…`, "
                   "`minecraft.custom:…`) sont comptés par le jeu lui-même.")

# ======================================================================= glossaire : stockages
STOCKAGES = {
    "zy:m": "mémoire de travail générale. `f` couleur d'un effet, `dec.s` nombre à virgule mis en texte, "
            "`ring` réglages d'anneau, `b` et `r` arguments de macros, `pact` et `boss` états du multijoueur.",
    "zy:alt": "Altération. `fx` copie la liste des effets du porteur, `e` est l'effet traité (on retire fx[0] "
              "à chaque tour : c'est la façon d'itérer sur une liste NBT), `cat` classe chaque effet "
              "(1 néfaste, 2 bénéfique, 3 ignoré : présages et effets instantanés), `a` l'effet à appliquer.",
    "zy:slots": "multijoueur. `names` liste les pseudos qui occupent une place, `e.n` le pseudo lu par l'astuce "
                "de la tête de joueur.",
}


# ======================================================================= traductions
# Commentaires d'origine (anglais, écrits par les générateurs) -> français. zy_doc.py les remplace ligne par ligne ;
# « zy_doc.py --retirer » remet l'anglais, pour que les ancres des générateurs retrouvent leur texte.
TRAD.update({
    'reward of a discovery (advancement zy:disc/...): only a ZyoN collects it, anyone else can collect it later':
        "récompense d'une découverte (avancement zy:disc/...) : seul un ZyoN la touche, un autre joueur pourra la toucher plus tard",
    '#c0..#c8 -> slot #sp':
        '#c0..#c8 -> emplacement #sp',
    '#dir: 0 outward (operator → bearer), 1 inward (bearer → operator), 2 both':
        "#dir : 0 vers l'extérieur (ZyoN → porteur), 1 vers l'intérieur (porteur → ZyoN), 2 les deux",
    '#lk: 2 = riding its bearer (fast path, no entity scan) · 1 = found by scan · 0 = bearer gone':
        "#lk : 2 = monté sur son porteur (chemin rapide, sans recherche d'entité) · 1 = trouvé par recherche · 0 = porteur disparu",
    '#lm mode, #v1 / #v2 live values for the line under the ring.':
        "#lm mode, #v1 / #v2 valeurs en direct pour la ligne sous l'anneau.",
    '#req: 0 = this seal can be chosen, 99 = locked (Siphon and Life from the start, the others need their Print)':
        '#req : 0 = ce sceau peut être choisi, 99 = verrouillé (Siphon et Vie dès le départ, les autres demandent leur Empreinte)',
    '#rw = reward of the day for this ZyoN: base + 300 per tier':
        '#rw = récompense du jour pour ce ZyoN : base + 300 par palier',
    '#sp = slot -> #c0..#c8':
        '#sp = emplacement -> #c0..#c8',
    '#ta / #tt / #th = what you gain (hundredths of armor / attack / max health; negative when you give).':
        "#ta / #tt / #th = ce que tu gagnes (centièmes d'armure / d'attaque / de PV max ; négatif quand tu donnes).",
    '#v (ten-thousandths, >= 0) -> storage zy:m dec.s':
        '#v (dix-millièmes, >= 0) -> stockage zy:m dec.s',
    '% of each wound this bearer sends into the network / % of its share it takes':
        "% de chaque blessure que ce porteur envoie dans le réseau / % de sa part qu'il prend",
    '% of its speed this bearer really gives you':
        '% de sa vitesse que ce porteur te donne vraiment',
    '/function zy:debug/gear: the four Link Emitters + 16 Sigilite shards':
        '/function zy:debug/gear : les quatre Émetteurs de lien + 16 éclats de Sigilite',
    '/trigger zy.cfg set 6':
        '/trigger zy.cfg set 6',
    '1 block / tick in two 0.5-block steps':
        '1 bloc par tick, en deux pas de 0,5 bloc',
    '2 leash: pulled beyond 6 m, pushed under 3 m (escort a villager, keep a mob at bay)':
        '2 laisse : tiré au-delà de 6 m, repoussé sous 3 m (escorter un villageois, tenir un monstre à distance)',
    '3 Flux of surplus: the Pulse recharges 10 s faster; if it is already ready, it stores a second charge':
        "3 Flux de surplus : l'Impulsion se recharge 10 s plus vite ; si elle est déjà prête, elle garde une deuxième charge",
    '3 s to read the plate, then the origin is taken back and the choice screen reopens':
        "3 s pour lire la plaque, puis l'origine est reprise et l'écran de choix se rouvre",
    '3 s, 5 s against a Firewall':
        '3 s, 5 s contre un Pare-feu',
    '3rd key held: link view (card under the crosshair, see link/aim)':
        '3e touche maintenue : vue des liens (carte sous le réticule, voir link/aim)',
    'Anchor bearers marked zy.far join the network from twice the range':
        "Les porteurs d'Ancre marqués zy.far rejoignent le réseau à deux fois la portée",
    'Echo needs an Emitter, Cascade a second free bearer':
        "L'Écho demande un Émetteur, la Cascade un deuxième porteur libre",
    'Emitter in the main hand, aimed at nothing, right-click: next profile':
        'Émetteur en main principale, visant le vide, clic droit : profil suivant',
    'HUD resource zy:hud/tune_v = mode*1e6 + gauge*1e5 + type*1e4 + IN*10 + OUT (5 = no such channel); sent on change':
        'Ressource du HUD zy:hud/tune_v = mode*1e6 + jauge*1e5 + type*1e4 + ENTRÉE*10 + SORTIE (5 = canal absent) ; envoyée quand elle change',
    'Momentum mode of this bearer: 0 pull, 1 push, 2 leash':
        "Mode d'Élan de ce porteur : 0 tirer, 1 pousser, 2 laisse",
    'ON / OFF channel (Perception)':
        'Canal MARCHE / ARRÊT (Perception)',
    'OUT 4 = about 0.35 block/tick, gone in a few ticks with ground friction: a steady drift of ~1.5 blocks per second':
        "SORTIE 4 = environ 0,35 bloc par tick, amorti en quelques ticks par le frottement du sol : une dérive régulière d'environ 1,5 bloc par seconde",
    'Perception mode of this bearer: erase -> reveal':
        'Mode de Perception de ce porteur : effacer -> révéler',
    'Perception mode of this bearer: reveal -> erase':
        'Mode de Perception de ce porteur : révéler -> effacer',
    'Perception: 0.1 Flux/s per bearer; staying erased costs 0.5 more (0.6 Flux/s)':
        'Perception : 0,1 Flux/s par porteur ; rester effacé coûte 0,5 de plus (0,6 Flux/s)',
    'Prints and progression (zy_prints.py)':
        'Empreintes et progression (zy_prints.py)',
    'Prints, discoveries, Siphon wear (zy_prints.py)':
        'Empreintes, découvertes, usure du Siphon (zy_prints.py)',
    'Pulse recharged: 1 s white flash of the outer ring + chime':
        "Impulsion rechargée : 1 s d'éclair blanc sur l'anneau extérieur + carillon",
    'Resonance from anything but the Siphon: -1 % of wear per 25':
        "Résonance venue d'autre chose que le Siphon : usure −1 % par tranche de 25",
    'Support keystone: you are healed by a third of what Life gave the ally (power zy:prog/keyheal)':
        "Clef Écho vital : tu es soigné d'un tiers de ce que la Vie a donné à l'allié (pouvoir zy:prog/keyheal)",
    'The source keeps its own effect. Effects given by other seals (hidden particles) are not shared.':
        "La source garde son propre effet. Les effets donnés par d'autres sceaux (particules cachées) ne sont pas partagés.",
    'Transfusion and Reveal: 0.2 Flux/s per bearer':
        'Transfusion et Révéler : 0,2 Flux/s par porteur',
    'Transfusion stat of this bearer: 0 armor, 1 attack, 2 max health (tier 6)':
        'Statistique de Transfusion de ce porteur : 0 armure, 1 attaque, 2 PV max (palier 6)',
    'V + primary key, or the OPTION gauge: option of the seal in sight (network overload when nothing is in sight)':
        "V + touche principale, ou la jauge OPTION : option du sceau visé (verrou de surcharge du réseau quand rien n'est visé)",
    'ZyoN multiplayer, once per second (zy_multi.py)':
        'ZyoN multijoueur, une fois par seconde (zy_multi.py)',
    "ZyoN partners = one trusts the other (zy.trust = pact id). zy.mate = partner's pact id, zy.mid = their zy.id":
        "Partenaires ZyoN = chacun fait confiance à l'autre (zy.trust = id du pacte). zy.mate = id de pacte du partenaire et zy.mid = son zy.id",
    'ZyoN · reticle timers (generated by zy_smooth.py) · every tick between core/begin and core/end':
        'ZyoN · chronos du réticule (généré par zy_smooth.py) · chaque tick entre core/begin et core/end',
    'ZyoN: 600 Resonance + 400 per seal it had stolen from you, Sync +30. Others: experience':
        "ZyoN : 600 de Résonance + 400 par sceau qu'elle t'avait volé, Sync +30. Les autres : de l'expérience",
    '[LASTING BOND] in the chat (/trigger zy.ok set -3)':
        '[LIEN DURABLE] dans le chat (/trigger zy.ok set -3)',
    'a Drift event rolled (ev/start): becomes the server boss when 2+ ZyoN are online and none is out':
        "un événement Dérive a été tiré (ev/start) : il devient le boss du serveur quand 2 ZyoN ou plus sont en ligne et qu'aucun boss n'est sorti",
    'a hostile within 24 blocks locks onto the network: next lock in 90-150 s (Jammer 240-360 s)':
        "un hostile à moins de 24 blocs s'accroche au réseau : prochain accrochage dans 90 à 150 s (Brouilleur : 240 à 360 s)",
    'a new Minecraft day: a new contract for every ZyoN':
        'un nouveau jour Minecraft : un nouveau contrat pour chaque ZyoN',
    'a new bearer in sight starts on its first seal; zy.lpk = which of its seals is shown':
        'un nouveau porteur visé commence sur son premier sceau ; zy.lpk = lequel de ses sceaux est affiché',
    'active Emitter profile (zy_multi.py)':
        "profil d'Émetteur actif (zy_multi.py)",
    'and gets back what was really delivered. Redistribution only: the network adds no damage.':
        "et récupère ce qui a vraiment été livré. Simple redistribution : le réseau n'ajoute aucun dégât.",
    'animated link pulses, every 2 ticks (visible to the operator only) · colour = seal, direction = flow, state = overload / incident / fading':
        'impulsions animées sur les liens, tous les 2 ticks (visibles du seul ZyoN) · couleur = sceau, sens = flux, état = surcharge / incident / extinction',
    'as a Life bearer that just lost HP: it sends (rate x IN) of the wound, split between the bearers that receive (OUT > 0),':
        'en tant que porteur de Vie qui vient de perdre des PV : il envoie (débit x ENTRÉE) de la blessure, répartie entre les porteurs qui reçoivent (SORTIE > 0),',
    'as a Momentum bearer with OUT > 0, every half second. Mode (per bearer, emitter OPTION): 0 pull beyond 4 m, 1 push under 7 m,':
        "en tant que porteur d'Élan avec SORTIE > 0, chaque demi-seconde. Mode (par porteur, OPTION de l'Émetteur) : 0 tirer au-delà de 4 m, 1 pousser sous 7 m,",
    'as a Siphon source, every second':
        'en tant que source de Siphon, chaque seconde',
    'as a Siphon source: #g = Flux it gives this second (tenths of a hunger point), fatigue included; #fat = fatigue %':
        "en tant que source de Siphon : #g = Flux qu'elle donne cette seconde (dixièmes de point de faim), fatigue comprise ; #fat = fatigue en %",
    'as a Siphon source: Resonance = #g x (100 - wear %) / 100':
        'en tant que source de Siphon : Résonance = #g x (100 - usure %) / 100',
    "as a ZyoN aiming at another ZyoN's bearer with the Emitter, PvP mode (link/aim)":
        "en tant que ZyoN qui vise le porteur d'un autre ZyoN avec l'Émetteur, en mode PvP (link/aim)",
    'as a ZyoN at itself, every second: watch for the Prints still missing (zy_prints.py)':
        'en tant que ZyoN, sur lui-même, chaque seconde : surveille les Empreintes qui manquent encore (zy_prints.py)',
    'as a ZyoN giving its own stats (Transfusion on yourself): +3 Resonance per bearer helped (4 max) and second':
        'en tant que ZyoN qui donne ses propres statistiques (Transfusion sur soi) : +3 de Résonance par porteur aidé (4 au plus) et par seconde',
    'as a ZyoN player (power zy:slot, origin gained or player loaded): take a place or be refused':
        'en tant que joueur ZyoN (pouvoir zy:slot, origine obtenue ou joueur chargé) : prendre une place ou être refusé',
    'as a ZyoN player, with zy.mpage set: open the console (zy:ui/open_menu opens it when granted)':
        "en tant que joueur ZyoN avec zy.mpage posé : ouvrir la console (zy:ui/open_menu l'ouvre quand elle est accordée)",
    'as a ZyoN with a charged hand that right-clicked a see-through block: the first living being behind it, 3.5 blocks':
        'en tant que ZyoN à la main chargée qui a fait un clic droit sur un bloc transparent : le premier être vivant derrière, à 3,5 blocs',
    'as a ZyoN with the Emitter in hand (link/aim): zy.tun = beings the ray may pick:':
        "en tant que ZyoN avec l'Émetteur en main (link/aim) : zy.tun = les êtres que le rayon peut choisir :",
    'as a ZyoN, every second (core tick context)':
        'en tant que ZyoN, chaque seconde (contexte de core/tick)',
    'as a ZyoN, every second (core/second: zy.cur, zy.owned / zy.mine set)':
        'en tant que ZyoN, chaque seconde (core/second : tags zy.cur et zy.owned / zy.mine posés)',
    'as a ZyoN, every second (core/second; zy_prints.py)':
        'en tant que ZyoN, chaque seconde (core/second ; zy_prints.py)',
    "as a ZyoN, every second: what other origins' powers change (zy:multi/scan flags zy.xinv / zy.xfp)":
        'en tant que ZyoN, chaque seconde : ce que changent les pouvoirs des autres origines (zy:multi/scan pose zy.xinv / zy.xfp)',
    'as a ZyoN, once: Prints from the tier you already had (no toast spam for the others)':
        "en tant que ZyoN, une seule fois : les Empreintes du palier qu'il avait déjà (sans avalanche de notifications pour les autres)",
    'as a ZyoN: the Alteration Print (zy_prints.py)':
        "en tant que ZyoN : l'Empreinte de l'Altération (zy_prints.py)",
    'as a ZyoN: the Anchor Print (zy_prints.py)':
        "en tant que ZyoN : l'Empreinte de l'Ancre (zy_prints.py)",
    'as a ZyoN: the Drift tears one random seal off your network (3 at most), -1 slot until it falls':
        "en tant que ZyoN : la Dérive arrache un sceau au hasard à ton réseau (3 au plus), −1 place tant qu'elle n'est pas vaincue",
    'as a ZyoN: the Momentum Print (zy_prints.py)':
        "en tant que ZyoN : l'Empreinte de l'Élan (zy_prints.py)",
    'as a ZyoN: the Perception Print (zy_prints.py)':
        "en tant que ZyoN : l'Empreinte de la Perception (zy_prints.py)",
    'as a ZyoN: the Relay Print (zy_prints.py)':
        "en tant que ZyoN : l'Empreinte du Relais (zy_prints.py)",
    'as a ZyoN: the Transfusion Print (zy_prints.py)':
        "en tant que ZyoN : l'Empreinte de la Transfusion (zy_prints.py)",
    'as a bearer that sends (IN > 0)':
        'en tant que porteur qui envoie (ENTRÉE > 0)',
    'as a bearer: every gauge from #c0..#c8':
        'en tant que porteur : chaque jauge depuis #c0..#c8',
    'as a bearer: its Transfusion modifier becomes #new hundredths (negative = it gives) on the stat zy.xs':
        'en tant que porteur : son modificateur de Transfusion devient #new centièmes (négatif = il donne) sur la statistique zy.xs',
    'as a being already sealed by another ZyoN (seal/place_check), zy.cur = the ZyoN who tried':
        "en tant qu'être déjà scellé par un autre ZyoN (seal/place_check) ; zy.cur = le ZyoN qui a essayé",
    'as a giving bearer: share = its stat x efficiency x IN/4 x network rate, never more than what is left of your cap':
        'en tant que porteur qui donne : part = sa statistique x efficacité x ENTRÉE/4 x débit du réseau, jamais plus que ce qui reste sous ton plafond',
    'as a lasting bearer sealed by their ZyoN (zy.cur), every second':
        'en tant que porteur durable scellé par son ZyoN (zy.cur), chaque seconde',
    'as a player losing the ZyoN origin (power zy:slot)':
        "en tant que joueur qui perd l'origine ZyoN (pouvoir zy:slot)",
    'as a player: storage zy:slots e.n = their name (player head trick)':
        'en tant que joueur : stockage zy:slots e.n = son pseudo (astuce de la tête de joueur)',
    'as a ZyoN that just did the feat of the Relay Print: one more trace (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte du Relais : une trace de plus (3 donnent l'Empreinte)",
    'the Relay feat was done below the tier of the next Print: nothing recorded (told once per tier)':
        "l'exploit du Relais a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)",
    'as a ZyoN that just did the feat of the Momentum Print: one more trace (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de l'Élan : une trace de plus (3 donnent l'Empreinte)",
    'the Momentum feat was done below the tier of the next Print: nothing recorded (told once per tier)':
        "l'exploit de l'Élan a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)",
    'as a ZyoN that just did the feat of the Alteration Print: one more trace (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de l'Altération : une trace de plus (3 donnent l'Empreinte)",
    'the Alteration feat was done below the tier of the next Print: nothing recorded (told once per tier)':
        "l'exploit de l'Altération a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)",
    'as a ZyoN that just did the feat of the Perception Print: one more trace (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de la Perception : une trace de plus (3 donnent l'Empreinte)",
    'the Perception feat was done below the tier of the next Print: nothing recorded (told once per tier)':
        "l'exploit de la Perception a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)",
    'as a ZyoN that just did the feat of the Transfusion Print: one more trace (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de la Transfusion : une trace de plus (3 donnent l'Empreinte)",
    'the Transfusion feat was done below the tier of the next Print: nothing recorded (told once per tier)':
        "l'exploit de la Transfusion a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)",
    'as a ZyoN that just did the feat of the Anchor Print: one more trace (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de l'Ancre : une trace de plus (3 donnent l'Empreinte)",
    'the Anchor feat was done below the tier of the next Print: nothing recorded (told once per tier)':
        "l'exploit de l'Ancre a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)",
    '#near = 1 when this spot is less than 300 blocks (x and z) from the last trace of the Relay Print':
        "#near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte du Relais",
    'the Relay feat again, too close to its last trace: nothing recorded (told once per trace)':
        "l'exploit du Relais refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)",
    '#near = 1 when this spot is less than 300 blocks (x and z) from the last trace of the Momentum Print':
        "#near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de l'Élan",
    'the Momentum feat again, too close to its last trace: nothing recorded (told once per trace)':
        "l'exploit de l'Élan refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)",
    '#near = 1 when this spot is less than 300 blocks (x and z) from the last trace of the Alteration Print':
        "#near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de l'Altération",
    'the Alteration feat again, too close to its last trace: nothing recorded (told once per trace)':
        "l'exploit de l'Altération refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)",
    '#near = 1 when this spot is less than 300 blocks (x and z) from the last trace of the Perception Print':
        "#near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de la Perception",
    'the Perception feat again, too close to its last trace: nothing recorded (told once per trace)':
        "l'exploit de la Perception refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)",
    '#near = 1 when this spot is less than 300 blocks (x and z) from the last trace of the Transfusion Print':
        "#near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de la Transfusion",
    'the Transfusion feat again, too close to its last trace: nothing recorded (told once per trace)':
        "l'exploit de la Transfusion refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)",
    '#near = 1 when this spot is less than 300 blocks (x and z) from the last trace of the Anchor Print':
        "#near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de l'Ancre",
    'the Anchor feat again, too close to its last trace: nothing recorded (told once per trace)':
        "l'exploit de l'Ancre refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)",
    'milestone 2 (deep): seen now?':
        "étape 2 (profondeurs) : atteinte maintenant ?",
    'milestone 3 (nether): seen now?':
        "étape 3 (Nether) : atteinte maintenant ?",
    'milestone 4 (keep): seen now?':
        "étape 4 (forteresse) : atteinte maintenant ?",
    'milestone 5 (eye): seen now?':
        "étape 5 (œil) : atteinte maintenant ?",
    'milestone 6 (void): seen now?':
        "étape 6 (vide) : atteinte maintenant ?",
    'milestone 7 (shade): seen now?':
        "étape 7 (ombre) : atteinte maintenant ?",
    'op, as yourself: every milestone of the journey (to test the high tiers)':
        "op, sur soi : toutes les étapes de l'aventure (pour tester les hauts paliers)",
    'first time the Resonance stops at this tier: a hint of the step that opens the next one':
        "première fois que la Résonance s'arrête à ce palier : une énigme sur l'étape qui ouvre le suivant",
    'as a ZyoN, every second: the milestones of the journey (sticky)':
        "en tant que ZyoN, chaque seconde : les étapes de l'aventure (acquises pour de bon)",
    'as a ZyoN, once (zy.avv): the milestones of the tier it already has, so that nobody drops a tier':
        "en tant que ZyoN, une seule fois (zy.avv) : les étapes du palier qu'il a déjà, pour que personne ne perde de palier",
    'a milestone was just reached: the cap may be lifted (prog/gate decides)':
        "une étape vient d'être atteinte : le plafond peut se lever (prog/gate décide)",
    'from core/stats, right after the tier: tier k (2..7) needs milestone zy.avk; the Resonance stops just below it':
        "depuis core/stats, juste après le palier : le palier k (2..7) demande l'étape zy.avk ; la Résonance s'arrête juste en dessous",
    'where the ZyoN stands: #wx #wz (blocks), #wd (0 overworld, 1 Nether, 2 End, 3 other); #near reset':
        "où se tient le ZyoN : #wx #wz (blocs), #wd (0 Surface, 1 Nether, 2 End, 3 autre) ; #near remis à 0",
    'the Relay feat while the network still digests the last trace (zy.pcg): nothing recorded (told once)':
        "l'exploit du Relais pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)",
    'the Momentum feat while the network still digests the last trace (zy.pcg): nothing recorded (told once)':
        "l'exploit de l'Élan pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)",
    'the Alteration feat while the network still digests the last trace (zy.pcg): nothing recorded (told once)':
        "l'exploit de l'Altération pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)",
    'the Perception feat while the network still digests the last trace (zy.pcg): nothing recorded (told once)':
        "l'exploit de la Perception pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)",
    'the Transfusion feat while the network still digests the last trace (zy.pcg): nothing recorded (told once)':
        "l'exploit de la Transfusion pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)",
    'the Anchor feat while the network still digests the last trace (zy.pcg): nothing recorded (told once)':
        "l'exploit de l'Ancre pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)",
    'as a ZyoN that just did the current stage of the Relay Print: next stage (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte du Relais : étape suivante (3 donnent l'Empreinte)",
    'as a ZyoN that just did the current stage of the Momentum Print: next stage (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de l'Élan : étape suivante (3 donnent l'Empreinte)",
    'as a ZyoN that just did the current stage of the Alteration Print: next stage (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de l'Altération : étape suivante (3 donnent l'Empreinte)",
    'as a ZyoN that just did the current stage of the Perception Print: next stage (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de la Perception : étape suivante (3 donnent l'Empreinte)",
    'as a ZyoN that just did the current stage of the Transfusion Print: next stage (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de la Transfusion : étape suivante (3 donnent l'Empreinte)",
    'as a ZyoN that just did the current stage of the Anchor Print: next stage (3 make the Print)':
        "en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de l'Ancre : étape suivante (3 donnent l'Empreinte)",
    'as a player: take the Alteration Print back (admin); seals already placed stay until they end':
        "en tant que joueur : reprendre l'Empreinte de l'Altération (admin) ; les sceaux déjà posés restent jusqu'à leur fin",
    'as a player: take the Anchor Print back (admin); seals already placed stay until they end':
        "en tant que joueur : reprendre l'Empreinte de l'Ancre (admin) ; les sceaux déjà posés restent jusqu'à leur fin",
    'as a player: take the Momentum Print back (admin); seals already placed stay until they end':
        "en tant que joueur : reprendre l'Empreinte de l'Élan (admin) ; les sceaux déjà posés restent jusqu'à leur fin",
    'as a player: take the Perception Print back (admin); seals already placed stay until they end':
        "en tant que joueur : reprendre l'Empreinte de la Perception (admin) ; les sceaux déjà posés restent jusqu'à leur fin",
    'as a player: take the Relay Print back (admin); seals already placed stay until they end':
        "en tant que joueur : reprendre l'Empreinte du Relais (admin) ; les sceaux déjà posés restent jusqu'à leur fin",
    'as a player: take the Transfusion Print back (admin); seals already placed stay until they end':
        "en tant que joueur : reprendre l'Empreinte de la Transfusion (admin) ; les sceaux déjà posés restent jusqu'à leur fin",
    'as a receiver: seconds = ticks x IN/4 x OUT/4 / 20':
        'en tant que receveur : secondes = ticks x ENTRÉE/4 x SORTIE/4 / 20',
    'as a receiving bearer (support mode): it takes up to its cap x IN/4 x efficiency from your pool':
        "en tant que porteur qui reçoit (mode soutien) : il prend jusqu'à son plafond x ENTRÉE/4 x efficacité dans ta réserve",
    'as a sealed player, every tick: a jump of 12+ blocks in one tick = teleport (any origin, pearls too)':
        'en tant que joueur scellé, chaque tick : un saut de 12 blocs ou plus en un tick = téléportation (toute origine, perles comprises)',
    'as the ZyoN, every second. Transfusion is zero-sum: what one being gains, another loses.':
        "en tant que ZyoN, chaque seconde. La Transfusion est à somme nulle : ce qu'un être gagne, un autre le perd.",
    'as the ZyoN, every second: each Momentum bearer gives up to 30 % of its speed (x efficiency x IN/4), you gain it,':
        "en tant que ZyoN, chaque seconde : chaque porteur d'Élan donne jusqu'à 30 % de sa vitesse (x efficacité x ENTRÉE/4), tu la gagnes,",
    'as the ZyoN, once per second: every bearer with IN > 0 shares the effects it really carries (any effect, modded too)':
        "en tant que ZyoN, une fois par seconde : chaque porteur avec ENTRÉE > 0 partage les effets qu'il porte vraiment (tout effet, même moddé)",
    'as the ZyoN: 3 Flux of surplus siphoned at full hunger = a shield (Absorption I from tier 5, II at tier 7, 30 s)':
        'en tant que ZyoN : 3 Flux de surplus siphonnés à faim pleine = un bouclier (Absorption I dès le palier 5, II au palier 7, 30 s)',
    'as the ZyoN: Remote Contact (augment) — the first living being within 6 blocks of the aim, through see-through blocks':
        'en tant que ZyoN : Contact à distance (augmentation) — le premier être vivant à moins de 6 blocs de la visée, à travers les blocs transparents',
    'as the ZyoN: the target player has not accepted a pact with you':
        "en tant que ZyoN : le joueur visé n'a pas accepté de pacte avec toi",
    "as the bearer in sight. In: #pk = which of its seals (player's zy.lpk). Out: #lt type, #li / #ln = seal index / count,":
        'en tant que porteur visé. Entrée : #pk = lequel de ses sceaux (zy.lpk du joueur). Sortie : #lt type, #li / #ln = rang / nombre de sceaux,',
    'as the bearer in sight: LIN +/- one notch (25 %)':
        'en tant que porteur visé : LIN +/- un cran (25 %)',
    'as the bearer in sight: LOUT +/- one notch (25 %)':
        'en tant que porteur visé : LOUT +/- un cran (25 %)',
    "as the bearer in sight: copy the channels of the seal shown (#lt) into the tuner's scratch zy.lin / zy.lout":
        'en tant que porteur visé : copie les canaux du sceau affiché (#lt) dans le brouillon du régleur zy.lin / zy.lout',
    "as the bearer in sight: write the tuner's scratch back into the seal shown (#lt)":
        'en tant que porteur visé : réécrit le brouillon du régleur dans le sceau affiché (#lt)',
    'as the last tuned bearer: the gauges of the seals it carries -> #c*':
        "en tant que dernier porteur réglé : les jauges des sceaux qu'il porte -> #c*",
    'as the player who landed the killing blow':
        'en tant que joueur qui a porté le coup fatal',
    'as the wounded bearer a Life seal just healed (#tot tenths of HP): an ally, not a monster, not the ZyoN':
        "en tant que porteur blessé qu'un sceau de Vie vient de soigner (#tot dixièmes de PV) : un allié, pas un monstre, pas le ZyoN",
    'at a ZyoN: the Drift takes shape (health 60 + 40 per ZyoN online, max 400)':
        'sur un ZyoN : la Dérive prend forme (60 PV + 40 par ZyoN en ligne, 400 au plus)',
    'beaten together only: Resistance IV unless 2+ players hit it in the last 10 s':
        "ne se bat qu'à plusieurs : Résistance IV sauf si 2 joueurs ou plus l'ont frappée dans les 10 dernières secondes",
    'both channels closed on a seal that uses them: link paused, no pulse':
        "les deux canaux fermés sur un sceau qui les utilise : lien en pause, pas d'impulsion",
    'capacity before full fatigue: 6 Flux for a calm being, 15 for a dangerous one, a colossus or a player':
        'capacité avant fatigue complète : 6 Flux pour un être calme, 15 pour un dangereux, un colosse ou un joueur',
    'category: 1 harmful, 2 beneficial (tier 5+), 3 never, 0 unknown (modded: shared in ALL mode only)':
        'catégorie : 1 néfaste, 2 bénéfique (palier 5+), 3 jamais, 0 inconnu (moddé : partagé en mode TOUS seulement)',
    'core/stats: slots stolen by the Drift':
        'core/stats : places volées par la Dérive',
    'deepslate ores & amethyst clusters broken by a ZyoN (block position context)':
        "minerais de deepslate et amas d'améthyste cassés par un ZyoN (contexte : position du bloc)",
    'erased beings cannot rush: mobs slowed, players lose sprint (power zy:erased)':
        'les êtres effacés ne peuvent pas foncer : monstres ralentis, joueurs privés de sprint (pouvoir zy:erased)',
    'erased beings share no team (a team made them allies: mobs never target allies); free the old members':
        'les êtres effacés ne partagent aucune équipe (une équipe les rendait alliés : les monstres ne visent jamais un allié) ; libérer les anciens membres',
    'erased beings: mobs ignore them (power zy:erased, apoli:mobs_ignore) and apoli:invisibility hides them':
        'êtres effacés : les monstres les ignorent (pouvoir zy:erased, apoli:mobs_ignore) et apoli:invisibility les cache',
    'every 2 s, within 48 blocks: the richer partner gives 1 Flux, the other gets 0.8':
        "toutes les 2 s, à moins de 48 blocs : le partenaire le plus riche donne 1 Flux, l'autre reçoit 0,8",
    'every tick from core/tick. Emitter in the main hand = tuner (zy.tmode 1); V held = read-only view (zy.tmode 2).':
        'chaque tick depuis core/tick. Émetteur en main principale = régleur (zy.tmode 1) ; V maintenu = vue en lecture seule (zy.tmode 2).',
    'factory doses the first time':
        "doses d'usine la première fois",
    'fatigue: yield x (100 - 3/4 of the fatigue %), so a worn-out source still gives a quarter':
        'fatigue : rendement x (100 - 3/4 de la fatigue en %), donc une source épuisée donne encore un quart',
    'feeds you; once your Flux is full the surplus is stored and turns into Absorption (core/second, tier 5+)':
        "te nourrit ; une fois ton Flux plein, le surplus est stocké et devient de l'Absorption (core/second, palier 5+)",
    'fire immunity (invulnerability power, fire-proof mob or Fire Resistance): Alteration never spreads its fire':
        "immunité au feu (pouvoir d'invulnérabilité, monstre ignifugé ou Résistance au feu) : l'Altération ne propage jamais son feu",
    'fixed since beta.3 (link modes replace them)':
        'corrigé depuis la beta.3 (les modes de lien les remplacent)',
    'gliders (elytra or flight power): Momentum leaves their flight alone':
        "planeurs (élytres ou pouvoir de vol) : l'Élan laisse leur vol tranquille",
    'invisible beings under Perception: revealed (glowing, every ZyoN sees through them)':
        'êtres invisibles sous Perception : révélés (contour lumineux, tout ZyoN voit à travers)',
    'keep the selected gauge on one this seal has (1 IN, 2 OUT, 3 OPTION)':
        'garder la jauge choisie sur une que ce sceau possède (1 ENTRÉE, 2 SORTIE, 3 OPTION)',
    'main hand = tuner: right-click picks the gauge, never throws':
        'main principale = régleur : le clic droit choisit la jauge, il ne lance jamais rien',
    'multiplayer (zy_multi.py)':
        'multijoueur (zy_multi.py)',
    "nearest first, up to +0.03 (+30 % of a player's walking speed)":
        "les plus proches d'abord, jusqu'à +0,03 (+30 % de la vitesse de marche d'un joueur)",
    'next event: 1-2 Minecraft days of active network at first, 0.5-1 day at tier 6+':
        'prochain événement : 1 à 2 jours Minecraft de réseau actif au début, 0,5 à 1 jour au palier 6+',
    'nothing in sight: network card, only the overload interlock can be set':
        'rien de visé : carte du réseau, seul le verrou de surcharge se règle',
    'nudge toward the ZyoN (#dir 1) or away (#dir -1), strength = OUT (1-4 = 25-100 %). No damage, no hurt animation, no aggro.':
        "pousse vers le ZyoN (#dir 1) ou l'éloigne (#dir -1), force = SORTIE (1 à 4 = 25 à 100 %). Sans dégât, sans animation de blessure, sans attirer l'agressivité.",
    'once per second while the Drift is out':
        'une fois par seconde tant que la Dérive est sortie',
    'op (debug): the Drift takes shape here, whatever the number of ZyoN':
        'op (debug) : la Dérive prend forme ici, quel que soit le nombre de ZyoN',
    'op only: players can be sealed without crouching (PvP servers)':
        "op seulement : les joueurs peuvent être scellés sans s'accroupir (serveurs PvP)",
    'op: /function zy:admin/print_all {name:"Steve"}':
        'op : /function zy:admin/print_all {name:"Steve"}',
    'op: /function zy:admin/print_give {name:"Steve",n:3}  (n = 2 Relay .. 7 Anchor)':
        'op : /function zy:admin/print_give {name:"Steve",n:3}  (n = 2 Relais .. 7 Ancre)',
    'op: /function zy:admin/print_take {name:"Steve",n:3}':
        'op : /function zy:admin/print_take {name:"Steve",n:3}',
    'op: /function zy:admin/slot_free {name:"Player"}  frees the place of an absent player':
        'op : /function zy:admin/slot_free {name:"Player"}  libère la place d\'un joueur absent',
    'op: /function zy:admin/slots {n:3}  (0 = no limit). Same as /scoreboard players set #slots zy.cfg <n>':
        'op : /function zy:admin/slots {n:3}  (0 = sans limite). Équivaut à /scoreboard players set #slots zy.cfg <n>',
    'op: draw a new contract of the day now':
        'op : tirer maintenant un nouveau contrat du jour',
    'op: forget every place, then give one to each ZyoN online now (even above the limit)':
        'op : oublier toutes les places, puis en donner une à chaque ZyoN en ligne (même au-delà de la limite)',
    'op: places held and their holders':
        'op : places prises et leurs titulaires',
    'op: the Drift vanishes, stolen slots come back':
        'op : la Dérive disparaît, les places volées reviennent',
    'op: the ZyoN admin commands':
        "op : les commandes d'admin ZyoN",
    'option of the seal in sight, forward (wheel up) or back (wheel down)':
        'option du sceau visé, en avant (molette vers le haut) ou en arrière (molette vers le bas)',
    'options still set by the player (V + primary key on a bearer)':
        'options encore réglées par le joueur (V + touche principale sur un porteur)',
    'other Transfusion bearers, nearest first, each up to +6 armor / +2 attack / +6 health (x its IN/4 x efficiency)':
        "autres porteurs de Transfusion, les plus proches d'abord, chacun jusqu'à +6 armure / +2 attaque / +6 PV (x son ENTRÉE/4 x efficacité)",
    "partner's bearer: its gauges yes, your own network-wide options (Life, Relay, Alteration, Anchor) no":
        'porteur du partenaire : ses jauges oui, tes options valables pour tout le réseau (Vie, Relais, Altération, Ancre) non',
    'per ZyoN player, every tick (core/tick)':
        'pour chaque joueur ZyoN, chaque tick (core/tick)',
    'permanent pact id (zy.id changes on every death, the pact must not)':
        'id de pacte permanent (zy.id change à chaque mort, le pacte ne doit pas changer)',
    'pool grows with the tier: 1 spike, 2 drift (T1), 3 intrusion (T3), 4 echo (T4), 5 cascade (T6)':
        'la réserve grandit avec le palier : 1 pic, 2 dérive (P1), 3 intrusion (P3), 4 écho (P4), 5 cascade (P6)',
    'reach in half-blocks: emitter Mk I-IV 12 / 16 / 20 / 24 blocks, view 32':
        'portée en demi-blocs : Émetteur Mk I-IV 12 / 16 / 20 / 24 blocs, vue 32',
    'read next by the power zy:sling (Apoli velocity works on players too)':
        'lu ensuite par le pouvoir zy:sling (la vélocité Apoli marche aussi sur les joueurs)',
    'right-click with the emitter in the main hand (after link/aim this tick): next gauge; after the last gauge of a seal,':
        "clic droit avec l'Émetteur en main principale (après link/aim ce tick) : jauge suivante ; après la dernière jauge d'un sceau,",
    'ring + top-left arc are client-timed (sent once); the three other arcs change once per second':
        'anneau + arc haut-gauche minutés par le client (envoyés une fois) ; les trois autres arcs changent une fois par seconde',
    'rings placed by pre-release builds still use leather_horse_armor: move them to tipped_arrow':
        "les anneaux posés par les versions d'avant la sortie utilisent encore leather_horse_armor : les passer en tipped_arrow",
    'same formula as type/siphon/second: tenths of Flux per second, then the fatigue %':
        'même formule que type/siphon/second : dixièmes de Flux par seconde, puis la fatigue en %',
    'same request again within 5 s: not repeated':
        'même demande à nouveau dans les 5 s : pas répétée',
    'sci-fi plate behind top-centre notifications (generated by zy_plate.py) · every tick':
        'plaque sci-fi derrière les notifications du haut-centre (généré par zy_plate.py) · chaque tick',
    'teleporters (seen teleporting, or teleporting mobs) and lasting bearers: Anchor reach x2 (zy.far)':
        "téléporteurs (vus en train de se téléporter, ou monstres qui se téléportent) et porteurs durables : portée de l'Ancre x2 (zy.far)",
    'tenths of HP to give back, as tags read by the power zy:lifeheal (Apoli heal works on players too)':
        'dixièmes de PV à rendre, sous forme de tags lus par le pouvoir zy:lifeheal (le soin Apoli marche aussi sur les joueurs)',
    'the Apoli power zy:emitter_hit applies the seal next (it can mount rings on players)':
        'le pouvoir Apoli zy:emitter_hit applique ensuite le sceau (il peut monter des anneaux sur les joueurs)',
    'the augment tree changed shape: refund it once (stage 1: wipe the tree, stage 2 in prog/second: give the points back)':
        "l'arbre d'augmentations a changé de forme : le rembourser une fois (étape 1 : vider l'arbre, étape 2 dans prog/second : rendre les points)",
    'the bearer in sight carries several seals: show the next one, on its first gauge':
        'le porteur visé porte plusieurs sceaux : afficher le suivant, sur sa première jauge',
    'the next seal of the same bearer (IN > OUT > OPTION > next seal...)':
        'le sceau suivant du même porteur (ENTRÉE > SORTIE > OPTION > sceau suivant...)',
    'the seal is gone: give back what Transfusion and Momentum took or gave':
        "le sceau a disparu : rendre ce que la Transfusion et l'Élan ont pris ou donné",
    'the selected seal needs its Print':
        'le sceau choisi demande son Empreinte',
    'the source pays: Weakness and Slowness for a being (stronger at full IN), Hunger for a player':
        'la source paie : Faiblesse et Lenteur pour un être (plus fortes à ENTRÉE pleine), Faim pour un joueur',
    'the stored charge fires the Pulse during its cooldown':
        "la charge en réserve déclenche l'Impulsion pendant sa recharge",
    "tier 7 shatter: the bearer's harmful effects burst onto every living being within 4 blocks (not you)":
        'éclatement au palier 7 : les effets néfastes du porteur se répandent sur chaque être vivant à moins de 4 blocs (pas toi)',
    'trigger zy.cfg 8 (with the Prints tab)':
        "trigger zy.cfg 8 (avec l'onglet des Empreintes)",
    'what it already gives is part of its real stat':
        "ce qu'il donne déjà fait partie de sa vraie statistique",
    'what really flows with this bearer: tenths of the stat; #lm 1 = it receives from you':
        'ce qui circule vraiment avec ce porteur : dixièmes de la statistique ; #lm 1 = il reçoit de toi',
    'wheel down with the emitter in the main hand':
        "molette vers le bas avec l'Émetteur en main principale",
    'wheel up with the emitter in the main hand':
        "molette vers le haut avec l'Émetteur en main principale",
    'with every bearer whose OUT > 0. Copy = same amplifier, remaining time x IN/4 x OUT/4 (max 60 s), visible particles.':
        'avec chaque porteur dont SORTIE > 0. Copie = même amplificateur, temps restant x ENTRÉE/4 x SORTIE/4 (60 s au plus), particules visibles.',
    'x mul (tenths) x yield (/400) -> tenths of a hunger point':
        'x mul (dixièmes) x rendement (/400) -> dixièmes de point de faim',
    'you are sealed with Transfusion yourself: you GIVE. Pool = your own stat x network rate x your IN/4, shared between your':
        'tu es toi-même scellé en Transfusion : tu DONNES. Réserve = ta propre statistique x débit du réseau x ton ENTRÉE/4, partagée entre tes',
    'you never go below 1 heart of max health or 1 attack':
        "tu ne descends jamais sous 1 cœur de PV max ni sous 1 d'attaque",
    'you receive: each bearer gives a share of its stat, nearest first, until your cap (+6 armor, +2 attack, +6 health from tier 6)':
        "tu reçois : chaque porteur donne une part de sa statistique, les plus proches d'abord, jusqu'à ton plafond (+6 armure, +2 attaque, +6 PV dès le palier 6)",
    'you take it when your network has room for all its seals (never a Transfusion), otherwise it is cut':
        'tu le prends quand ton réseau a de la place pour tous ses sceaux (jamais une Transfusion), sinon il est coupé',
    "your bearers, your partner's (zy.tunm, tunable) and, in PvP, the others' (zy.tunx, hackable)":
        'tes porteurs, ceux de ton partenaire (zy.tunm, réglables) et, en PvP, ceux des autres (zy.tunx, piratables)',
    'your own Anchor shattered: swap places with your nearest other Anchor bearer':
        "ta propre Ancre a éclaté : échange ta place avec ton autre porteur d'Ancre le plus proche",
})


# ======================================================================= notes pédagogiques
# chemin -> [(début exact d'une ligne de commande, explication posée juste au-dessus)]
def N(chemin, ancre, texte): NOTES.setdefault(chemin, []).append((ancre, texte))


N("tick", "scoreboard players add #t zy.t 1",
  "Horloge globale : #t avance d'un cran par tick. Le modulo 20 juste en dessous donne « une fois par seconde » "
  "sans avoir à lancer un deuxième tick.")
N("tick", "execute as @a[tag=zy.z] at @s run function zy:core/tick",
  "« as » change QUI exécute (@s devient chaque ZyoN), « at » change OÙ (la position et la rotation de ce joueur). "
  "Toute la suite peut donc écrire @s et ~ ~ ~ sans chercher le joueur.")
N("core/begin", "tag @s add zy.cur",
  "Patron du contexte : on pose des tags une fois ici, puis toutes les fonctions appelées jusqu'à core/end les lisent. "
  "C'est bien moins cher que de comparer zy.owner à zy.id dans chaque fonction.")
N("core/begin", "execute as @e[tag=zy.m] if score @s zy.owner = #o zy.tmp run tag @s add zy.owned",
  "Comparer deux scores : « if score A = B ». Ici, chaque entité scellée dont le propriétaire vaut l'identifiant du "
  "ZyoN en cours reçoit le tag zy.owned.")
N("seal/measure", "execute positioned ~0.05 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0]",
  "Astuce de mesure : @s[dx=0,dy=0,dz=0] est vrai si la hitbox de l'entité touche le bloc de 1×1×1 qui part de la "
  "position. En décalant cette position de 5 centièmes à chaque ligne, la dernière ligne vraie donne la demi-largeur "
  "de la hitbox. Les lignes sont dans l'ordre croissant : chaque ligne vraie écrase la précédente.")
N("slots/name", "execute at @s run summon minecraft:item_display",
  "Astuce de la tête de joueur : une commande ne peut pas lire un pseudo directement. On fait tomber la tête du "
  "joueur (table de butin zy:slots/head) dans un item_display temporaire, puis on lit son composant "
  "minecraft:profile, qui contient le pseudo.")
N("seal/required", "scoreboard players set #req zy.tmp 99",
  "Valeur par défaut « verrouillé » (99), puis chaque ligne déverrouille un cas (0). Écrire le cas par défaut en "
  "premier évite un « else », qui n'existe pas dans les commandes.")
N("type/alteration/each", "execute unless data storage zy:alt fx[0] run return 0",
  "Boucle sur une liste NBT : on lit le premier élément (fx[0]), on le retire, on le traite, puis la fonction "
  "s'appelle elle-même. Le « return 0 » du haut arrête la récursion quand la liste est vide.")
N("hud/chrono/s_ring_push", "execute if score @s zy.qringa matches 1 if score #tm zy.tmp = @s zy.qringm",
  "Cache : si l'animation en cours a déjà la même durée et la même fin (à un tick près), on ne renvoie rien. "
  "Le client anime l'anneau tout seul : le serveur n'envoie qu'un début, une durée et une fin.")
N("network/links", "function zy:network/spread with storage zy:m r",
  "La propagation est appelée six fois à la suite : chaque appel avance le réseau d'un saut. Six appels = six "
  "sauts au plus depuis le ZyoN, sans boucle infinie possible. « with storage » passe zy:m r en arguments de macro.")
N("load", "scoreboard objectives add zy.id dummy",
  "Tous les scores du pack sont créés ici. « objectives add » ne fait rien si le score existe déjà : relancer "
  "/reload est donc sans danger. Chaque score est expliqué par la ligne juste au-dessus.")

# ======================================================================= ménage
# Doublons français d'anciens fichiers : plus rien ne les cite. Clé = chemin sous data/, valeur = la référence
# qui, si on la retrouve ailleurs dans le pack, empêche la suppression.
FICHIERS_MORTS = {
    "zy/predicate/en_feu.json": "zy:en_feu",
    "zy/predicate/accroupi.json": "zy:accroupi",
    "zy/damage_type/lien.json": "zy:lien",
    "zy/damage_type/elan.json": "zy:elan",
    "zy/damage_type/surcharge.json": "zy:surcharge",
    "zy/tags/entity_type/aquatique.json": "zy:aquatique",
    "zy/tags/entity_type/colosse.json": "zy:colosse",
    "zy/tags/entity_type/ignifuge.json": "zy:ignifuge",
    "zy/tags/entity_type/inerte.json": "zy:inerte",
    "zy/tags/entity_type/volant.json": "zy:volant",
}

# ======================================================================= page docs/FONCTIONS.md
DOSSIERS = {
    "": "Les trois points d'entrée : `load` (au chargement), `tick` (20 fois par seconde), `global_second` (chaque seconde).",
    "admin": "Commandes réservées aux opérateurs : places ZyoN, Empreintes, contrats, boss.",
    "adv": "Progrès (advancements) : préparation et réactions aux progrès cachés qui servent de détecteurs.",
    "aim": "Visée : trouver l'être ou le bloc sous le réticule (rayons pas à pas).",
    "aug": "Augmentations : points à dépenser et application de l'arbre de compétences.",
    "cfg": "Console de réglages ouverte par /trigger zy.cfg.",
    "core": "Le cœur : boucle par ZyoN, contexte begin/end, statistiques, mort et battement de cœur.",
    "debug": "Outils de test pour les opérateurs (/function zy:debug/…).",
    "dial": "Cadran de sélection des sceaux.",
    "emitter": "L'Émetteur de lien : paquets lancés en main secondaire, recharge, niveaux Mk I à IV.",
    "ev": "Événements de sceau : Pic, Dérive, Intrusion, Écho, Cascade.",
    "fx": "Effets visuels et sonores.",
    "hud": "Affichage tête haute : calcul des valeurs, envoi aux ressources Apoli, chronos animés, plaque de notification.",
    "input": "Touches (pouvoirs Apoli de pression de touche) traduites en actions.",
    "link": "Le régleur : lecture et écriture des canaux d'un sceau visé avec l'Émetteur.",
    "menu": "Pages de la console graphique.",
    "mr": "Résistance magique d'un porteur, tirée de son armure.",
    "msg": "Messages et notifications.",
    "multi": "Multijoueur : équipes, pacte durable, piratage, contrats, boss Dérive, réactions aux autres origines.",
    "network": "Le réseau : propagation par sauts, Relais, câbles, signal, surcharge.",
    "origin": "Gain et perte de l'origine : nettoyage complet du joueur.",
    "pact": "Le pacte entre deux joueurs : demande, acceptation, refus, révocation.",
    "prog": "Progression : Empreintes, découvertes, usure du Siphon, clefs de l'arbre.",
    "rcon": "Console de réglage rapide (3e touche) et valeurs par défaut des options.",
    "ring": "Anneaux visuels autour des porteurs : création, suivi, rotation, éclatement.",
    "seal": "Les sceaux : vérifications avant la pose, pose, mesure du porteur, retrait.",
    "sigilite": "La Sigilite : éclats tirés des minerais de deepslate, monnaie des Émetteurs.",
    "slots": "Multijoueur : places ZyoN limitées par l'admin.",
    "tune": "Le régleur, côté jauges : monter, descendre, passer au sceau suivant.",
    "type": "Ce que fait chaque type de sceau, un sous-dossier par sceau.",
    "util": "Petits outils réutilisables (conversion en texte décimal, etc.).",
}

# ======================================================================= page docs/FICHIERS_JSON.md
INTRO_JSON = ("Le JSON n'accepte pas de commentaires : chaque fichier est expliqué ici. Le type indiqué est le "
              "champ `type` du fichier (pour Apoli, `apoli:…` est le genre de pouvoir). Pour lire un pouvoir, "
              "commence par `zy/origins/zyon.json`, qui liste tous les pouvoirs de l'origine, puis "
              "`zy/powers/engine.json`, le moteur qui appelle les fonctions.")
DOSSIERS_JSON = {
    "minecraft/tags/function": "Les deux tags qui branchent le pack sur le jeu : `load` appelle zy:load, `tick` appelle zy:tick.",
    "minecraft/tags/damage_type": "Ajoute les dégâts du pack aux tags de Minecraft (ignorer l'armure, le bouclier, le recul…).",
    "minecraft/tags/enchantment": "Ajoute l'enchantement Résistance magique à la table d'enchantement, au butin, aux échanges et à l'équipement des monstres.",
    "origins/origin_layers": "Ajoute l'origine ZyoN à la couche d'origine principale.",
    "zy/origins": "La fiche de l'origine : icône, impact, et la liste des pouvoirs.",
    "zy/powers": "Les pouvoirs Apoli de l'origine. Ce sont eux qui donnent la main aux fonctions.",
    "zy/powers/hud": "Le HUD : chaque fichier est une ressource Apoli (un nombre) ou un affichage. Les fonctions écrivent "
                     "dans les ressources avec `apoli:resource operation`.",
    "zy/powers/input": "Touches et molette du régleur.",
    "zy/powers/lore": "Pages d'explication affichées dans l'écran de choix d'origine.",
    "zy/powers/aug": "Points et remise à zéro de l'arbre d'augmentations.",
    "zy/powers/aug/flag": "Une marque par augmentation : présente quand le rang est acheté. Les fonctions la lisent.",
    "zy/powers/multi": "Pouvoirs du multijoueur.",
    "zy/skill_trees": "L'arbre d'augmentations : un fichier par nœud, plus `zyon.json` pour l'arbre entier.",
    "zy/advancement/zyon": "Les progrès visibles de ZyoN (paliers, Empreintes, exploits).",
    "zy/advancement/disc": "Progrès cachés qui servent de détecteurs de découverte (biomes `b_*`, structures `s_*`). "
                           "Une fonction les révoque aussitôt : c'est un patron courant pour réagir à un événement.",
    "zy/advancement/multi": "Progrès du combat contre la Dérive.",
    "zy/predicate": "Conditions réutilisables, lues par `execute if predicate`.",
    "zy/predicate/mr": "Résistance magique : un prédicat par emplacement d'armure et par niveau d'enchantement.",
    "zy/damage_type": "Types de dégâts du pack (messages de mort, réglages d'armure).",
    "zy/tags/entity_type": "Familles d'entités utilisées par les fonctions (`type=#zy:…`).",
    "zy/tags/block": "Familles de blocs : blocs que la visée traverse, sources de Sigilite.",
    "zy/tags/damage_type": "Familles de dégâts lues par les pouvoirs.",
    "zy/recipe": "Recettes des quatre Émetteurs.",
}
JSONS = {
    "minecraft/tags/function/load.json": "Appelle zy:load au chargement et à chaque /reload.",
    "minecraft/tags/function/tick.json": "Appelle zy:tick à chaque tick.",
    "origins/origin_layers/origin.json": "Ajoute zy:zyon à la couche principale (sans remplacer les autres origines).",
    "zy/origins/zyon.json": "L'origine : liste de tous les pouvoirs ZyoN. Point de départ de la lecture. Le nom est du texte coloré (et non une image en police custom) : Origins réutilise ce nom tel quel dans la liste « Random », dans /origin et dans le chat (voir zy_list.py).",
    "zy/powers/engine.json": "Le moteur : appelle les fonctions du pack et applique zy.gain / zy.cost à la faim.",
    "zy/powers/lifecycle.json": "Gain et perte de l'origine : appelle origin/wipe pour repartir propre.",
    "zy/powers/slot.json": "Multijoueur : prend une place à l'obtention de l'origine, la rend à la perte.",
    "zy/powers/place.json": "Touche principale : poser ou retirer un sceau (écrit zy.act).",
    "zy/powers/touch.json": "Main chargée : poser un sceau au toucher.",
    "zy/powers/touch_through.json": "Main chargée : toucher à travers un bloc transparent.",
    "zy/powers/pulse.json": "L'Impulsion et le Serment : durées et recharge.",
    "zy/powers/emitter.json": "Coup d'un paquet d'Émetteur : marque zy.ehit.",
    "zy/powers/swap.json": "3e touche : console de réglage rapide.",
    "zy/powers/wheel.json": "Molette : sceau suivant ou précédent.",
    "zy/powers/cycle_next.json": "Touche : sceau suivant.",
    "zy/powers/cycle_prev.json": "Touche : sceau précédent.",
    "zy/powers/menu.json": "La console graphique (apoli:gui) : pages, boutons, valeurs lues dans les scores.",
    "zy/powers/pact.json": "La fenêtre du pacte (apoli:gui).",
    "zy/powers/ui/open_menu.json": "Ouvre la console quand zy.mpage est posé.",
    "zy/powers/sling.json": "Propulsion d'Élan : vélocité Apoli quand zy.sling vaut 1.",
    "zy/powers/lifeheal.json": "Soin de Vie : lit les tags de bits zy.hb* et soigne le joueur.",
    "zy/powers/prog/keyheal.json": "Clef Écho vital : soigne le ZyoN selon zy.khl.",
    "zy/powers/momentum_drift.json": "Élan sur les joueurs : pousse ou tire selon les tags zy.mp*/zy.mq*.",
    "zy/powers/erased.json": "Être effacé par la Perception : invisible, ignoré des monstres.",
    "zy/powers/sight.json": "Fait briller les êtres effacés pour le ZyoN.",
    "zy/powers/true_sight.json": "Perception : voir à travers l'invisibilité selon zy.o5.",
    "zy/powers/shatter.json": "Éclatement : décharge immédiate d'un sceau (description affichée).",
    "zy/powers/close_range.json": "Opérateur, pas combattant : dégâts infligés réduits (affiché dans l'écran d'origine).",
    "zy/powers/void.json": "Cœur creux : la nourriture nourrit beaucoup moins (le Flux vient du Siphon).",
    "zy/powers/famine.json": "Pas de régénération naturelle.",
    "zy/powers/hollow_heal.json": "Soins reçus réduits de moitié.",
    "zy/powers/sigilite.json": "Sens de la Sigilite : seul un ZyoN tire des éclats des minerais de deepslate.",
    "zy/powers/fx/ambient.json": "Particules d'ambiance autour du ZyoN.",
    "zy/powers/hud/text.json": "Tous les textes du HUD, choisis selon les scores (fichier énorme car chaque cas est écrit en entier).",
    "zy/loot_table/slots/head.json": "Tête du joueur qui exécute : sert à lire son pseudo (slots/name).",
    "zy/enchantment/magic_resistance.json": "Résistance magique : enchantement d'armure qui protège des sceaux.",
    "zy/tags/block/see_through.json": "Blocs à travers lesquels on peut viser (vitres, feuilles…).",
    "zy/tags/block/packet_pass.json": "Blocs que les paquets d'Émetteur traversent.",
    "zy/tags/block/sigilite_sources.json": "Minerais qui donnent de la Sigilite.",
    "zy/tags/entity_type/inert.json": "Entités qu'on ne peut pas sceller (objets, projectiles, affichages…).",
    "zy/tags/entity_type/colossus.json": "Grandes créatures (capacité de Siphon plus haute).",
    "zy/tags/entity_type/hostile.json": "Monstres hostiles.",
    "zy/tags/entity_type/teleporters.json": "Créatures qui se téléportent (portée de l'Ancre doublée).",
    "zy/tags/entity_type/fireproof.json": "Créatures insensibles au feu.",
    "zy/tags/entity_type/flying.json": "Créatures volantes.",
    "zy/tags/entity_type/aquatic.json": "Créatures aquatiques.",
    "zy/predicate/sneaking.json": "Le joueur est accroupi.",
    "zy/predicate/on_fire.json": "L'entité est en feu.",
    "zy/predicate/prog_dark.json": "Le joueur est dans le noir (Empreinte de la Perception).",
}
MOTIFS_JSON = [
    (r"zy/advancement/disc/b_(.+)\.json", "Détecteur caché : entrée dans le biome {0}."),
    (r"zy/advancement/disc/s_(.+)\.json", "Détecteur caché : entrée dans la structure {0}."),
    (r"zy/advancement/disc/(.+)\.json", "Détecteur caché : {0}."),
    (r"zy/advancement/zyon/tier_(\d)\.json", "Progrès : atteindre le palier {0}."),
    (r"zy/advancement/zyon/print_(.+)\.json", "Progrès : Empreinte ({0})."),
    (r"zy/advancement/zyon/explore_(\d)\.json", "Progrès : rang d'explorateur {0}."),
    (r"zy/advancement/zyon/(.+)\.json", "Progrès visible : {0}."),
    (r"zy/advancement/multi/(.+)\.json", "Progrès du combat contre la Dérive : {0}."),
    (r"zy/predicate/mr/(.+)\.json", "Résistance magique : {0} (emplacement et niveau)."),
    (r"zy/predicate/chance_(\d+)\.json", "Tirage au hasard : {0} % de chance."),
    (r"zy/powers/aug/flag/(.+)\.json", "Marque de l'augmentation {0}."),
    (r"zy/powers/aug/(.+)\.json", "Arbre d'augmentations : {0}."),
    (r"zy/skill_trees/(.+)\.json", "Nœud de l'arbre : {0}."),
    (r"zy/powers/hud/(.+)\.json", "Ressource du HUD : {0} (nombre écrit par les fonctions, lu par l'affichage)."),
    (r"zy/powers/input/(.+)\.json", "Touche du régleur : {0}."),
    (r"zy/powers/lore/(.+)\.json", "Page d'explication dans l'écran d'origine : {0}."),
    (r"zy/powers/multi/(.+)\.json", "Pouvoir du multijoueur : {0}."),
    (r"zy/damage_type/(.+)\.json", "Type de dégâts : {0}."),
    (r"zy/tags/damage_type/(.+)\.json", "Famille de dégâts : {0}."),
    (r"zy/recipe/emitter_(\d)\.json", "Recette de l'Émetteur Mk {0}."),
    (r"minecraft/tags/damage_type/(.+)\.json", "Tag Minecraft {0} : y ajoute les dégâts du pack."),
    (r"minecraft/tags/enchantment/(.+)\.json", "Tag Minecraft {0} : y ajoute la Résistance magique."),
]

# ======================================================================= zy_fixes.py (retours de test du 08/12)
D("core/drift", "Dérive de Sync en cours (zy.drf = 1, déclenchée au hasard par core/drift_roll) : le ZyoN perd 20 de "
  "Résonance par seconde, sans jamais redescendre sous le seuil de son palier actuel (d'où une ligne par palier). "
  "Rappel au bout de 30 s. Elle s'arrête dès que la Sync remonte au-dessus de 0.")
D("core/drift_roll", "Tirage de la Dérive : une fois que la Sync est à 0 depuis au moins 60 s, un tirage toutes les "
  "20 s avec 1 chance sur 6 (en moyenne 2 min de plus). Jamais pendant les 180 s de répit (zy.dcd) qui suivent "
  "une Dérive. Remplace l'ancien compte à rebours fixe de 10 s.", "en tant que le ZyoN, par zy:core/pressure.")
D("core/pressure", "Pression du réseau, chaque seconde : la Sync baisse de 3, la Dérive peut être tirée au hasard "
  "(core/drift_roll), le Flux bas fait mal, la saturation ralentit, et les minuteurs de signature hostile et "
  "d'événement réseau avancent.")
D("hud/chrono/drift", "Arc bas-gauche : allumé en rouge pendant une Dérive de Sync (il n'y a plus de compte à rebours, "
  "la Dérive arrive au hasard).")
D("origin/cleanup", "Nettoyage complet quand l'origine est retirée ou remplacée (appelé à la fin de origin/wipe) : "
  "coupe les liens que les autres joueurs gardaient vers ce ZyoN (pacte, demande en attente, lien durable, "
  "partenaire), remet à zéro ses scores d'opérateur, retire ses modificateurs d'Élan / Transfusion et ses tags "
  "temporaires. S'il est lui-même porteur d'un autre ZyoN (tag zy.m), ses scores de porteur sont gardés.")
D("aim/dot", "Point de visée pour les caméras décalées ou inclinées (Punchy, caméra à l'épaule) : pendant la visée "
  "(main chargée ou Émetteur en main principale), toutes les 2 ticks, une petite particule visible seulement par "
  "le ZyoN montre où le rayon du serveur tombe vraiment. Désactivable : /trigger zy.cfg set 9.",
  "en tant que le ZyoN, par zy:core/tick.")
D("aim/dot_step", "Un pas de 0,5 bloc du rayon du point de visée (32 blocs au plus) : s'arrête sur le premier être "
  "ou le premier bloc plein (les blocs de #zy:see_through sont traversés) et y dessine le point.")
D("cfg/aim_dot", "Réglage /trigger zy.cfg set 9 : affiche ou masque le point de visée (zy.adot).")
D("cfg/run", "Réglages du joueur par /trigger zy.cfg set <n> : 1 HUD, 2-5 pages de la console, 4 aide, 6 contrat, "
  "7 onglet Équipe, 8 Empreintes, 9 point de visée, 20-25 profils d'Émetteur. Un trigger est le seul score qu'un "
  "joueur non-opérateur peut modifier : c'est la façon standard d'offrir des boutons dans le chat. La première "
  "ligne refuse tout joueur qui n'est pas ZyoN.")
D("emitter/tier", "Lit quel Émetteur (Mk I à IV) est en main secondaire, d'après son custom_model_data "
  "(7311 à 7314), puis en déduit portée, recharge et nombre de paquets. Sortie immédiate si aucune main ne tient "
  "de champignon sur un bâton (appelée deux fois par tick).")
D("multi/react/tp", "Joueur scellé, chaque tick : un saut de 12 blocs ou plus en un tick = téléportation (perle ou "
  "pouvoir d'origine). Compare la position avec celle du tick précédent. La position est lue une seule fois "
  "(copie dans le stockage zy:m tp) au lieu de trois lectures NBT du joueur.")
SCORES["zy.drf"] = "1 pendant une Dérive de Sync (déclenchée au hasard, voir core/drift_roll)."
SCORES["zy.dcd"] = "secondes de répit après une Dérive : aucune nouvelle Dérive avant 0 (180 s)."
SCORES["zy.dtm"] = "durée en secondes de la Dérive en cours (rappel à 30 s)."
SCORES["zy.adot"] = "point de visée : 1 = masqué, sinon affiché pendant la visée (/trigger zy.cfg set 9)."
SCORES["zy.idle"] = "secondes passées avec la Sync à 0 ; la Dérive ne peut être tirée qu'à partir de 60."
TRAD.update({
    "one roll every 20 s once Sync has been at 0 for a minute: 1 chance in 6":
        "un tirage toutes les 20 s une fois la Sync à 0 depuis une minute : 1 chance sur 6",
    "links of other players that point to this ZyoN (pact, pending request, lasting bond, partner)":
        "liens des autres joueurs qui pointent vers ce ZyoN (pacte, demande en attente, lien durable, partenaire)",
    "the operator's own scores": "les scores d'opérateur du joueur",
    "a player nobody has sealed: bearer-side scores and modifiers too":
        "un joueur que personne n'a scellé : ses scores et modificateurs de porteur aussi",
    "transient tags": "tags temporaires",
    "as the ZyoN, while aiming (charged hand or Emitter in the main hand), every 2 ticks: shows only to them":
        "en tant que le ZyoN, pendant la visée (main chargée ou Émetteur en main principale), toutes les 2 ticks : montre à lui seul",
    "where the server ray really lands. With a shoulder / tilted camera the crosshair no longer matches it.":
        "où tombe vraiment le rayon du serveur. Avec une caméra à l'épaule ou inclinée, le réticule ne correspond plus.",
})
D("type/momentum/untag", "Retire les 10 tags d'Élan (zy.mpull, zy.mpush, zy.mp1-4, zy.mq1-4) d'un joueur porteur, "
  "avant leur recalcul. Ces tags ne sont posés que sur des joueurs : une boucle sur les joueurs remplace dix "
  "parcours de toutes les entités.", "en tant que chaque joueur scellé du ZyoN, par zy:core/half.")
D("ring/follow", "Chaque tick, l'anneau suit son porteur. Chemin rapide : l'anneau CHEVAUCHE son porteur (ride), "
  "la vérification du lien, le recalage en hauteur (deux lectures NBT) et le masquage ne se font alors qu'un tick "
  "sur 5, décalé selon zy.uid pour étaler la charge. Un anneau qui grandit ou se pose, ou qui suit un joueur par "
  "téléportation (pas de ride possible), travaille à chaque tick. Si le porteur a perdu son sceau, l'anneau est retiré.")
D("type/life/read", "Lit les PV du porteur (une seule lecture par tick) : zy.dmg = PV précédents − PV actuels, "
  "puis zy.hp = PV actuels.")
D("type/life/tick", "Sceau de Vie, à chaque tick : lit les PV des porteurs et répartit les blessures de ceux qui "
  "en ont pris. Un porteur qui reçoit sa part relit ses PV dans type/life/receive, pour ne pas la renvoyer au tick suivant.")
D("type/life/tick", "Sceau de Vie, à chaque tick : lit les PV des porteurs et répartit les blessures de tous ceux qui "
  "en ont pris, y compris un ZyoN isolé (zy.iso) : isolé = sens unique, il envoie ses blessures mais n'en reçoit "
  "jamais (type/life/spread l'exclut des receveurs). Un porteur qui reçoit sa part relit ses PV dans type/life/receive.")
SCORES["zy.p3"] = "option du réseau, Vie : 0 liée (tu envoies et tu reçois), 1 isolée = sens unique (tu envoies tes blessures, tu ne reçois rien)."
D("link/opt/p3", "Option de la Vie : toi lié au partage des blessures (envoi et réception), ou isolé (envoi seul).")

# ------------------------------------------------------------------ zy_links.py
D("seal/chan", "Ouvre toutes les jauges d'un nouveau porteur à 100 % dès la pose. Lire un score absent avec « operation » le "
  "crée à 0 : sans cette ligne, l'affichage du lien fermait les jauges avant seal/wear.", "en tant que le porteur")
D("seal/keep", "Empêche un porteur de disparaître naturellement tant qu'il est scellé (tag zy.keep).", "en tant que le porteur")
D("seal/unkeep", "Rend au porteur sa disparition naturelle quand le sceau est retiré.", "en tant que le porteur")
D("util/foe", "Marque un être dangereux (tag zy.foe) : hostiles connus, puis tout être moddé qui sait attaquer et n'est pas "
  "apprivoisé. Les animaux vanilla qui se défendent sont dans #zy:calm.", "en tant que l'être à juger")
D("network/tension", "Tension de chaque lien selon la distance au ZyoN, par tiers de portée. Macro : $(t1), $(t2).")
D("network/step_len", "Longueur d'un pas de câble selon la distance : 40 pas au plus, quelle que soit la portée.")
D("type/siphon/release", "Rupture du Siphon : le ZyoN reprend une gorgée de ce que la source a déjà donné, la source s'effondre (Lenteur, Faiblesse).", "en tant que le porteur")
D("type/relay/release", "Rupture du Relais : décharge sur les hostiles à 6 blocs, et les autres liens regagnent 30 s.", "en tant que le porteur")
D("type/relay/mend", "Rend 30 s d'intégrité à un lien (120 au plus).", "en tant que le porteur")
D("type/relay/arc", "Arc électrique sur un hostile. Macro : $(d) dégâts.", "en tant que l'hostile")
D("type/momentum/release", "Rupture de l'Élan : le porteur est soulevé, puis projeté à partir du palier 4.", "en tant que le porteur")
D("type/alteration/burst", "Rupture de l'Altération : nuage toxique sur les hostiles proches, et partage des effets au palier 7.", "en tant que le porteur")
D("type/essence/release", "Rupture de la Transfusion : les bonus restent 10 s, 15 ou 20 s si le lien était tendu.", "en tant que le porteur")
D("prog/res_intro", "Présente la Résonance au joueur, une seule fois, quand elle bouge pour la première fois.")
SCORES["zy.ten"] = "sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort."
SCORES["zy.rtu"] = "1 quand la Résonance a été présentée au joueur (une seule fois)."
SCORES["zy.gv0"] = "sur une source : Flux déjà donné au moment de la pose du sceau (la rupture du Siphon ne compte que la suite)."
D("util/pos", "Copie la position d'un repère invisible posé sur un joueur, puis le retire : bien moins cher que lire le NBT du joueur, très lourd dans un gros modpack.", "en tant que le repère (marker)")
D("util/food", "Met à jour zy.food depuis le critère du jeu ; ne lit le NBT que si le critère n'a pas encore de valeur.")
D("util/foe_once", "Comme util/foe, mais une seule fois par être (tag zy.fok), pour les vérifications répétées.", "en tant que l'être à juger")
D("prog/key_intro", "Présente une seule fois la touche de la Vue du réseau, avec l'attribution réelle du joueur.")
SCORES["zy.fdc"] = "points de faim du joueur, tenus à jour par le jeu (évite de lire son NBT)."
SCORES["zy.vit"] = "cœurs du joueur en PV entiers, tenus à jour par le jeu (évite de lire son NBT)."
SCORES["zy.vik"] = "dernière valeur de zy.vit déjà traitée par le sceau de Vie."
SCORES["zy.pkm"] = "sur un joueur scellé : ZyoN dont il a déjà vu le message de pacte."
SCORES["zy.rtk"] = "1 quand la touche de la Vue du réseau a été présentée au joueur."
