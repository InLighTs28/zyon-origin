#> zy:emitter/tier
#
# Lit quel Émetteur (Mk I à IV) est en main secondaire, d'après son custom_model_data (7311 à 7314), puis en
# déduit portée, recharge et nombre de paquets. Sortie immédiate si aucune main ne tient de champignon sur un
# bâton (appelée deux fois par tick).
#
# Appelée par : zy:emitter/tick, zy:link/aim
# Scores :
#   zy.etier   niveau de l'Émetteur tenu en main secondaire (0 = aucun, 1 à 4 = Mk I à IV).
#   zy.mtier   niveau de l'Émetteur tenu en main principale (0 = aucun).

scoreboard players set @s zy.etier 0
execute unless items entity @s weapon.* minecraft:warped_fungus_on_a_stick run return run scoreboard players set @s zy.mtier 0
execute if items entity @s weapon.offhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7311] run scoreboard players set @s zy.etier 1
execute if items entity @s weapon.offhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7312] run scoreboard players set @s zy.etier 2
execute if items entity @s weapon.offhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7313] run scoreboard players set @s zy.etier 3
execute if items entity @s weapon.offhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7314] run scoreboard players set @s zy.etier 4
scoreboard players set @s zy.mtier 0
execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7311] run scoreboard players set @s zy.mtier 1
execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7312] run scoreboard players set @s zy.mtier 2
execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7313] run scoreboard players set @s zy.mtier 3
execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data=7314] run scoreboard players set @s zy.mtier 4
