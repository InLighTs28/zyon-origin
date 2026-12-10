#> zy:emitter/gain
#
# Un paquet de plus est prêt.
#
# Appelée par : zy:emitter/recharge
# Scores :
#   zy.epk     paquets chargés dans l'Émetteur.
#   zy.ecd     ticks écoulés depuis le dernier paquet rechargé.

scoreboard players add @s zy.epk 1
scoreboard players set @s zy.ecd 0
playsound zy:emitter.ready player @s ~ ~ ~ 0.35 1.2
