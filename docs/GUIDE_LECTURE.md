# Lire ZyoN Origin : guide pour apprendre l'origin making

ZyoN est une origine Origins (NeoForge 1.21.1, Origins 1.55+, Apoli 1.147+) écrite presque entièrement en
**datapack** : des pouvoirs Apoli en JSON qui donnent la main à environ 590 fonctions `.mcfunction`. Ce guide
explique dans quel ordre lire les fichiers et quelles techniques regarder en chemin.

Chaque fonction commence par un en-tête en français :

```mcfunction
#> zy:core/begin
#
# Ce que fait la fonction, et pourquoi.
#
# Exécutée en tant que … (qui est @s, et où).
#
# Appelée par : les fonctions qui l'appellent
# Scores : les scores qu'elle lit ou écrit, avec leur définition
```

Les autres pages de ce dossier :

| Page | Contenu |
|---|---|
| [GLOSSAIRE.md](GLOSSAIRE.md) | Les 296 scores, les constantes, les tags d'entité et les stockages NBT |
| [FONCTIONS.md](FONCTIONS.md) | Toutes les fonctions, dossier par dossier, avec qui les appelle |
| [FICHIERS_JSON.md](FICHIERS_JSON.md) | Les fichiers JSON (pouvoirs, progrès, prédicats, tags…), qui ne peuvent pas porter de commentaires |

## 1. Ordre de lecture conseillé

1. **`data/zy/origins/zyon.json`** : la fiche de l'origine et la liste de ses pouvoirs.
2. **`data/zy/powers/engine.json`** : le pouvoir moteur. Il appelle les fonctions et convertit les scores
   `zy.gain` et `zy.cost` en faim (le « Flux » du ZyoN).
3. **`function/load.mcfunction`** : tous les scores, chacun expliqué sur la ligne au-dessus.
4. **`function/tick.mcfunction`** : la boucle principale. Elle est courte : elle choisit *qui* travaille et délègue.
5. **`function/core/tick.mcfunction`** : la boucle d'un ZyoN, à chaque tick.
6. **`core/begin` et `core/end`** : le contexte (voir plus bas). C'est la clé de tout le reste.
7. **`core/second`** : ce qui ne tourne qu'une fois par seconde (les sceaux, le réseau, la progression).
8. **`seal/place_check` puis `seal/place`** : comment un sceau est posé, avec toutes les vérifications avant.
9. **`type/<sceau>/`** : ce que fait chaque sceau. `type/siphon/` est le plus simple, commence par lui.
10. **`network/`** : comment les sceaux forment un réseau (sauts, Relais, signal).
11. **`hud/`** : comment le serveur parle à l'affichage du client.
12. **`multi/`, `pact/`, `slots/`** : tout ce qui concerne plusieurs joueurs.

## 2. Techniques à repérer

Chacune est expliquée par un commentaire à l'endroit où elle sert.

| Technique | Où la voir | L'idée |
|---|---|---|
| Boucle qui distribue | `tick` | `execute as … at @s run function …` : on change qui exécute (@s) et où (~ ~ ~), puis on délègue. |
| Contexte par tags | `core/begin`, `core/end` | On pose `zy.cur`, `zy.owned`, `zy.mine` une fois, puis toutes les fonctions les lisent. Plus besoin de comparer des identifiants partout. Toujours refermé par `core/end`. |
| Variables de calcul | partout (`zy.tmp`) | Des noms factices comme `#v` ou `#r` dans un score servent de variables. Voir le glossaire. |
| Constantes | `load` | Minecraft ne divise un score que par un autre score : `#10 zy.tmp` vaut 10 pour diviser par 10. |
| Valeur par défaut puis exceptions | `seal/required` | Pas de « else » en commandes : on pose le cas par défaut (99 = verrouillé), puis chaque ligne déverrouille un cas. |
| Sortie anticipée | partout | `execute if … run return 0` arrête la fonction, comme un `return` en programmation. `return run function …` sert d'aiguillage. |
| Macros | `admin/slots`, `type/essence/apply/*` | Une ligne qui commence par `$` reçoit des arguments : `$(n)` est remplacé par la valeur passée avec `{n:3}` ou `with storage`. |
| Boucle sur une liste NBT | `type/alteration/each` | Lire `fx[0]`, le retirer, le traiter, se rappeler soi-même jusqu'à ce que la liste soit vide. |
| Rayons pas à pas | `aim/` | Une fonction avance de quelques dixièmes de bloc et se rappelle, jusqu'à toucher une entité ou un bloc. |
| Propagation bornée | `network/links` | `network/spread` est appelée 6 fois à la suite : 6 sauts au plus, pas de récursion infinie. |
| Mesure d'une hitbox | `seal/measure` | `@s[dx=0,dy=0,dz=0]` teste un cube de 1 bloc ; en le décalant ligne par ligne, on trouve la largeur de l'entité. |
| Lire un pseudo | `slots/name` | Astuce de la tête de joueur : la table de butin donne la tête, son composant `profile` contient le nom. |
| Soin découpé en bits | `type/life/*`, `powers/lifeheal.json` | Le soin est écrit en tags `zy.hb1` à `zy.hb128` (puissances de 2), que le pouvoir Apoli relit. |
| Progrès-détecteurs | `advancement/disc/`, `adv/` | Un progrès caché se déclenche (biome, structure, coup fatal), la fonction réagit puis le révoque. |
| HUD sans spam réseau | `hud/`, scores `zy.q*` | La valeur est envoyée à une ressource Apoli seulement si elle a changé (cache dans un score). |
| Animation côté client | `hud/chrono/s_ring_push` | Le serveur envoie un début, une durée et une fin ; le client anime seul l'anneau et l'arc haut-gauche. |
| Événements Apoli | `powers/slot.json`, `powers/lifecycle.json` | `apoli:action_on_callback` lance une fonction quand l'origine est gagnée ou perdue. |

## 3. Comment le pack est fabriqué

Les fichiers ne sont pas écrits à la main. Des scripts Python dans `tools/gen/` les écrivent ou les modifient,
dans cet ordre :

```
zy_doc --retirer → zy_tuner → zy_events → zy_sigils → zy_redesign → zy_plate → zy_beta4
→ zy_multi → zy_prints → zy_aim → zy_doc → zy_check
```

- Chaque générateur modifie des fichiers en cherchant un texte exact (une « ancre ») et en insérant après.
  On peut le relancer sans dupliquer ce qu'il a déjà écrit.
- **`zy_doc.py`** ajoute toute la documentation à la fin : en-têtes, notes, traduction des commentaires,
  définitions des scores dans `load`, et les pages `docs/*.md`. Il vérifie que **pas une seule ligne de commande
  ne change**, puis il supprime les fichiers morts (doublons que plus rien n'utilise).
- **`zy_doc.py --retirer`**, en tête de chaîne, enlève toute cette documentation et rend exactement les fichiers
  que les générateurs ont écrits. Leurs ancres retrouvent ainsi le texte anglais qu'elles attendent.
- **`zy_check.py`** vérifie à la fin que chaque JSON est valide, que chaque `function zy:…` existe et que chaque
  score utilisé est bien créé. Il doit finir sur `problems: 0`.

Pour corriger une explication, modifie `tools/gen/zy_doc_fr.py` (tous les textes y sont), puis relance la chaîne.
Si tu ne lances qu'un seul générateur, lance `zy_doc.py --retirer` avant lui et `zy_doc.py` après.

## 4. Vocabulaire du jeu

| Terme | Sens |
|---|---|
| ZyoN | Le joueur qui a l'origine. |
| Sceau | Marque posée sur une entité (le « porteur ») : Siphon, Vie, Relais, Élan, Altération, Perception, Transfusion, Ancre. |
| Flux | L'énergie du ZyoN. C'est sa barre de faim. |
| Résonance | L'expérience du ZyoN. Elle fait monter le palier (0 à 7). |
| Empreinte | Ce qui débloque un sceau (Relais à Ancre). Chacune s'obtient par une action liée au sceau. |
| ENTRÉE / SORTIE | Les deux canaux réglables d'un sceau, de 0 à 4 (0 à 100 %). |
| Régleur | L'Émetteur tenu en main principale : il affiche et règle les canaux du sceau visé. |
| Émetteur | Objet Mk I à IV. En main secondaire, il lance des paquets qui posent des sceaux à distance. |
| Sync | Jauge d'harmonie remplie par les découvertes. |
