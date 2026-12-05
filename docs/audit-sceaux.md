# Audit des sceaux et propositions de refonte

*4 décembre 2026, état du datapack non publié (après le réglage à l'Émetteur).*

> **Mise à jour : la refonte des sections 2 et 3 est appliquée** (un lien = un sceau, Transfusion, Élan vitesse, Perception, Siphon sans blocage). Les tableaux ci-dessous décrivent l'état *avant* la refonte. Voir la section 6.

Rappels d'unités, tels que le code les calcule :
- **Flux** = la barre de faim. 10 points de « gain » donnent 1 point de faim, 10 points de « coût » retirent l'équivalent d'1 point.
- **Taux** (`zy.rate`) : de 30 % au palier 0 à environ 70 % au palier 7. Il monte de 20 points avec la Surcadence (synchro ≥ 75 %) et passe à 100 % pendant l'Impulsion.
- **Efficacité** (`zy.eff`) : signal × (100 − résistance) / 100. La résistance vient de l'armure enchantée et des mobs magiques (sorcière, évocateur, gardien…), de 0 à 75 %.
- **ENTRÉE / SORTIE** : de 0 à 4 crans, soit 0 à 100 % par pas de 25 %.

## 1. Ce que fait chaque sceau aujourd'hui

| Sceau | Calcul réel | Verdict |
|---|---|---|
| **Siphon** (P0) | Par seconde, la source donne 3 (passif), 5 (dangereux) ou 10 (colosse) × multiplicateur de palier × efficacité × ENTRÉE. Ça fait environ **0,3 à 1 point de faim/s**. Le siphon s'arrête quand ta faim atteint le seuil de l'OPTION (10, 14, 18 ou 20). Une source est **épuisée** après avoir donné 6 points (passif) ou 15 points (hostile) : elle perd son sceau et ne peut plus être siphonnée pendant **3 min**. Effets sur la source : Lenteur I (mob) ou Faim X (joueur). | Juste mathématiquement, mais **plat**. Le seul enjeu est de remplir la faim, puis c'est le blocage. La source ne subit presque rien. → **à creuser (§3.4)**. |
| **Vie** (P0) | Une blessure de A est multipliée par le taux et par l'ENTRÉE de A, **partagée** entre les porteurs dont la SORTIE est > 0, et pondérée par leur efficacité et leur SORTIE. A est soigné de ce qui a vraiment été envoyé. L'OPTION « toi lié / isolé » t'inclut ou non. | **Bon** : c'est de la redistribution pure, le réseau ne crée aucun dégât. À garder tel quel. |
| **Relais** (P1) | Allonge la portée du réseau à 50, 75 ou 100 % (OPTION). Aucun canal ENTRÉE/SORTIE. | Utile et simple. À garder. |
| **Élan** (P2) | Toutes les 0,5 s, attire (au-delà de 4 m) ou repousse (sous 7 m). **Avant** : un dégât de 0,01 servait de recul, donc animation de coup, aggro et interruption. **Corrigé** : une poussée de vitesse douce, sans coup. Fronde à la rupture (P4) : elle se déclenchait **deux fois**, corrigé aussi. Lévitation accroupi en l'air (P6). | Correct maintenant, mais la SORTIE n'est que actif/coupé. → **devient le sceau de la vitesse (§3.2)**. |
| **Altération** (P3) | Copie les effets réels du porteur, au même niveau, avec une durée de (temps restant × ENTRÉE × SORTIE), plafonnée à 60 s. Filtre néfastes / bénéfiques / tous. | Correct depuis la dernière correction. À garder. |
| **Effacer** (P4) | Invisibilité + Lenteur II pour les mobs, perte du sprint pour les joueurs, équipe « fantôme ». Coûte 0,6 Flux/s par porteur actif. | Fonctionne. → **fusion avec Révéler (§3.3)**. |
| **Révéler** (P4) | Brillance, et retire l'invisibilité. | C'est l'inverse exact d'Effacer, sur le même palier → **doublon**. |
| **Essence** (P5) | Tu **gagnes** un pourcentage des stats du porteur (armure, vitesse, puis attaque et vie au P6) = stat × efficacité × ENTRÉE × poids de la stat × taux. Plafonds : +12 armure, +40 % de vitesse, +2 attaque, **+20 PV max**. **Le porteur ne perd rien.** | Le ressenti « je lui vole son essence » est faux : tu copies sans qu'il perde quoi que ce soit, et c'est ça qui est cassé. Tu peux te garder +10 cœurs et +12 d'armure en sceller un golem de fer et une bête bien armée, sans contrepartie. La vitesse fait doublon avec Élan. → **refonte (§3.1)**. |
| **Ancre** (P6) | Briser le sceau rappelle le porteur devant toi. Au P7, avec l'OPTION échange, il échange sa place avec un autre porteur ancré. **Ajouté** : possible sur toi-même ; la rupture t'échange avec ton autre porteur d'Ancre le plus proche. | Bon. |

### Paramètres redondants ou inutiles

- **Essence vitesse** et **Élan** font la même chose : les deux gèrent la vitesse.
- **Effacer** et **Révéler** se contredisent alors qu'ils sont au même palier.
- **Poids par stat d'Essence** : je viens de les ajouter, mais trois jauges de stat en plus d'ENTRÉE, c'est lourd. Une seule OPTION « stat transférée » suffirait (§3.1).
- **Anciens réglages globaux d'Essence** (`zy.p8` à `zy.p11`) : ils sont toujours à 4, donc du code mort.
- **OPTION « arrêt à » du Siphon** : elle ne sert qu'à ne pas gâcher une source à cause de l'épuisement. Si l'épuisement disparaît (§3.4), elle n'a plus lieu d'être.

## 2. Bug : plusieurs sceaux sur le même être

Deux défauts se cumulent :
1. **La vue ne montre qu'un seul sceau.** C'est le numéro le plus bas qui gagne, dans l'ordre Siphon > Vie > Élan > Altération > … Avec Vie + Essence sur le même mob, l'Émetteur affiche toujours Vie : impossible d'atteindre l'OPTION ou les stats d'Essence.
2. **ENTRÉE et SORTIE sont stockées par être, pas par sceau.** Baisser l'ENTRÉE de la Vie baisse aussi celle de l'Essence posée sur le même mob.

**Proposition** : un lien = un sceau. Chaque sceau a ses propres ENTRÉE/SORTIE, et l'Émetteur fait défiler les sceaux du porteur visé avec le clic droit, en affichant « SCEAU 2/3 ».

## 3. Propositions de refonte

### 3.1 Essence → **Transfusion** (à somme nulle)

- Ce que l'un **gagne**, l'autre le **perd**. Un porteur en ENTRÉE **donne** sa stat ; tu la reçois, ou un porteur en SORTIE la reçoit.
- **Toi** : tu es le receveur par défaut. Si tu te scelles toi-même, tu peux aussi **donner** tes stats à un allié (rôle de soutien).
- **Stats** : armure, attaque, vie max. La vitesse part dans Élan. **Une seule OPTION** choisit la stat transférée, et l'ENTRÉE dose.
- **Plafonds par receveur** : +6 armure, +2 attaque, +6 PV (3 cœurs). On ne peut jamais prendre plus que ce que le donneur possède.
- **Ce que ça apporte** : affaiblir l'armure d'un boss pour renforcer ton tank, voler l'attaque d'un mob dangereux. C'est puissant, mais toujours payé par quelqu'un, et les cibles magiques résistent.

### 3.2 Élan = **le sceau de la vitesse et du mouvement**

- **ENTRÉE** : tu prends sa vitesse. Il ralentit, tu accélères, jusqu'à 30 % de sa vitesse, à somme nulle.
- **SORTIE** : force de traction réglable (0 à 100 %) au lieu de actif/coupé. La glissade est douce et sans coup, c'est déjà en place.
- **OPTION** : attirer / repousser / **laisse** (le garde à distance fixe, idéal pour escorter un villageois ou un allié).
- **Ce qui ne change pas** : fronde à la rupture (P4) et lévitation (P6).

### 3.3 Effacer + Révéler → **Perception** (un seul sceau, P4)

- **OPTION** : EFFACER (invisible, fantôme) ou RÉVÉLER (brillance, plus d'invisibilité). La SORTIE active ou coupe.
- **Coût** : Effacer reste cher (0,6 Flux/s), Révéler reste presque gratuit.
- **Migration** : les sceaux Révéler existants deviennent des Perception en mode RÉVÉLER.
- **Conséquence** : on passe de 9 à **8 sceaux**. La place libérée pourrait accueillir un futur sceau.

### 3.4 Siphon : un vrai impact, sans blocage

- **Fini l'épuisement de 3 min.** La source se **fatigue** : son rendement baisse à mesure qu'elle donne, puis remonte doucement quand on la laisse tranquille. On peut toujours la siphonner, mais moins bien.
- **Impact sur la source** (proportionnel à l'ENTRÉE) :
  - mob : Faiblesse (dégâts −25 % à −50 %) et Lenteur, ce qui en fait un vrai outil défensif contre un mob dangereux ;
  - joueur : Faim.
- **Impact sur toi** : quand ta Flux est pleine, le surplus devient de l'**Absorption**, jusqu'à 2 cœurs au P5+ (puis 4 au P7), plus de la Résonance. Le Siphon reste donc utile même rassasié, et l'OPTION « arrêt à » disparaît.
- **Colosses** : rendement ×2, mais ils résistent davantage.

## 4. La surcharge, c'était quoi ?

« ARMÉE / VERROUILLÉE » était le réglage du réseau quand tu ne vises personne :
- **Autorisée** (avant : « armée ») : tu peux poser un **4e sceau** sur un même être. Il entre en surcharge pendant 2 s, explose (dégâts dans un rayon de 3 blocs, réduits par la règle « Soutien »), et tous ses sceaux disparaissent. C'est une arme volontaire.
- **Bloquée** (avant : « verrouillée ») : sécurité, 3 sceaux maximum par être.

C'est maintenant écrit en clair dans la ligne et dans le badge.

## 5. Mon avis

**Points forts**
- L'identité est forte : un réseau qu'on tisse au contact, de la redistribution plutôt que des dégâts, et des choix tactiques (qui reçoit, qui donne).
- La Vie et l'Altération sont élégantes et justes.
- Le Relais et l'Ancre sont simples et utiles.
- La progression par paliers est bien rythmée.
- L'Émetteur donne une vraie sensation de maîtrise.

**Points faibles**
- **Trop de paramètres** pour ce qu'ils apportent : ENTRÉE, SORTIE, OPTION, plus les stats d'Essence, sur 9 sceaux. Il faut moins de réglages, mais qui comptent.
- **Doublons** : la vitesse (Essence/Élan) et la perception (Effacer/Révéler).
- **Essence trop généreuse**, parce que ce n'est pas à somme nulle.
- **Siphon** : un remplissage de faim, puis un blocage, sans tension.
- **Sceaux multiples** : un seul est réglable, et ENTRÉE/SORTIE sont partagées.
- **Lisibilité** : le joueur doit lire les badges pour comprendre. Il faudrait que le jeu enseigne : les messages contextuels de l'Émetteur vont dans ce sens.

**Ordre conseillé** :
1. Un lien = un sceau (bug).
2. Transfusion.
3. Élan vitesse.
4. Perception fusionnée.
5. Siphon.

Chaque étape est testable seule.

## 6. Ce qui a été appliqué

| Proposition | Comment c'est fait |
|---|---|
| Un lien = un sceau | ENTRÉE/SORTIE propres à chaque sceau (`zy.i0`, `zy.i1/o1`, `zy.i3/o3`, `zy.i4/o4`, `zy.o5`, `zy.i6`). L'Émetteur montre un sceau à la fois ; clic droit après la dernière jauge = sceau suivant (« 2/3 » sous l'anneau). |
| Transfusion | Le porteur cède armure, attaque ou PV max (OPTION par porteur) ; il perd exactement ce que tu gagnes. Plafonds totaux +6 / +2 / +6 (PV au palier 6). Sur toi : tu donnes à tes porteurs. |
| Élan vitesse | ENTRÉE : jusqu'à 30 % de sa vitesse, plafond +30 % pour toi. SORTIE : force de traction. OPTION par porteur : attirer / repousser / laisse (3-6 m). |
| Perception | Effacer et Révéler = deux modes d'un même sceau, par porteur. Un hostile commence en Révéler. |
| Siphon | Fatigue au lieu du blocage (rendement jusqu'au quart, récupère au repos : 60 s calme, 150 s hostile). Faiblesse et Lenteur selon l'ENTRÉE. Surplus à Flux plein → Absorption (P5+, plus forte au P7). |

Chiffres simulés (rendement par seconde à ENTRÉE 100 %) : une vache au palier 0 donne 0,3 Flux/s puis s'épuise vers 5 Flux ; un hostile au palier 5 donne 0,8 Flux/s, puis 0,2 Flux/s une fois fatigué ; un colosse au palier 7 donne 2 Flux/s, puis 0,5. Transfusion au palier 5 : un zombie (2 armure) cède 1,2 armure ; un golem de fer cède +2 d'attaque (plafond).
