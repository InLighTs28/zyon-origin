#> zy:slots/deny
#
# Plus de place : notification, puis 3 s pour la lire.
# Notification n° 120 : « PLACES ZYON PRISES ▸ CHOISIS UNE AUTRE ORIGINE »
#
# Appelée par : zy:slots/claim
# Scores :
#   zy.dnt     ticks restants du message « plus de place ZyoN ».
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

tag @s add zy.deny
scoreboard players set @s zy.dnt 60
scoreboard players set @s zy.note 120
scoreboard players set @s zy.msg 60
tellraw @s ["", {"translate": "zy.mp.slots.full", "fallback": "◆ All ZyoN places on this server are taken (%s/%s). Choose another origin.", "color": "#ff5a5a", "with": [{"score": {"name": "#held", "objective": "zy.slot"}}, {"score": {"name": "#slots", "objective": "zy.cfg"}}]}]
execute at @s run playsound zy:alert.critical player @s ~ ~ ~ 0.7 0.8
