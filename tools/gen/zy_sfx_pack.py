# ZyoN — SFX update: every sound cut from the author's 6 source files (Pixabay), mono Ogg for positional audio.
# Usage: python zy_sfx_pack.py <folder with the decoded mono wavs: plasma, laser, alarm, space, comp, os>
import sys, os, wave, shutil, subprocess, numpy as np

SRC = sys.argv[1]
OUT = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]\resourcepacks\ZyoN-RP\assets\zy\sounds"
TRASH = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]\_corbeille\sounds_synth"
FFMPEG = r"C:\Users\chris\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg.Shared_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build-shared\bin\ffmpeg.exe"
SR = 44100
_cache = {}
def src(n):
    if n not in _cache:
        w = wave.open(os.path.join(SRC, n + ".wav")); _cache[n] = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(float) / 32768
    return _cache[n]
# named segments (source, start s, end s)
SEG = {"L1": ("laser", 0.04, 0.45), "L2": ("laser", 1.10, 1.62), "L3": ("laser", 3.02, 3.56), "L4": ("laser", 4.94, 5.26),
       "L5": ("laser", 6.30, 6.80), "L6": ("laser", 6.82, 7.16), "L7": ("laser", 8.62, 9.62), "P": ("plasma", 0.61, 5.24),
       "A1": ("alarm", 0.06, 2.40), "A2": ("alarm", 4.40, 6.60), "S": ("space", 0.0, 13.37),
       "C1": ("comp", 0.12, 2.85), "C2": ("comp", 7.7, 10.21), "C3": ("comp", 15.28, 18.78), "C4a": ("comp", 22.84, 23.70),
       "C4b": ("comp", 23.72, 27.71), "C5": ("comp", 30.42, 33.09), "C6a": ("comp", 38.0, 39.15), "C6b": ("comp", 39.18, 41.0),
       "C7": ("comp", 45.58, 54.31), "O1": ("os", 0.06, 0.22), "O2": ("os", 0.22, 0.64), "O3": ("os", 0.64, 2.13),
       "O4": ("os", 2.6, 3.11), "O5": ("os", 3.34, 3.5), "O6": ("os", 3.5, 4.35), "O7": ("os", 4.92, 7.81)}

def cut(seg, off=0.0, length=None, pitch=1.0, rev=False, fade_out=0.04, peak=0.89):
    n, a, b = SEG[seg]; x = src(n)[int((a + off) * SR):int(b * SR)].copy()
    if rev: x = x[::-1].copy()
    if pitch != 1.0:   # resample = pitch + speed
        idx = np.arange(0, len(x) - 1, pitch); x = np.interp(idx, np.arange(len(x)), x)
    if length: x = x[:int(length * SR)]
    fi = int(0.003 * SR); x[:fi] *= np.linspace(0, 1, fi)
    fo = min(len(x) // 2, int(fade_out * SR)); x[-fo:] *= np.linspace(1, 0, fo)
    x = x - x.mean(); return x / (np.abs(x).max() + 1e-9) * peak

def mix(*parts):
    n = max(len(p) for p, _ in parts); out = np.zeros(n)
    for p, t in parts: i = int(t * SR); out[i:i + len(p)] += p[:max(0, n - i)]
    return out / (np.abs(out).max() + 1e-9) * 0.89

S = {
 # interface (OS blips)
 "click_003": cut("O1"), "click_004": cut("O5"),
 "tick_002": cut("O1", pitch=1.25, length=0.1, peak=0.7), "tick_004": cut("O5", pitch=1.15, peak=0.7),
 "select_004": cut("O4", length=0.25), "select_006": cut("O2", length=0.3),
 "select_007": cut("O4", pitch=1.12, length=0.25), "select_008": cut("O2", pitch=0.9, length=0.3),
 "switch_005": cut("O5", pitch=0.8), "switch_007": cut("O1", pitch=0.85),
 "drop_003": cut("L6", pitch=0.75, length=0.35),
 "ui_reward": cut("O7", length=1.6, fade_out=0.4), "ui_open": cut("O3", length=0.9, fade_out=0.25),
 "ui_close": cut("O3", pitch=0.85, length=0.7, rev=True, fade_out=0.05), "open_004": cut("O6", length=0.5, fade_out=0.15),
 "console_open": cut("O6", fade_out=0.2), "console_close": cut("O6", pitch=0.8, length=0.5, rev=True, fade_out=0.05),
 # seals
 "seal_place": mix((cut("C6a", fade_out=0.3), 0.0), (cut("O5", pitch=0.9, peak=0.5), 0.0)),
 "seal_charge": cut("P", length=1.1, fade_out=0.2),
 "seal_resist": cut("A1", off=0.55, length=0.4, pitch=0.85, fade_out=0.1),
 "seal_shatter": mix((cut("C4a", fade_out=0.3), 0.0), (cut("L7", pitch=0.8, peak=0.5, fade_out=0.3), 0.02)),
 "seal_dissolve": cut("C2", length=1.3, fade_out=0.6),
 # network
 "net_confirm": cut("O4", length=0.35, fade_out=0.1), "net_up": cut("O2", fade_out=0.1),
 "net_down": cut("O2", rev=True, pitch=0.9, fade_out=0.05), "net_surge": cut("P", off=0.3, length=2.2, fade_out=0.6),
 "net_hum": cut("S", off=0.5, length=1.6, fade_out=0.4, peak=0.6), "net_backlash": mix((cut("C4a", pitch=0.8, fade_out=0.3), 0.0), (cut("A1", off=0.55, length=0.3, pitch=0.7, peak=0.4), 0.05)),
 "net_burst": cut("C5", length=1.0, fade_out=0.35), "net_spike": cut("L4"),
 "net_warp": cut("C3", length=1.5, fade_out=0.5), "net_anchor": cut("C6b", length=0.9, fade_out=0.3),
 "net_boot": cut("C7", length=2.0, fade_out=0.6),
 # big moments
 "oath_break": cut("C1", fade_out=0.6), "tier_up": cut("O7", fade_out=0.6),
 "glitch_001": cut("C4b", off=0.2, length=0.3, pitch=1.2, fade_out=0.05),
 "glitch_003": cut("C4b", off=1.4, length=0.28, pitch=0.9, fade_out=0.05),
 "glitch_004": cut("O6", rev=True, length=0.3, pitch=1.3, fade_out=0.05),
 "alert_critical": cut("A1", length=1.2, fade_out=0.15), "alert_drift": cut("A2", pitch=0.85, length=1.2, fade_out=0.3),
 "alert_intrusion": cut("A2", length=1.0, pitch=1.15, fade_out=0.15),
 # emitter / sigilite
 "emitter_fire": cut("L3"), "emitter_ready": cut("O5", pitch=1.3, peak=0.7), "emitter_hit": mix((cut("L1", pitch=0.8), 0.0), (cut("C6a", length=0.4, peak=0.5, fade_out=0.2), 0.0)),
 "sigilite_find": cut("O7", off=0.9, length=0.9, pitch=1.1, fade_out=0.3),
}
os.makedirs(TRASH, exist_ok=True)
tmp = os.path.join(SRC, "out"); os.makedirs(tmp, exist_ok=True)
existing = {f[:-4] for f in os.listdir(OUT) if f.endswith(".ogg")}
missing = existing - set(S)
for k, x in S.items():
    o = os.path.join(OUT, k + ".ogg")
    if os.path.exists(o) and not os.path.exists(os.path.join(TRASH, k + ".ogg")): shutil.copy2(o, os.path.join(TRASH, k + ".ogg"))
    wpath = os.path.join(tmp, k + ".wav"); w = wave.open(wpath, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
    subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", wpath, "-ac", "1", "-c:a", "libvorbis", "-q:a", "5", o], check=True)
print("written", len(S), "| not covered:", sorted(missing))
