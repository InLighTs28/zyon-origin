#> zy:prog/print/same2
#
# L'exploit de l'Empreinte n° 2 a été refait trop près de sa dernière trace : rien n'est enregistré,
# notification « écho déjà entendu ici » une fois par trace (zy.qw2), puis 60 s sans nouvel essai.
# Notification n° 186 : « ÉCHO DÉJÀ ENTENDU ICI ▸ VA AILLEURS »
#
# Appelée par : zy:prog/print/tr2
# Scores :
#   zy.pc2     Empreinte n° 2 (Relais) : secondes avant qu'une nouvelle trace puisse compter.
#   zy.qw2     Empreinte n° 2 (Relais) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# l'exploit du Relais refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)
scoreboard players set @s zy.pc2 60
execute if score @s zy.qw2 matches 1 run return 0
scoreboard players set @s zy.qw2 1
scoreboard players set @s zy.note 186
scoreboard players set @s zy.msg 60
playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.7
