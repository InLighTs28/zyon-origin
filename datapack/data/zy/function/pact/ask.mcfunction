#> zy:pact/ask
#
# Le joueur visé n'a pas encore accepté de pacte avec ce ZyoN : lui envoie une demande.
#
# Exécutée en tant que le ZyoN.
#
# Appelée par : zy:seal/place_check
# Scores :
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.

# en tant que ZyoN : le joueur visé n'a pas accepté de pacte avec toi
function zy:msg/no_consent
execute store result score #gt zy.tmp run time query gametime
scoreboard players operation #pp zy.tmp = @s zy.pid
execute as @e[tag=zy.tgt,type=player,limit=1] at @s run function zy:pact/ask_target
