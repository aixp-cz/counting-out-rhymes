#!/usr/bin/env python3
"""Porovná results.json (Python) s js_table.json (JavaScript): elimination, josephus survivor, addons."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
py = json.load(open("results/results.json", encoding="utf-8"))
js = json.load(open("results/js_table.json", encoding="utf-8"))
KEYS = {"S": "syllables", "B": "beats", "W": "words"}
total = bad = 0

def chk(label, a, b):
    global total, bad
    total += 1
    if a != b:
        bad += 1
        print("NESHODA", label, a, b)

for key, jk in KEYS.items():
    for rid, row in py["elimination"][key].items():
        for n, v in row.items():
            chk(("elim", key, rid, n), v, js[rid][jk]["out"][n])
    for rid, row in py["josephus"][key].items():
        for n, v in row.items():
            chk(("jos", key, rid, n), v["survivor"], js[rid][jk]["last"][n])
ja = js.get("_addons", {})
chk("addons rhymes", sorted(py["addons"]), sorted(ja))
for rid, ent in py["addons"].items():
    chk(("addons combos", rid), sorted(ent["combos"]), sorted(ja[rid]))
    for cid, ce in ent["combos"].items():
        for key, jk in KEYS.items():
            chk(("addon k", rid, cid, key), ce[key]["k"], ja[rid][cid][jk]["count"])
            for n, v in ce[key]["out"].items():
                chk(("addon out", rid, cid, key, n), v, ja[rid][cid][jk]["out"][n])
ps, js_s = py.get("soap", {}), js.get("_soap", {})
chk("soap fixed", ps.get("fixed"), js_s.get("fixed"))
chk("soap colors", [(c["nom"], c["acc"], c["syl"], c["letters"]) for c in ps.get("colors", [])],
    [(c["nom"], c["acc"], c["syl"], c["letters"]) for c in js_s.get("colors", [])])
for key, modes in ps.get("table", {}).items():
    for mode, ns in modes.items():
        for n, e in ns.items():
            j = js_s["table"][key][mode][n]
            for f in ("asked", "out", "reachable", "count", "self_colors", "can_save"):
                chk(("soap", key, mode, n, f), e[f], j[f])
print(f"Porovnáno hodnot: {total}, neshod: {bad}")
sys.exit(1 if bad else 0)
