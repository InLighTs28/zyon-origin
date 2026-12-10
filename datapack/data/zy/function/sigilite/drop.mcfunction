#> zy:sigilite/drop
#
# Fait apparaître un éclat de Sigilite au centre du bloc (« align xyz positioned ~0.5 ~0.5 ~0.5 »), avec
# particules et son.
#
# Appelée par : zy:sigilite/amethyst, zy:sigilite/debris, zy:sigilite/ore

execute align xyz positioned ~0.5 ~0.5 ~0.5 run summon minecraft:item ~ ~ ~ {Item:{id:"minecraft:debug_stick",count:1,components:{"minecraft:custom_model_data":7300,"minecraft:max_stack_size":64,"minecraft:enchantment_glint_override":false,"minecraft:rarity":"uncommon","minecraft:item_name":'{"translate": "zy.item.sigilite", "fallback": "Sigilite Shard"}',"minecraft:lore":['{"translate": "zy.item.sigilite.l1", "fallback": "A splinter of crystallised network memory.", "color": "gray", "italic": false}','{"translate": "zy.item.sigilite.l2", "fallback": "Only a ZyoN feels it inside deepslate ores.", "color": "dark_purple", "italic": false}'],"minecraft:custom_data":{zy:{shard:1}}}},PickupDelay:10s,Motion:[0.0d,0.2d,0.0d]}
execute align xyz positioned ~0.5 ~0.5 ~0.5 run particle minecraft:dust{color:[0.65,0.41,0.94],scale:1.2} ~ ~ ~ 0.3 0.3 0.3 0 14 normal
execute align xyz positioned ~0.5 ~0.5 ~0.5 run playsound zy:sigilite.find block @a ~ ~ ~ 0.8 1
