#> zy:emitter/ui
#
# Encode l'état de l'Émetteur (max, paquets, recharge) dans un seul nombre pour le HUD.
#
# Appelée par : zy:emitter/tick
# Scores :
#   zy.epk     paquets chargés dans l'Émetteur.
#   zy.ecd     ticks écoulés depuis le dernier paquet rechargé.
#   zy.view    1 quand le HUD est affiché (0 avec le tag zy.hudoff).
#   zy.qemit   dernier état de l'Émetteur envoyé au HUD (cache).

scoreboard players operation #eui zy.tmp = #emax zy.tmp
scoreboard players operation #eui zy.tmp *= #10 zy.tmp
scoreboard players operation #eui zy.tmp += @s zy.epk
scoreboard players operation #eui zy.tmp *= #10 zy.tmp
scoreboard players operation #ef zy.tmp = @s zy.ecd
scoreboard players operation #ef zy.tmp *= #10 zy.tmp
scoreboard players operation #ef zy.tmp /= #erec zy.tmp
execute if score @s zy.epk >= #emax zy.tmp run scoreboard players set #ef zy.tmp 0
scoreboard players operation #eui zy.tmp += #ef zy.tmp
execute unless score @s zy.view matches 1.. run scoreboard players set #eui zy.tmp 0
execute unless score @s zy.qemit = #eui zy.tmp run function zy:emitter/ui_push
