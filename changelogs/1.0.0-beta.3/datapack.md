## ZyoN 1.0.0-beta.3 · *Tuner*

### The Link Emitter is the tuner
- Hold the **Link Emitter in your main hand** and aim at one of your bearers (12 / 16 / 20 / 24 blocks for Mk I-IV): two **gauges** appear beside the crosshair, **IN** (what the bearer sends you) and **OUT** (what your network sends it).
- **Sneak + wheel** doses the lit gauge (0 · 25 · 50 · 75 · 100 %). **Right-click** switches gauge (IN, OUT, OPTION), then moves to the bearer's **next seal** ("2/3" under the ring). The seal dial no longer turns while the Emitter is in your main hand.
- A short line under the ring says what the dose does, live: Flux per second, wounds shared, effect time passed on, borrowed stats…
- In the off hand the Emitter is still the launcher. Holding **V** shows the same card, read-only; the radial console and the chat panel are gone.

### Seal redesign
- **One link = one seal**: two seals on the same being each have their own gauges.
- **Transfusion** replaces Essence and is zero-sum: a bearer gives you its armor, attack or max health (tier 6) and loses exactly what you gain (max +6 / +2 / +6). On yourself, you give your stats to your bearers.
- **Momentum is the speed seal**: IN takes up to 30 % of the bearer's speed. OUT is the pull strength, and each bearer can be pulled, pushed or kept on a **leash** (3-6 m). It no longer hits to move.
- **Perception** merges Erase and Reveal (mode per bearer; hostiles start in Reveal). 8 seals instead of 9.
- **Siphon**: no more 3-minute lock. The source tires and recovers at rest, is weakened and slowed while drained, and surplus Flux becomes **Absorption** (tier 5+).
- **Anchor**, Transfusion and Perception can be put on yourself.
- The overload setting reads in plain words: **allowed** (a 4th seal explodes) or **blocked** (3 max).

### Support, not damage
- All damage dealt by a ZyoN is **40 % lower**, ranged and spells **55 %**.
- **Life** splits a wound between the bearers and heals the wounded one: it protects allies at the expense of monsters.

### Multiplayer
- Sealing another player now sends a **pact request** in chat ([ACCEPT] / [REFUSE]). **[BREAK PACT]** frees them at once. PvP mode needs no pact.

### Network events
- Much rarer: about one every 1-2 Minecraft days at first.
- New events unlock with your tier: **Drift** (tier 1), **Echo** (tier 4), **Cascade** (tier 6).
- Hostiles lock onto your signature every 90-150 s instead of every 10 s.

### Fixes
- **Alteration** really shares the effects a bearer carries (modded ones too), with visible particles, and no longer stops after one second.
- Momentum slingshot works with the aimed shatter and no longer fires twice; push only acts on nearby bearers.
- Modded mobs give the right Siphon yield. Crafted Mk II-IV Emitters work as launcher and tuner.
- `/function zy:debug/gear` gives the four Emitters and Sigilite shards.

Existing bearers start again with every gauge at 100 %.
Requires the **ZyoN - Resources** pack of the same version, Origins 1.53+ and Apoli 1.139+ (tested with Origins 1.55.0 and Apoli 1.147.0).
