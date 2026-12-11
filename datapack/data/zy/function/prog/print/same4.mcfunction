#> zy:prog/print/same4
#
# L'exploit de l'Empreinte n° 4 a été refait trop près de sa dernière trace : rien n'est enregistré,
# notification « écho déjà entendu ici » une fois par trace (zy.qw4), puis 60 s sans nouvel essai.
# Notification n° 186 : « ÉCHO DÉJÀ ENTENDU ICI ▸ VA AILLEURS »
#
# Appelée par : zy:prog/print/tr4
# Scores :
#   zy.pc4     Empreinte n° 4 (Altération) : secondes avant qu'une nouvelle trace puisse compter.
#   zy.qw4     Empreinte n° 4 (Altération) : 1 si le joueur a déjà été prévenu que l'endroit est trop proche.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# l'exploit de l'Altération refait trop près de sa dernière trace : rien d'enregistré (prévenu une fois par trace)
scoreboard players set @s zy.pc4 60
execute if score @s zy.qw4 matches 1 run return 0
scoreboard players set @s zy.qw4 1
scoreboard players set @s zy.note 186
scoreboard players set @s zy.msg 60
playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.7
