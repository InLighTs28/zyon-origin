#> zy:menu/open
#
# Ouvre la console (fenêtre apoli:gui) : retire puis redonne le pouvoir zy:ui/open_menu, qui ouvre la fenêtre
# au moment où il est accordé. Astuce : « power revoke » puis « power grant » relance un pouvoir.
#
# Appelée par : zy:cfg/run
# Scores :
#   zy.mpage   page de la console à ouvrir.

# en tant que joueur ZyoN avec zy.mpage posé : ouvrir la console (zy:ui/open_menu l'ouvre quand elle est accordée)
power revoke @s zy:ui/open_menu
power grant @s zy:ui/open_menu
playsound zy:ui.open player @s ~ ~ ~ 0.6 1.2
