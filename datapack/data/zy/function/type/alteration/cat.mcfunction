#> zy:type/alteration/cat
#
# Lit la catégorie de l'effet dans la table zy:alt cat (posée par load). Macro : $(id).
#
# Appelée par : zy:type/alteration/pick

$execute store result score #cat zy.tmp run data get storage zy:alt cat."$(id)"
