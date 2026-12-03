# Changelog

All notable changes to **ZyoN** (datapack) and **ZyoN - Resources** (resource pack).
Both packs share the same version number and must be used together.

Format: one section per version, newest first. `DP` = datapack, `RP` = resource pack.

---

## [1.0.0-beta.2] - 2026-12-03 · *Full Duplex*

### Full-duplex links
- **DP** Every bearer now has its **own two channels**: IN (what it sends into your network: drain, wounds, effects, stats) and OUT (what your network sends to it: wounds, effects, pull, erase, reveal), each from 0 to 4.
- **DP** Hold **V** and look at a bearer: a link card appears under the crosshair. **Wheel** sets IN, **sneak + wheel** sets OUT. Both at 0 pauses the link.
- **DP** Cable pulses follow the channels: they flow toward you, away from you, or both ways, grow with the level, and stop when the link is paused.
- **DP** The old global settings "Siphon flow" and "Life share" are replaced by the per-link channels; Erase and Reveal can now be paused per bearer.

### SFX update
- **RP** Every sound replaced: interface blips, laser shots, impacts, alarms, a space drone and a plasma flyby, cut and remixed from a set of sci-fi recordings (see `sounds/CREDITS.txt`). Still mono, so they are heard from where they happen.

### Smoother visuals
- **DP RP** Reticle timers and notification plates are now **timed on your side** (sent once, drawn every frame): no more jerky steps, and far fewer network updates.
- **DP** Links come alive: a pulse runs along each cable in the seal's colour. Siphon flows toward you, the other seals flow outward, and Life flows both ways. Overloaded links turn red with sparks, incidents turn amber, fading seals flicker, and dormant nodes glow grey.
- **RP** The images in the origin descriptions (HUD diagram, banner) scroll smoothly line by line instead of popping in and out. The banner no longer jitters.
- **RP** Darker, plainer origin-screen background for easier reading.

### Console
- **DP** The chat panel hint is readable again (it used a font without lowercase letters), and holding V again within 5 s no longer prints the panel twice.

### Notifications
- **DP RP** Network messages now appear on a **sci-fi plate**: angled caps, accent bars, a node and a filled wedge, sized to each message. It opens with a wipe, a scan line runs across it, and it fades out. Its colour follows the kind of message (alert, warning, info, network, success).

### Origin screen
- **DP RP** ZyoN has its own selection-screen skin (Origins 1.53+ `custom_gui`): navy circuit background, cyan frame with red nodes, cyan/violet name plate, scroll bar and threat icons. Only ZyoN's page changes; other origins and other packs are untouched.

### Fixes
- **DP** Link Emitter recipes load again (item name and lore must be JSON strings in recipe results).

### Console
- **DP** New mouse console: hold the 3rd key (or `/trigger zy.cfg set 4`) to open a styled panel of your seal in chat. Press T and click a value to route it; seal icons switch channel. Locked seals show their tier. The keys still work.
- **RP** Console fragments in the top bar are no longer framed like notifications.

## [1.0.0-beta.1] - 2026-11-18 · *Timers*

First public beta.

### Reticle timers
- **DP** Outer ring = main timer: Pulse, Pulse recharge (tier 5+, white flash + chime when ready), Oath, core lock.
- **DP** Diagonal arcs: ↖ charged hand / Essence kept · ↗ incident · ↙ drift countdown · ↘ weakest seal (last 30 s). Blink before the end.
- **RP** Ring, arcs and ready-flash textures; new HUD diagram and legend marks C-F (EN/FR).

### Sigilite, Link Emitter, Short Signal
- **DP** Sigilite Shards from deepslate ores / amethyst clusters (8 %) and ancient debris (ZyoN only).
- **DP** Link Emitter Mk I-IV (crafting + smithing): off-hand focus that throws the armed seal a few blocks away, no damage. Packets shown left of the crosshair.
- **DP** Short Signal: ranged and spell damage dealt by ZyoN -40 %.
- **RP** Shard and Emitter models/textures (animated), packet, 4 new sounds.

### Multiplayer & balance
- **DP** Sealing another player requires consent (crouching); sealed players crouch 4 s to break free; `/function zy:admin/pvp_on` for PvP servers.
- **DP** Sigilite: no shard with Silk Touch, amethyst clusters 3 %.
- **DP** Erase: erased beings cannot sprint (mobs slowed); upkeep 0.6 Flux/s per bearer.
- **RP** Framed notifications with category icons; lore names rewritten (original).

### Fixes
- **DP** Alteration: effects carried by a bearer (potions, beacons, mobs...) are shared again. Since 1.21 they were never detected.

### Sounds
- **RP** Every sound effect re-made from scratch (original synthesis, mono for positional audio). Kenney samples no longer used.

### Compatibility
- **RP** Removed the copies of Origins' selection-screen textures.
- **DP RP** Seal rings moved from `leather_horse_armor` to `tipped_arrow` (no clash with packs that use leather horse armor). Existing rings are converted.

### Performance & cleanup
- **DP** Rings riding their bearer skip the entity scan; Siphon drain countdown once per second.
- **DP** ~150 unused legacy files removed.
