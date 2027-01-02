"""Build the datapack zip. With Apoli 1.142+ a data pack's assets/ folder is loaded as an always-on resource pack,
and the datapack folder holds both data/ and assets/: it works alone, and ZyoN - Resources stays optional
(the same files, see build_resourcepack.py, so having both changes nothing).
Usage: python build_datapack.py <datapack dir> <out.zip>"""
import os, sys, zipfile
dp, out = sys.argv[1:3]
SKIP = ("desktop.ini", "Thumbs.db", ".DS_Store")
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for d, ds, fs in os.walk(dp):
        ds.sort()
        for f in sorted(fs):
            if f in SKIP: continue
            p = os.path.join(d, f); z.write(p, os.path.relpath(p, dp).replace(os.sep, "/")); n += 1
print(os.path.basename(out), n, "files", os.path.getsize(out) // 1024, "KB")
