#!/usr/bin/env python3
"""Kontrola data/rhymes.json: slabiky, doby, shoda marked x lines, samohlásky ve slabikách."""
import json, re, sys, os

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "rhymes.json")
with open(path, encoding="utf-8") as f:   # (c) validní UTF-8 JSON
    data = json.load(f)

VOWELS = set("aeiouyáéěíóúůýAEIOUYÁÉĚÍÓÚŮÝ")
SYLLABIC = set("rlmRLM")  # m: sedm, osm (se-dm, o-sm)


def plain(s):
    s = s.replace("·", "").replace("*", "").replace("_", " ")
    s = re.sub(r"[^\w\s]", "", s, flags=re.UNICODE).replace("_", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


def syllables(line):
    out = []
    for word in line.split():
        out.extend(word.split("·"))
    return out


errors = 0
ids = set()
print(f"{'id':24} {'slab/řádek':34} {'dob/řádek':24} slab dob  conf")
tot_s = tot_b = 0
for r in data["rhymes"]:
    rid = r["id"]
    if rid in ids:
        print("CHYBA duplicitní id", rid); errors += 1
    ids.add(rid)
    if not re.fullmatch(r"[a-z0-9-]+", rid):
        print("CHYBA id není ascii slug", rid); errors += 1
    if len(r["lines"]) != len(r["marked"]):
        print(f"CHYBA {rid}: počet řádků lines/marked"); errors += 1
        continue
    if r["confidence"] not in ("high", "medium", "low"):
        print(f"CHYBA {rid}: confidence"); errors += 1
    sl, bl = [], []
    for i, (ln, mk) in enumerate(zip(r["lines"], r["marked"]), 1):
        if plain(ln) != plain(mk):                      # (a)
            print(f"CHYBA {rid} ř.{i}: text nesedí\n   lines : {plain(ln)}\n   marked: {plain(mk)}"); errors += 1
        syls = syllables(mk)
        for s in syls:                                  # (b)
            core = s.replace("*", "").replace("_", "")
            core = re.sub(r"[^\w]", "", core)
            if not any(c in VOWELS or c in SYLLABIC for c in core):
                print(f"CHYBA {rid} ř.{i}: slabika bez samohlásky: '{s}'"); errors += 1
        sl.append(len(syls))
        bl.append(mk.count("*"))
        if not mk.startswith("*") and not re.match(r"^\S+ ", mk) :
            pass
    ts, tb = sum(sl), sum(bl)
    tot_s += ts; tot_b += tb
    print(f"{rid:24} {'+'.join(map(str, sl)):34} {'+'.join(map(str, bl)):24} {ts:4} {tb:3}  {r['confidence']}")
    if r["tail"] is not None and not {"type", "prompt", "note"} <= set(r["tail"]):
        print(f"CHYBA {rid}: tail bez type/prompt/note"); errors += 1
    for k in ("title", "source", "source_note"):
        if not r.get(k):
            print(f"CHYBA {rid}: chybí {k}"); errors += 1

print(f"\nŘíkadel: {len(data['rhymes'])}, slabik celkem {tot_s}, dob celkem {tot_b}")
print("OK" if not errors else f"CHYB: {errors}")
sys.exit(1 if errors else 0)
