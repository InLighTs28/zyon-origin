# a hostile within 24 blocks locks onto the network: next lock in 90-150 s (Jammer 240-360 s)
execute store result score @s zy.sigt run random value 90..150
execute if score @s zy.a2 matches 1 store result score @s zy.sigt run random value 240..360
execute as @e[type=#zy:hostile,distance=..24,sort=random,limit=1] run function zy:core/signature_lock
