#> zy:prog/print/same6
#
# L'exploit de l'Empreinte n° 6 a été refait trop près de sa dernière trace : rien n'est enregistré,
# notification « écho déjà entendu ici » une fois par trace (zy.qw6), puis 60 s sans nouvel essai.
# Notification n° 186 : « ÉCHO DÉJÀ ENTENDU ICI ▸ VA AILLEURS »
#
# Appelée par : zy:prog/print/tr6
# Scores :
#   zy.pc6     Empreinte n° 6 (Transfusion) : secondes avant qu'une nouvelle trace puisse compter.
#   zy.qw6     Empreinte n° 6 (Transfusion) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# l'exploit de la Transfusion refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)
scoreboard players set @s zy.pc6 60
execute if score @s zy.qw6 matches 1 run return 0
scoreboard players set @s zy.qw6 1
scoreboard players set @s zy.note 186
scoreboard players set @s zy.msg 60
playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.7
