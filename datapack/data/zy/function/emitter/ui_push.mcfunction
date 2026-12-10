#> zy:emitter/ui_push
#
# Envoie ce nombre dans la ressource Apoli zy:emitter_ui, que le HUD lit.
#
# Appelée par : zy:emitter/none, zy:emitter/ui
# Scores :
#   zy.qemit   dernier état de l'Émetteur envoyé au HUD (cache).

scoreboard players operation @s zy.qemit = #eui zy.tmp
apoli:resource operation @s zy:emitter_ui = #eui zy.tmp
