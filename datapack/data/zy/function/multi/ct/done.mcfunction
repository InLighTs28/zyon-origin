#> zy:multi/ct/done
#
# Contrat rempli : Résonance payée, ×1,5 si le partenaire de pacte est à moins de 48 blocs.
# Notification n° 141 : « CONTRAT REMPLI ▸ RÉSONANCE VERSÉE »
# Notification n° 142 : « CONTRAT REMPLI EN DUO ▸ +50 % DE RÉSONANCE »
#
# Appelée par : zy:multi/ct/second
# Scores : zy.ctd, zy.mate, zy.pid, zy.res, zy.sync, zy.note, zy.msg (définitions dans docs/GLOSSAIRE.md)

scoreboard players set @s zy.ctd 1
function zy:multi/ct/rew
scoreboard players operation #mp zy.tmp = @s zy.mate
execute if score @s zy.mate matches 1.. as @a[tag=zy.z,distance=..48] if score @s zy.pid = #mp zy.tmp run tag @s add zy.ctm
scoreboard players set #duo zy.tmp 0
execute if entity @a[tag=zy.ctm,limit=1] run scoreboard players set #duo zy.tmp 1
scoreboard players set #k3 zy.tmp 3
execute if score #duo zy.tmp matches 1 run scoreboard players operation #rw zy.tmp *= #k3 zy.tmp
execute if score #duo zy.tmp matches 1 run scoreboard players operation #rw zy.tmp /= #2 zy.tmp
scoreboard players operation @s zy.res += #rw zy.tmp
scoreboard players add @s zy.sync 20
scoreboard players add @a[tag=zy.ctm] zy.res 300
tellraw @a[tag=zy.ctm] ["", {"translate": "zy.mp.ct.mate", "fallback": "◆ Your partner fulfilled their contract with you: +300 Resonance.", "color": "#60dc60"}]
tag @a[tag=zy.ctm] remove zy.ctm
tellraw @s ["", {"translate": "zy.mp.ct.paid", "fallback": "◆ Contract fulfilled: +%s Resonance.", "color": "#60dc60", "with": [{"score": {"name": "#rw", "objective": "zy.tmp"}}]}]
execute if score #duo zy.tmp matches 0 run scoreboard players set @s zy.note 141
execute if score #duo zy.tmp matches 1 run scoreboard players set @s zy.note 142
scoreboard players set @s zy.msg 60
playsound zy:ui.reward player @s ~ ~ ~ 0.8 1
