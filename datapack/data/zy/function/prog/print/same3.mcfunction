#> zy:prog/print/same3
#
# L'exploit de l'Empreinte n° 3 a été refait trop près de sa dernière trace : rien n'est enregistré,
# notification « écho déjà entendu ici » une fois par trace (zy.qw3), puis 60 s sans nouvel essai.
# Notification n° 186 : « ÉCHO DÉJÀ ENTENDU ICI ▸ VA AILLEURS »
#
# Appelée par : zy:prog/print/tr3
# Scores :
#   zy.pc3     Empreinte n° 3 (Élan) : secondes avant qu'une nouvelle trace puisse compter.
#   zy.qw3     Empreinte n° 3 (Élan) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# l'exploit de l'Élan refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)
scoreboard players set @s zy.pc3 60
execute if score @s zy.qw3 matches 1 run return 0
scoreboard players set @s zy.qw3 1
scoreboard players set @s zy.note 186
scoreboard players set @s zy.msg 60
playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.7
