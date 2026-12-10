#> zy:core/remove
#
# Le joueur a quitté l'origine : retire tous ses sceaux et ses effets de Transfusion.
#
# Appelée par : zy:core/heartbeat

function zy:core/begin
execute as @e[tag=zy.owned] run function zy:seal/clear
function zy:type/essence/clean
function zy:core/end
tag @s remove zy.z
