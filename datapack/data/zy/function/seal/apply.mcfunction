#> zy:seal/apply
#
# Pose effective : propriétaire, intégrité 120 s, Sync, puis seal/apply/<type> selon le sceau sélectionné, la
# couche de l'anneau et les canaux par défaut (4 = 100 %).
#
# Exécutée en tant que la cible.
#
# Appelée par : zy:debug/force_apply, zy:seal/place_check
# Scores : zy.owner, zy.integ, zy.sync, zy.sel, zy.lin, zy.lout, zy.prof (définitions dans docs/GLOSSAIRE.md)

execute unless entity @s[tag=zy.m] if entity @s[type=player,tag=!zy.cur] run function zy:pact/sealed_msg
execute unless entity @s[tag=zy.m] run function zy:seal/new
scoreboard players operation @s zy.owner = #o zy.tmp
tag @s add zy.mine
scoreboard players set @s zy.integ 120
scoreboard players add @a[tag=zy.cur,limit=1] zy.sync 12
advancement grant @a[tag=zy.cur,limit=1] only zy:zyon/first_seal
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 0 run function zy:seal/apply/siphon
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 1 run function zy:seal/apply/life
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 2 run function zy:seal/apply/relay
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 3 run function zy:seal/apply/momentum
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 4 run function zy:seal/apply/alteration
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 5 unless entity @s[type=#zy:hostile] run function zy:seal/apply/erase
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 5 if entity @s[type=#zy:hostile] run function zy:seal/apply/reveal
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 6 run function zy:seal/apply/essence
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 7 run function zy:seal/apply/anchor
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 8 run function zy:seal/apply/reveal
function zy:seal/stack
function zy:ring/add
execute as @e[tag=zy.tgt,limit=1] unless score @s zy.lin matches 0.. run scoreboard players set @s zy.lin 4
execute as @e[tag=zy.tgt,limit=1] unless score @s zy.lout matches 0.. run scoreboard players set @s zy.lout 4
# profil d'Émetteur actif (zy_multi.py)
execute if score @a[tag=zy.cur,limit=1] zy.prof matches 1.. as @a[tag=zy.cur,limit=1] run function zy:multi/prof/fresh
execute if score @a[tag=zy.cur,limit=1] zy.prof matches 1.. run function zy:multi/prof/set
