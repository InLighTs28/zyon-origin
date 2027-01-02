# Les fichiers JSON de ZyoN

*Page générée par `tools/gen/zy_doc.py`. Le JSON n'accepte pas de commentaires : leurs explications sont ici.*

Le JSON n'accepte pas de commentaires : chaque fichier est expliqué ici. Le type indiqué est le champ `type` du fichier (pour Apoli, `apoli:…` est le genre de pouvoir). Pour lire un pouvoir, commence par `zy/origins/zyon.json`, qui liste tous les pouvoirs de l'origine, puis `zy/powers/engine.json`, le moteur qui appelle les fonctions.

## `minecraft/tags/damage_type/`

Ajoute les dégâts du pack aux tags de Minecraft (ignorer l'armure, le bouclier, le recul…).

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `bypasses_armor.json` |  | 0.1 Ko | Tag Minecraft bypasses_armor : y ajoute les dégâts du pack. |
| `bypasses_cooldown.json` |  | 0.1 Ko | Tag Minecraft bypasses_cooldown : y ajoute les dégâts du pack. |
| `bypasses_shield.json` |  | 0.1 Ko | Tag Minecraft bypasses_shield : y ajoute les dégâts du pack. |
| `no_knockback.json` |  | 0.1 Ko | Tag Minecraft no_knockback : y ajoute les dégâts du pack. |

## `minecraft/tags/enchantment/`

Ajoute l'enchantement Résistance magique à la table d'enchantement, au butin, aux échanges et à l'équipement des monstres.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `in_enchanting_table.json` |  | 0.1 Ko | Tag Minecraft in_enchanting_table : y ajoute la Résistance magique. |
| `non_treasure.json` |  | 0.1 Ko | Tag Minecraft non_treasure : y ajoute la Résistance magique. |
| `on_mob_spawn_equipment.json` |  | 0.1 Ko | Tag Minecraft on_mob_spawn_equipment : y ajoute la Résistance magique. |
| `on_random_loot.json` |  | 0.1 Ko | Tag Minecraft on_random_loot : y ajoute la Résistance magique. |
| `on_traded_equipment.json` |  | 0.1 Ko | Tag Minecraft on_traded_equipment : y ajoute la Résistance magique. |
| `tradeable.json` |  | 0.1 Ko | Tag Minecraft tradeable : y ajoute la Résistance magique. |

## `minecraft/tags/function/`

Les deux tags qui branchent le pack sur le jeu : `load` appelle zy:load, `tick` appelle zy:tick.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `load.json` |  | 0.0 Ko | Appelle zy:load au chargement et à chaque /reload. |
| `tick.json` |  | 0.0 Ko | Appelle zy:tick à chaque tick. |

## `origins/origin_layers/`

Ajoute l'origine ZyoN à la couche d'origine principale.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `origin.json` |  | 0.1 Ko | Ajoute zy:zyon à la couche principale (sans remplacer les autres origines). |

## `zy/advancement/disc/`

Progrès cachés qui servent de détecteurs de découverte (biomes `b_*`, structures `s_*`). Une fonction les révoque aussitôt : c'est un patron courant pour réagir à un événement.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `b_bamboo.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome bamboo. |
| `b_basalt.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome basalt. |
| `b_cherry.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome cherry. |
| `b_deep_dark.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome deep_dark. |
| `b_end_islands.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome end_islands. |
| `b_eroded.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome eroded. |
| `b_flower_forest.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome flower_forest. |
| `b_ice_spikes.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome ice_spikes. |
| `b_jagged.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome jagged. |
| `b_mangrove.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome mangrove. |
| `b_mushroom.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome mushroom. |
| `b_warped.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans le biome warped. |
| `kill_unseen.json` | `progrès` | 0.8 Ko | Détecteur caché : kill_unseen. |
| `root.json` | `progrès` | 0.1 Ko | Détecteur caché : root. |
| `s_ancient_city.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure ancient_city. |
| `s_bastion.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure bastion. |
| `s_desert_pyramid.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure desert_pyramid. |
| `s_end_city.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure end_city. |
| `s_fortress.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure fortress. |
| `s_igloo.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure igloo. |
| `s_jungle_pyramid.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure jungle_pyramid. |
| `s_mansion.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure mansion. |
| `s_monument.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure monument. |
| `s_ocean_ruin.json` | `progrès` | 0.6 Ko | Détecteur caché : entrée dans la structure ocean_ruin. |
| `s_outpost.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure outpost. |
| `s_shipwreck.json` | `progrès` | 0.6 Ko | Détecteur caché : entrée dans la structure shipwreck. |
| `s_stronghold.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure stronghold. |
| `s_swamp_hut.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure swamp_hut. |
| `s_trail_ruins.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure trail_ruins. |
| `s_trial_chambers.json` | `progrès` | 0.5 Ko | Détecteur caché : entrée dans la structure trial_chambers. |

## `zy/advancement/multi/`

Progrès du combat contre la Dérive.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `drift_hit.json` | `progrès` | 0.2 Ko | Progrès du combat contre la Dérive : drift_hit. |
| `drift_kill.json` | `progrès` | 0.2 Ko | Progrès du combat contre la Dérive : drift_kill. |

## `zy/advancement/zyon/`

Les progrès visibles de ZyoN (paliers, Empreintes, exploits).

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `anchor.json` | `progrès` | 0.5 Ko | Progrès visible : anchor. |
| `collapse.json` | `progrès` | 0.5 Ko | Progrès visible : collapse. |
| `colossus.json` | `progrès` | 0.5 Ko | Progrès visible : colossus. |
| `explore_1.json` | `progrès` | 0.5 Ko | Progrès : rang d'explorateur 1. |
| `explore_2.json` | `progrès` | 0.5 Ko | Progrès : rang d'explorateur 2. |
| `explore_3.json` | `progrès` | 0.5 Ko | Progrès : rang d'explorateur 3. |
| `first_seal.json` | `progrès` | 0.5 Ko | Progrès visible : first_seal. |
| `full_net.json` | `progrès` | 0.5 Ko | Progrès visible : full_net. |
| `oath.json` | `progrès` | 0.5 Ko | Progrès visible : oath. |
| `overload.json` | `progrès` | 0.5 Ko | Progrès visible : overload. |
| `print_alteration.json` | `progrès` | 0.5 Ko | Progrès : Empreinte (alteration). |
| `print_anchor.json` | `progrès` | 0.5 Ko | Progrès : Empreinte (anchor). |
| `print_momentum.json` | `progrès` | 0.5 Ko | Progrès : Empreinte (momentum). |
| `print_perception.json` | `progrès` | 0.5 Ko | Progrès : Empreinte (perception). |
| `print_relay.json` | `progrès` | 0.5 Ko | Progrès : Empreinte (relay). |
| `print_transfusion.json` | `progrès` | 0.6 Ko | Progrès : Empreinte (transfusion). |
| `relay.json` | `progrès` | 0.5 Ko | Progrès visible : relay. |
| `root.json` | `progrès` | 0.6 Ko | Progrès visible : root. |
| `shatter.json` | `progrès` | 0.5 Ko | Progrès visible : shatter. |
| `sigilite.json` | `progrès` | 1.0 Ko | Progrès visible : sigilite. |
| `tier_1.json` | `progrès` | 0.5 Ko | Progrès : atteindre le palier 1. |
| `tier_2.json` | `progrès` | 0.5 Ko | Progrès : atteindre le palier 2. |
| `tier_3.json` | `progrès` | 0.5 Ko | Progrès : atteindre le palier 3. |
| `tier_4.json` | `progrès` | 0.6 Ko | Progrès : atteindre le palier 4. |
| `tier_5.json` | `progrès` | 0.6 Ko | Progrès : atteindre le palier 5. |
| `tier_6.json` | `progrès` | 0.5 Ko | Progrès : atteindre le palier 6. |
| `tier_7.json` | `progrès` | 0.6 Ko | Progrès : atteindre le palier 7. |

## `zy/damage_type/`

Types de dégâts du pack (messages de mort, réglages d'armure).

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `backlash.json` |  | 0.1 Ko | Type de dégâts : backlash. |
| `link.json` |  | 0.1 Ko | Type de dégâts : link. |
| `momentum.json` |  | 0.1 Ko | Type de dégâts : momentum. |
| `overload.json` |  | 0.1 Ko | Type de dégâts : overload. |

## `zy/enchantment/`

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `magic_resistance.json` |  | 0.9 Ko | Résistance magique : enchantement d'armure qui protège des sceaux. |

## `zy/loot_table/slots/`

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `head.json` | `minecraft:chest` | 0.3 Ko | Tête du joueur qui exécute : sert à lire son pseudo (slots/name). |

## `zy/origins/`

La fiche de l'origine : icône, impact, et la liste des pouvoirs.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `zyon.json` |  | 2.5 Ko | L'origine : liste de tous les pouvoirs ZyoN. Point de départ de la lecture. Le nom est du texte coloré (et non une image en police custom) : Origins réutilise ce nom tel quel dans la liste « Random », dans /origin et dans le chat (voir zy_list.py). |

## `zy/powers/`

Les pouvoirs Apoli de l'origine. Ce sont eux qui donnent la main aux fonctions.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `close_range.json` | `apoli:multiple` | 1.2 Ko | Opérateur, pas combattant : dégâts infligés réduits (affiché dans l'écran d'origine). |
| `cycle_next.json` | `apoli:action_on_scroll_wheel` | 1.0 Ko | Touche : sceau suivant. |
| `cycle_prev.json` | `apoli:action_on_scroll_wheel` | 1.0 Ko | Touche : sceau précédent. |
| `emitter.json` | `apoli:multiple` | 7.1 Ko | Coup d'un paquet d'Émetteur : marque zy.ehit. |
| `engine.json` | `apoli:action_over_time` | 2.4 Ko | Le moteur : appelle les fonctions du pack et applique zy.gain / zy.cost à la faim. |
| `erased.json` | `apoli:multiple` | 3.5 Ko | Être effacé par la Perception : invisible, ignoré des monstres. |
| `famine.json` | `apoli:disable_regen` | 0.1 Ko | Pas de régénération naturelle. |
| `hollow_heal.json` | `apoli:modify_healing` | 0.1 Ko | Soins reçus réduits de moitié. |
| `lifecycle.json` | `apoli:action_on_callback` | 1.8 Ko | Gain et perte de l'origine : appelle origin/wipe pour repartir propre. |
| `lifeheal.json` | `apoli:action_over_time` | 2.5 Ko | Soin de Vie : lit les tags de bits zy.hb* et soigne le joueur. |
| `menu.json` | `apoli:gui` | 66.2 Ko | La console graphique (apoli:gui) : pages, boutons, valeurs lues dans les scores. |
| `momentum_drift.json` | `apoli:action_over_time` | 2.4 Ko | Élan sur les joueurs : pousse ou tire selon les tags zy.mp*/zy.mq*. |
| `pact.json` | `apoli:multiple` | 3.5 Ko | La fenêtre du pacte (apoli:gui). |
| `place.json` | `apoli:action_on_key_press` | 73.5 Ko | Touche principale : poser ou retirer un sceau (écrit zy.act). |
| `pulse.json` | `apoli:active_self` | 5.8 Ko | L'Impulsion et le Serment : durées et recharge. |
| `shatter.json` | `apoli:simple` | 1.0 Ko | Éclatement : décharge immédiate d'un sceau (description affichée). |
| `sight.json` | `apoli:entity_glow` | 0.2 Ko | Fait briller les êtres effacés pour le ZyoN. |
| `sigilite.json` | `apoli:multiple` | 2.8 Ko | Sens de la Sigilite : seul un ZyoN tire des éclats des minerais de deepslate. |
| `sling.json` | `apoli:action_over_time` | 0.6 Ko | Propulsion d'Élan : vélocité Apoli quand zy.sling vaut 1. |
| `slot.json` | `apoli:action_on_callback` | 0.4 Ko | Multijoueur : prend une place à l'obtention de l'origine, la rend à la perte. |
| `swap.json` | `apoli:action_on_key_press` | 1.9 Ko | 3e touche : console de réglage rapide. |
| `touch.json` | `apoli:action_on_entity_use` | 35.7 Ko | Main chargée : poser un sceau au toucher. |
| `touch_through.json` | `apoli:action_on_block_use` | 36.0 Ko | Main chargée : toucher à travers un bloc transparent. |
| `true_sight.json` | `apoli:see_invisible` | 0.5 Ko | Perception : voir à travers l'invisibilité selon zy.o5. |
| `void.json` | `apoli:modify_food` | 1.4 Ko | Cœur creux : la nourriture nourrit beaucoup moins (le Flux vient du Siphon). |
| `wheel.json` | `apoli:action_on_key_press` | 1.3 Ko | Molette : sceau suivant ou précédent. |

## `zy/powers/aug/`

Points et remise à zéro de l'arbre d'augmentations.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `flux_buffer.json` | `apoli:modify_food` | 0.1 Ko | Arbre d'augmentations : flux_buffer. |
| `points.json` | `apoli:action_over_time` | 0.6 Ko | Arbre d'augmentations : points. |
| `reset.json` | `apoli:action_over_time` | 0.7 Ko | Arbre d'augmentations : reset. |

## `zy/powers/aug/flag/`

Une marque par augmentation : présente quand le rang est acheté. Les fonctions la lisent.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `amplifier.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation amplifier. |
| `antenna.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation antenna. |
| `bandwidth.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation bandwidth. |
| `breaker.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation breaker. |
| `firewall.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation firewall. |
| `flux_buffer.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation flux_buffer. |
| `hiflow.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation hiflow. |
| `jammer.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation jammer. |
| `key_control.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation key_control. |
| `key_siphon.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation key_siphon. |
| `key_support.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation key_support. |
| `persist.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation persist. |
| `quickpulse.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation quickpulse. |
| `redundancy.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation redundancy. |
| `remote.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation remote. |
| `stableoath.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation stableoath. |
| `thermal.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation thermal. |
| `vital.json` | `apoli:action_on_callback` | 0.5 Ko | Marque de l'augmentation vital. |

## `zy/powers/fx/`

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `ambient.json` | `apoli:action_over_time` | 11.2 Ko | Particules d'ambiance autour du ZyoN. |

## `zy/powers/hud/`

Le HUD : chaque fichier est une ressource Apoli (un nombre) ou un affichage. Les fonctions écrivent dans les ressources avec `apoli:resource operation`.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `alert.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : alert (nombre écrit par les fonctions, lu par l'affichage). |
| `alerts.json` | `apoli:overlay` | 24.8 Ko | Ressource du HUD : alerts (nombre écrit par les fonctions, lu par l'affichage). |
| `cap.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : cap (nombre écrit par les fonctions, lu par l'affichage). |
| `charge.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : charge (nombre écrit par les fonctions, lu par l'affichage). |
| `chrono.json` | `apoli:multiple` | 24.8 Ko | Ressource du HUD : chrono (nombre écrit par les fonctions, lu par l'affichage). |
| `cons.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : cons (nombre écrit par les fonctions, lu par l'affichage). |
| `dial.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : dial (nombre écrit par les fonctions, lu par l'affichage). |
| `flux.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : flux (nombre écrit par les fonctions, lu par l'affichage). |
| `frame.json` | `apoli:overlay` | 93.8 Ko | Ressource du HUD : frame (nombre écrit par les fonctions, lu par l'affichage). |
| `hold.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : hold (nombre écrit par les fonctions, lu par l'affichage). |
| `mode.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : mode (nombre écrit par les fonctions, lu par l'affichage). |
| `p2.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : p2 (nombre écrit par les fonctions, lu par l'affichage). |
| `p3.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : p3 (nombre écrit par les fonctions, lu par l'affichage). |
| `p4.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : p4 (nombre écrit par les fonctions, lu par l'affichage). |
| `p5.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : p5 (nombre écrit par les fonctions, lu par l'affichage). |
| `p6.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : p6 (nombre écrit par les fonctions, lu par l'affichage). |
| `p7.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : p7 (nombre écrit par les fonctions, lu par l'affichage). |
| `pcur.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : pcur (nombre écrit par les fonctions, lu par l'affichage). |
| `plate.json` | `apoli:multiple` | 15.6 Ko | Ressource du HUD : plate (nombre écrit par les fonctions, lu par l'affichage). |
| `pready.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : pready (nombre écrit par les fonctions, lu par l'affichage). |
| `res.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : res (nombre écrit par les fonctions, lu par l'affichage). |
| `sel.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : sel (nombre écrit par les fonctions, lu par l'affichage). |
| `siph.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : siph (nombre écrit par les fonctions, lu par l'affichage). |
| `sync.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : sync (nombre écrit par les fonctions, lu par l'affichage). |
| `text.json` | `apoli:action_over_time` | 613.6 Ko | Tous les textes du HUD, choisis selon les scores (fichier énorme car chaque cas est écrit en entier). |
| `tier.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : tier (nombre écrit par les fonctions, lu par l'affichage). |
| `tune.json` | `apoli:multiple` | 17.9 Ko | Ressource du HUD : tune (nombre écrit par les fonctions, lu par l'affichage). |
| `used.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : used (nombre écrit par les fonctions, lu par l'affichage). |
| `view.json` | `apoli:resource` | 0.1 Ko | Ressource du HUD : view (nombre écrit par les fonctions, lu par l'affichage). |

## `zy/powers/input/`

Touches et molette du régleur.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `dial_left.json` | `apoli:action_on_mouse_movement` | 0.6 Ko | Touche du régleur : dial_left. |
| `dial_right.json` | `apoli:action_on_mouse_movement` | 0.6 Ko | Touche du régleur : dial_right. |
| `freeze.json` | `apoli:modify_cursor_speed` | 0.4 Ko | Touche du régleur : freeze. |
| `tune_down.json` | `apoli:action_on_scroll_wheel` | 1.0 Ko | Touche du régleur : tune_down. |
| `tune_up.json` | `apoli:action_on_scroll_wheel` | 1.0 Ko | Touche du régleur : tune_up. |

## `zy/powers/lore/`

Pages d'explication affichées dans l'écran de choix d'origine.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `dossier.json` | `apoli:simple` | 0.9 Ko | Page d'explication dans l'écran d'origine : dossier. |
| `forge.json` | `apoli:simple` | 7.8 Ko | Page d'explication dans l'écran d'origine : forge. |
| `hud.json` | `apoli:simple` | 6.6 Ko | Page d'explication dans l'écran d'origine : hud. |
| `network.json` | `apoli:simple` | 2.5 Ko | Page d'explication dans l'écran d'origine : network. |
| `resonance.json` | `apoli:simple` | 2.0 Ko | Page d'explication dans l'écran d'origine : resonance. |
| `seals.json` | `apoli:simple` | 1.5 Ko | Page d'explication dans l'écran d'origine : seals. |
| `sync.json` | `apoli:simple` | 1.5 Ko | Page d'explication dans l'écran d'origine : sync. |

## `zy/powers/multi/`

Pouvoirs du multijoueur.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `glide.json` | `apoli:action_over_time` | 1.2 Ko | Pouvoir du multijoueur : glide. |
| `scan.json` | `apoli:action_over_time` | 1.2 Ko | Pouvoir du multijoueur : scan. |
| `see.json` | `apoli:see_invisible` | 0.2 Ko | Pouvoir du multijoueur : see. |

## `zy/powers/prog/`

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `keyheal.json` | `apoli:action_over_time` | 4.0 Ko | Clef Écho vital : soigne le ZyoN selon zy.khl. |

## `zy/powers/ui/`

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `open_menu.json` | `apoli:action_on_callback` | 0.1 Ko | Ouvre la console quand zy.mpage est posé. |

## `zy/predicate/`

Conditions réutilisables, lues par `execute if predicate`.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `airborne.json` |  | 0.1 Ko | *à décrire* |
| `chance_3.json` |  | 0.1 Ko | Tirage au hasard : 3 % de chance. |
| `chance_50.json` |  | 0.1 Ko | Tirage au hasard : 50 % de chance. |
| `chance_8.json` |  | 0.1 Ko | Tirage au hasard : 8 % de chance. |
| `flying.json` |  | 0.1 Ko | *à décrire* |
| `fx_dolphins_grace.json` |  | 0.1 Ko | *à décrire* |
| `fx_fire_resistance.json` |  | 0.1 Ko | *à décrire* |
| `fx_hero_of_the_village.json` |  | 0.2 Ko | *à décrire* |
| `on_fire.json` |  | 0.1 Ko | L'entité est en feu. |
| `prog_city.json` |  | 0.1 Ko | *à décrire* |
| `prog_dark.json` |  | 0.1 Ko | Le joueur est dans le noir (Empreinte de la Perception). |
| `prog_keep.json` |  | 0.5 Ko | *à décrire* |
| `prog_village.json` |  | 0.1 Ko | *à décrire* |
| `sneaking.json` |  | 0.1 Ko | Le joueur est accroupi. |

## `zy/predicate/mr/`

Résistance magique : un prédicat par emplacement d'armure et par niveau d'enchantement.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `chest_1.json` |  | 0.4 Ko | Résistance magique : chest_1 (emplacement et niveau). |
| `chest_2.json` |  | 0.4 Ko | Résistance magique : chest_2 (emplacement et niveau). |
| `chest_3.json` |  | 0.4 Ko | Résistance magique : chest_3 (emplacement et niveau). |
| `chest_4.json` |  | 0.4 Ko | Résistance magique : chest_4 (emplacement et niveau). |
| `feet_1.json` |  | 0.4 Ko | Résistance magique : feet_1 (emplacement et niveau). |
| `feet_2.json` |  | 0.4 Ko | Résistance magique : feet_2 (emplacement et niveau). |
| `feet_3.json` |  | 0.4 Ko | Résistance magique : feet_3 (emplacement et niveau). |
| `feet_4.json` |  | 0.4 Ko | Résistance magique : feet_4 (emplacement et niveau). |
| `head_1.json` |  | 0.4 Ko | Résistance magique : head_1 (emplacement et niveau). |
| `head_2.json` |  | 0.4 Ko | Résistance magique : head_2 (emplacement et niveau). |
| `head_3.json` |  | 0.4 Ko | Résistance magique : head_3 (emplacement et niveau). |
| `head_4.json` |  | 0.4 Ko | Résistance magique : head_4 (emplacement et niveau). |
| `legs_1.json` |  | 0.4 Ko | Résistance magique : legs_1 (emplacement et niveau). |
| `legs_2.json` |  | 0.4 Ko | Résistance magique : legs_2 (emplacement et niveau). |
| `legs_3.json` |  | 0.4 Ko | Résistance magique : legs_3 (emplacement et niveau). |
| `legs_4.json` |  | 0.4 Ko | Résistance magique : legs_4 (emplacement et niveau). |

## `zy/recipe/`

Recettes des quatre Émetteurs.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `emitter_1.json` | `minecraft:crafting_shaped` | 1.3 Ko | Recette de l'Émetteur Mk 1. |
| `emitter_2.json` | `minecraft:smithing_transform` | 1.1 Ko | Recette de l'Émetteur Mk 2. |
| `emitter_3.json` | `minecraft:smithing_transform` | 1.1 Ko | Recette de l'Émetteur Mk 3. |
| `emitter_4.json` | `minecraft:smithing_transform` | 1.1 Ko | Recette de l'Émetteur Mk 4. |

## `zy/skill_trees/`

L'arbre d'augmentations : un fichier par nœud, plus `zyon.json` pour l'arbre entier.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `amplifier.json` |  | 0.5 Ko | Nœud de l'arbre : amplifier. |
| `antenna.json` |  | 0.4 Ko | Nœud de l'arbre : antenna. |
| `bandwidth.json` |  | 0.5 Ko | Nœud de l'arbre : bandwidth. |
| `breaker.json` |  | 0.5 Ko | Nœud de l'arbre : breaker. |
| `firewall.json` |  | 0.5 Ko | Nœud de l'arbre : firewall. |
| `flux_buffer.json` |  | 0.5 Ko | Nœud de l'arbre : flux_buffer. |
| `hiflow.json` |  | 0.5 Ko | Nœud de l'arbre : hiflow. |
| `jammer.json` |  | 0.5 Ko | Nœud de l'arbre : jammer. |
| `key_control.json` |  | 0.6 Ko | Nœud de l'arbre : key_control. |
| `key_siphon.json` |  | 0.6 Ko | Nœud de l'arbre : key_siphon. |
| `key_support.json` |  | 0.6 Ko | Nœud de l'arbre : key_support. |
| `persist.json` |  | 0.5 Ko | Nœud de l'arbre : persist. |
| `quickpulse.json` |  | 0.5 Ko | Nœud de l'arbre : quickpulse. |
| `redundancy.json` |  | 0.5 Ko | Nœud de l'arbre : redundancy. |
| `remote.json` |  | 0.5 Ko | Nœud de l'arbre : remote. |
| `stableoath.json` |  | 0.6 Ko | Nœud de l'arbre : stableoath. |
| `thermal.json` |  | 0.5 Ko | Nœud de l'arbre : thermal. |
| `vital.json` |  | 0.4 Ko | Nœud de l'arbre : vital. |
| `zyon.json` |  | 0.7 Ko | Nœud de l'arbre : zyon. |

## `zy/tags/block/`

Familles de blocs : blocs que la visée traverse, sources de Sigilite.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `packet_pass.json` |  | 0.3 Ko | Blocs que les paquets d'Émetteur traversent. |
| `see_through.json` |  | 3.3 Ko | Blocs à travers lesquels on peut viser (vitres, feuilles…). |
| `sigilite_sources.json` |  | 0.4 Ko | Minerais qui donnent de la Sigilite. |

## `zy/tags/damage_type/`

Familles de dégâts lues par les pouvoirs.

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `ranged_or_spell.json` |  | 0.2 Ko | Famille de dégâts : ranged_or_spell. |
| `redistributed.json` |  | 0.0 Ko | Famille de dégâts : redistributed. |
| `seal.json` |  | 0.1 Ko | Famille de dégâts : seal. |

## `zy/tags/entity_type/`

Familles d'entités utilisées par les fonctions (`type=#zy:…`).

| Fichier | Type | Taille | Rôle |
|---|---|---|---|
| `aquatic.json` |  | 0.3 Ko | Créatures aquatiques. |
| `calm.json` |  | 0.7 Ko | *à décrire* |
| `colossus.json` |  | 0.3 Ko | Grandes créatures (capacité de Siphon plus haute). |
| `fireproof.json` |  | 0.2 Ko | Créatures insensibles au feu. |
| `flying.json` |  | 0.3 Ko | Créatures volantes. |
| `hostile.json` |  | 1.3 Ko | Monstres hostiles. |
| `inert.json` |  | 0.8 Ko | Entités qu'on ne peut pas sceller (objets, projectiles, affichages…). |
| `teleporters.json` |  | 0.1 Ko | Créatures qui se téléportent (portée de l'Ancre doublée). |
