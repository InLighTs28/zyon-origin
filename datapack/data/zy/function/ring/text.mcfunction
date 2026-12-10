#> zy:ring/text
#
# Applique le modèle et la couleur choisis à l'item de l'anneau. Macro : $(m) modèle, $(c) couleur.
#
# Appelée par : zy:ring/burst, zy:ring/recolor_one, zy:ring/setup, zy:ring/shift_in

$data modify entity @s item set value {id:"minecraft:tipped_arrow",count:1,components:{"minecraft:custom_model_data":$(m),"minecraft:potion_contents":{custom_color:$(c)}}}
