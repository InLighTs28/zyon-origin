"""Build the separate ZyoN - Resources zip. The assets live in the datapack (datapack/assets/); only the
resource pack's own pack.mcmeta and pack.png are kept apart, in tools/resourcepack/.
Usage: python build_resourcepack.py <datapack dir> <out.zip>"""
import os, sys, zipfile
dp, out = sys.argv[1:3]
META = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resourcepack")
SKIP = ("desktop.ini", "Thumbs.db", ".DS_Store")
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in ("pack.mcmeta", "pack.png"): z.write(os.path.join(META, f), f); n += 1
    for d, ds, fs in os.walk(os.path.join(dp, "assets")):
        ds.sort()
        for f in sorted(fs):
            if f in SKIP: continue
            p = os.path.join(d, f); z.write(p, os.path.relpath(p, dp).replace(os.sep, "/")); n += 1
print(os.path.basename(out), n, "files", os.path.getsize(out) // 1024, "KB")
