#> zy:multi/boss/summon
#
# Invoque le vex géant et sa barre de boss. Fonction à MACRO : les lignes qui commencent par « $ » reçoivent
# $(hp) depuis le stockage zy:m boss (« function … with storage zy:m boss »).
#
# Appelée par : zy:multi/boss/spawn

$summon minecraft:vex ~ ~ ~ {Tags:["zy.dboss"],PersistenceRequired:1b,Glowing:1b,CustomNameVisible:1b,CustomName:'{"translate": "zy.mp.boss.name", "fallback": "The Drift", "color": "#a569f0", "bold": true}',Health:$(hp).0f,attributes:[{id:"minecraft:generic.max_health",base:$(hp).0d},{id:"minecraft:generic.scale",base:2.0d},{id:"minecraft:generic.attack_damage",base:6.0d}]}
team join zy.drift @e[type=minecraft:vex,tag=zy.dboss]
bossbar remove zy:drift
bossbar add zy:drift {"translate": "zy.mp.boss.name", "fallback": "The Drift", "color": "#a569f0", "bold": true}
bossbar set zy:drift color purple
bossbar set zy:drift style notched_10
$bossbar set zy:drift max $(hp)
$bossbar set zy:drift value $(hp)
