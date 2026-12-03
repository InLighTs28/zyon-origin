## ZyoN 1.0.0-beta.2 · *Full Duplex*

### Full-duplex links
- Every bearer now has **its own two channels**: **IN** (what it sends into your network: drain, wounds, effects, stats) and **OUT** (what your network sends to it: wounds, effects, pull, erase, reveal), each from 0 to 4.
- Hold **V** and look at a bearer: a link card appears under the crosshair. **Wheel** sets IN, **sneak + wheel** sets OUT. Both at 0 pauses the link.
- The global "Siphon flow" and "Life share" settings are replaced by the per-link channels; Erase and Reveal can be paused per bearer.

### Living links
- A pulse runs along each cable in the seal's colour, following the channels: toward you, away from you, or both ways. Overloaded links turn red with sparks, incidents turn amber, fading seals flicker, dormant nodes glow grey.

### Smoother HUD
- Reticle timers and notifications are timed on your side: no more jerky steps, far fewer network updates.
- Network messages appear on an animated **sci-fi plate**, coloured by kind (alert, warning, info, network, success).

### Console
- New mouse console: hold V (or `/trigger zy.cfg set 4`) to open a panel of your seal in chat, press T and click a value. Seal icons switch channel.

### Origin screen
- ZyoN has its own selection-screen skin (Origins 1.53+), darker and easy to read. Other origins are untouched.

### Fixes
- Link Emitter recipes load again.
- The chat panel hint is readable, and the panel no longer prints twice.

Requires the **ZyoN - Resources** pack of the same version, Origins 1.53+ and Apoli 1.139+.
