#!/usr/bin/env python3
"""Analyza ceskych rozpocitadel: kam padne vypadnuti pri poctu slabik / dob.
Pouziti: python analyze.py [cesta/k/rhymes.json]
"""
import sys, os, json, time
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

NS = list(range(2, 11))        # n = 2..10
NS38 = list(range(3, 9))       # n = 3..8
METRICS = [("S", "slabiky"), ("B", "doby"), ("W", "slova")]
BRUTE_LIMIT_REP = 6
TIME_BUDGET = 60.0


# ---------------------------------------------------------------- parsing
def count_syllables(marked):
    s = 0
    for line in marked:
        for tok in line.split():
            tok = tok.split("_")[-1]          # predlozka pred '_' se nepocita
            tok = tok.replace("*", "")
            s += sum(1 for p in tok.split("·") if p)
    return s


def count_beats(marked):
    return sum(line.count("*") for line in marked)


def count_words(marked):
    return sum(len(line.split()) for line in marked)


def load(path):
    if not os.path.exists(path):
        fb = os.path.join(os.path.dirname(path) or ".", "sample.json")
        print(f"VAROVANI: {path} neexistuje, pouzivam {fb}", file=sys.stderr)
        path = fb
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = []
    for r in data["rhymes"]:
        m = r.get("marked") or []
        out.append({"id": r["id"], "title": r.get("title", r["id"]),
                    "S": count_syllables(m), "B": count_beats(m), "W": count_words(m),
                    "addons": [{"id": a["id"], "label": a.get("label", a["id"]),
                                "S": count_syllables(a.get("marked") or []),
                                "B": count_beats(a.get("marked") or []),
                                "W": count_words(a.get("marked") or [])}
                               for a in (r.get("addons") or [])]})
    return out, path


# ---------------------------------------------------------------- model
def elim_formula(k, n):
    return ((k - 1) % n) + 1


def elim_sim(k, n):
    pos = 1                      # prvni ukazani na pozici 1
    for _ in range(k - 1):       # dalsi ukazani po jednom, po smeru
        pos = pos % n + 1
    return pos


def elim(k, n):
    a, b = elim_formula(k, n), elim_sim(k, n)
    assert a == b, (k, n, a, b)
    return a


def jos_sim(n, k):
    """Josephus simulaci seznamem; vraci (zbyvajici puvodni pozice 1-based, poradi vyrazeni)."""
    kids = list(range(1, n + 1))
    idx = 0
    order = []
    while len(kids) > 1:
        idx = (idx + k - 1) % len(kids)
        order.append(kids.pop(idx))      # dalsi zacina od ditete za vyrazenym (stejny index)
        idx %= len(kids)
    return kids[0], order


def jos_rec(n, k):
    j = 0
    for m in range(2, n + 1):
        j = (j + k) % m
    return j + 1


def josephus(n, k):
    a, order = jos_sim(n, k)
    b = jos_rec(n, k)
    assert a == b, (n, k, a, b)
    return a, order


# ---------------------------------------------------------------- set cover
def popcount(x):
    return bin(x).count("1")


def prune_masks(named):
    """named: list (name, mask). Seskupi stejne masky, odstrani dominovane."""
    groups = {}
    for nm, m in named:
        if m:
            groups.setdefault(m, []).append(nm)
    ms = list(groups)
    keep = [m for m in ms if not any(o != m and (m & o) == m for o in ms)]
    return {m: groups[m] for m in keep}


def exact_cover(named, target, maxsize):
    """Presny set cover (iterativni prohlubovani, vetveni na prvnim nepokrytem prvku).
    Vraci (seznam jmen, 'ok'|'zadne<=maxsize'|'timeout')."""
    groups = prune_masks(named)
    masks = sorted(groups, key=popcount, reverse=True)
    if not masks:
        return None, "zadne"
    biggest = popcount(masks[0])
    deadline = time.time() + TIME_BUDGET
    class TO(Exception):
        pass

    def dfs(cov, chosen, limit):
        if time.time() > deadline:
            raise TO
        rest = target & ~cov
        if not rest:
            return list(chosen)
        left = limit - len(chosen)
        if left == 0 or popcount(rest) > left * biggest:
            return None
        low = rest & -rest
        for m in masks:
            if m & low:
                chosen.append(m)
                r = dfs(cov | m, chosen, limit)
                chosen.pop()
                if r is not None:
                    return r
        return None

    try:
        for limit in range(1, maxsize + 1):
            r = dfs(0, [], limit)
            if r is not None:
                return [groups[m][0] for m in r], "ok"
    except TO:
        return None, "timeout"
    return None, f"zadne<={maxsize}"


def greedy_cover(named, target):
    cov = 0
    chosen = []
    while target & ~cov:
        nm, m = max(named, key=lambda x: popcount(x[1] & ~cov & target))
        if not (m & ~cov & target):
            break
        chosen.append(nm)
        cov |= m
    return chosen


# ---------------------------------------------------------------- helpers
def md_table(headers, rows):
    out = ["| " + " | ".join(str(h) for h in headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join("data", "rhymes.json")
    rhymes, used = load(path)
    R = {r["id"]: r for r in rhymes}
    ids = [r["id"] for r in rhymes]
    title = lambda i: R[i]["title"]
    valid = lambda i, key: R[i][key] >= 1
    res = {"source": used, "rhymes": rhymes}

    # a) prehled
    res["overview"] = [{"id": r["id"], "title": r["title"], "S": r["S"], "B": r["B"], "W": r["W"],
                        "S_mod": {n: r["S"] % n for n in NS},
                        "B_mod": {n: r["B"] % n for n in NS},
                        "W_mod": {n: r["W"] % n for n in NS}} for r in rhymes]

    # b) tabulky vypadnuti
    elim_tab = {key: {i: {n: (elim(R[i][key], n) if valid(i, key) else None) for n in NS} for i in ids}
                for key, _ in METRICS}
    res["elimination"] = elim_tab

    # c) robustni
    robust = [{"id": i, "n": n, "S": R[i]["S"], "B": R[i]["B"], "W": R[i]["W"], "pos": elim_tab["S"][i][n]}
              for i in ids for n in NS
              if valid(i, "S") and valid(i, "B") and (R[i]["S"] - R[i]["B"]) % n == 0]
    for x in robust:
        assert elim_tab["S"][x["id"]][x["n"]] == elim_tab["B"][x["id"]][x["n"]]
    res["robust"] = robust
    robust_all = [x for x in robust if valid(x["id"], "W")
                  and elim_tab["W"][x["id"]][x["n"]] == x["pos"]]
    res["robust_all"] = robust_all

    # d) rozpocitavajici sam
    self_hits = {key: {"od_sebe": {}, "od_souseda": {}} for key, _ in METRICS}
    for key, _ in METRICS:
        for i in ids:
            if not valid(i, key):
                continue
            self_hits[key]["od_sebe"][i] = [n for n in NS if elim_tab[key][i][n] == 1]
            self_hits[key]["od_souseda"][i] = [n for n in NS if elim_tab[key][i][n] == n]
    summary = {}
    exp = sum(1 / n for n in NS38) / len(NS38)
    for key, _ in METRICS:
        for var, ref in (("od_sebe", lambda n: 1), ("od_souseda", lambda n: n)):
            cases = [(i, n) for i in ids if valid(i, key) for n in NS38]
            hits = sum(1 for i, n in cases if elim_tab[key][i][n] == ref(n))
            summary[f"{key}_{var}"] = {"cases": len(cases), "hits": hits,
                                        "share": hits / len(cases) if cases else None,
                                        "expected": exp}
    res["self_elimination"] = {"per_rhyme": self_hits, "summary": summary, "expected_mean_1_over_n": exp}

    # e) pokryti
    def pos_mask(i, key, n):
        return 1 << (elim_tab[key][i][n] - 1) if valid(i, key) else 0

    cover = {}
    COMBOS = [("SB", "slabiky nebo doby"), ("SBW", "slabiky, doby nebo slova")]
    for n in NS:
        full = (1 << n) - 1
        entry = {}
        for key, _ in METRICS + COMBOS:
            named = []
            for i in ids:
                if key in ("SB", "SBW"):
                    m = pos_mask(i, "S", n) | pos_mask(i, "B", n)
                    if key == "SBW":
                        m |= pos_mask(i, "W", n)
                else:
                    m = pos_mask(i, key, n)
                named.append((i, m))
            union = 0
            for _, m in named:
                union |= m
            reach = [p + 1 for p in range(n) if union >> p & 1]
            miss = [p for p in range(1, n + 1) if p not in reach]
            sol, st = exact_cover(named, union, n)
            entry[key] = {"reachable": reach, "unreachable": miss,
                          "min_size": len(sol) if sol else None, "example": sol, "status": st,
                          "full_coverable": not miss}
        cover[n] = entry
    res["coverage"] = cover

    # f) repertoar pres vsechna n=3..8
    def rep_mask(i, key):
        m = 0
        off = 0
        for n in NS38:
            if key in ("SB", "SBW"):
                b = pos_mask(i, "S", n) | pos_mask(i, "B", n)
                if key == "SBW":
                    b |= pos_mask(i, "W", n)
            else:
                b = pos_mask(i, key, n)
            m |= b << off
            off += n
        return m

    rep = {}
    for key in ("S", "B", "W", "SB", "SBW"):
        named = [(i, rep_mask(i, key)) for i in ids]
        union = 0
        for _, m in named:
            union |= m
        total = sum(NS38)
        missing = total - popcount(union)
        sol, st = exact_cover(named, union, BRUTE_LIMIT_REP)
        if sol:
            rep[key] = {"method": "presne (hrubou silou)", "size": len(sol), "set": sol,
                        "uncovered_unreachable_elements": missing}
        else:
            g = greedy_cover(named, union)
            rep[key] = {"method": f"hladove (horni mez; presne <= {BRUTE_LIMIT_REP} nenalezeno/{st})",
                        "size": len(g), "set": g, "uncovered_unreachable_elements": missing}
    res["repertoire"] = rep

    # g) spravedlnost
    fair = {}
    for key, _ in METRICS:
        fair[key] = {}
        for i in ids:
            if not valid(i, key):
                continue
            es = {n: elim_tab[key][i][n] for n in NS38}
            fair[key][i] = {"elim": es,
                            "offset_from_counter_od_sebe": {n: es[n] - 1 for n in NS38},
                            "offset_from_counter_od_souseda": {n: (es[n] - n) % n for n in NS38},
                            "self_od_sebe": sum(1 for n in NS38 if es[n] == 1),
                            "self_od_souseda": sum(1 for n in NS38 if es[n] == n)}
    never = [k for k in range(1, 61)
             if all(elim_formula(k, n) not in (1, n) for n in NS38)]
    never_rh = {k: [(i, key) for i in ids for key, _ in METRICS if valid(i, key) and R[i][key] == k]
                for k in never}
    res["fairness"] = {"per_rhyme": fair, "never_self_k": never,
                       "never_self_rhymes": {str(k): v for k, v in never_rh.items()}}

    # h) histogram
    res["histogram"] = {key: dict(sorted(Counter(R[i][key] for i in ids).items())) for key, _ in METRICS}

    # i) Josef
    jos = {}
    for key, _ in METRICS:
        jos[key] = {}
        for i in ids:
            if not valid(i, key):
                continue
            jos[key][i] = {}
            for n in NS38:
                last, order = josephus(n, R[i][key])
                jos[key][i][n] = {"survivor": last, "order": order}
    res["josephus"] = jos

    # j) dovetky
    from itertools import combinations
    addons = {}
    for i in ids:
        ad = R[i]["addons"]
        if not ad:
            continue
        combos = []
        for sz in range(len(ad) + 1):
            for c in combinations(range(len(ad)), sz):
                combos.append(c)
        entry = {"addons": [{"id": a["id"], "label": a["label"], "S": a["S"], "B": a["B"], "W": a["W"]} for a in ad],
                 "combos": {}, "reachable": {key: {} for key, _ in METRICS}}
        for c in combos:
            cid = "+".join(ad[x]["id"] for x in c) or "zaklad"
            ce = {"label": " + ".join(ad[x]["label"] for x in c) or "bez dovětku"}
            for key, _ in METRICS:
                k = R[i][key] + sum(ad[x][key] for x in c)
                ce[key] = {"k": k, "out": {n: elim(k, n) for n in NS}}
            entry["combos"][cid] = ce
        for key, _ in METRICS:
            for n in NS:
                pos = sorted({ce[key]["out"][n] for ce in entry["combos"].values()})
                entry["reachable"][key][n] = {"positions": pos, "count": len(pos), "of": n}
        addons[i] = entry
    res["addons"] = addons

    # k) Plave mydlo: odpovida dite na pozici a, barva se odpocitava od dalsiho
    SOAP_COLORS = [("bílá", "bílou", 2), ("černá", "černou", 2), ("červená", "červenou", 3), ("modrá", "modrou", 2),
                   ("zelená", "zelenou", 3), ("žlutá", "žlutou", 2), ("hnědá", "hnědou", 2), ("šedá", "šedou", 2),
                   ("růžová", "růžovou", 3), ("fialová", "fialovou", 4), ("oranžová", "oranžovou", 4),
                   ("zlatá", "zlatou", 2), ("stříbrná", "stříbrnou", 3), ("tyrkysová", "tyrkysovou", 4),
                   ("béžová", "béžovou", 3)]
    import unicodedata
    soap_colors = [{"nom": a, "acc": b, "syl": c,
                    "letters": sum(1 for ch in unicodedata.normalize("NFC", b) if ch.isalpha())}
                   for a, b, c in SOAP_COLORS]

    def soap_sim(n, k, L):
        # simulace: kdo odpovida (k ukazani od pozice 1), pak L ukazani od dalsiho ditete
        pos = 1
        for _ in range(k - 1):
            pos = pos % n + 1
        asked = pos
        for _ in range(L):
            pos = pos % n + 1
        return asked, pos

    soap = {"fixed": {}, "colors": soap_colors, "table": {}}
    if "plave-mydlo" in R:
        for key, _ in METRICS:
            k = R["plave-mydlo"][key]
            soap["fixed"][key] = k
            soap["table"][key] = {}
            for mode, fld in (("slabiky", "syl"), ("pismena", "letters")):
                tm = {}
                for n in NS:
                    asked = ((k - 1) % n) + 1
                    out = {}
                    for c in soap_colors:
                        a2, o2 = soap_sim(n, k, c[fld])
                        assert a2 == asked
                        out[c["nom"]] = o2
                    reach = sorted(set(out.values()))
                    selfc = [c["nom"] for c in soap_colors if out[c["nom"]] == asked]
                    tm[n] = {"asked": asked, "out": out, "reachable": reach, "count": len(reach),
                             "self_colors": selfc, "can_save": len(selfc) < len(soap_colors)}
                soap["table"][key][mode] = tm
    res["soap"] = soap

    # 3) rucni kontrola: nezavisle overeni pro vsechna k a n
    for k in range(1, 200):
        for n in range(1, 30):
            assert elim_formula(k, n) == elim_sim(k, n)
            if n >= 1:
                jos_sim_res = jos_sim(n, k)[0]
                assert jos_sim_res == jos_rec(n, k)

    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "results.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)

    # ------------------------------------------------------------ markdown
    L = []
    L.append("# Rozpočítadla: kdo vypadne\n")
    L.append(f"Zdroj dat: `{used}`, počet říkadel: {len(rhymes)}. Model: n dětí v kruhu, první ukázání na pozici 1; "
             "délka k = počet slabik (S), dob (B) nebo slov (W); vypadne pozice ((k-1) mod n)+1.\n")
    L.append("## a) Přehled říkadel\n")
    hd = ["id", "název", "S", "B", "W"] + [f"S%{n}" for n in NS] + [f"B%{n}" for n in NS] + [f"W%{n}" for n in NS]
    L.append(md_table(hd, [[r["id"], r["title"], r["S"], r["B"], r["W"]] +
                           [r["S"] % n for n in NS] + [r["B"] % n for n in NS] + [r["W"] % n for n in NS] for r in rhymes]))
    L.append("\n## b) Která pozice vypadne\n")
    for key, nm in METRICS:
        L.append(f"### Metrika: {nm}\n")
        L.append(md_table(["říkadlo", "k"] + [f"n={n}" for n in NS],
                          [[title(i), R[i][key]] + [elim_tab[key][i][n] if elim_tab[key][i][n] else "-" for n in NS]
                           for i in ids]))
        L.append("")
    L.append("## c) Robustní případy (slabiky i doby ukážou na stejnou pozici, (S−B) dělitelné n)\n")
    if robust:
        L.append(md_table(["říkadlo", "n", "S", "B", "pozice"],
                          [[title(x["id"]), x["n"], x["S"], x["B"], x["pos"]] for x in robust]))
    else:
        L.append("Žádné.")
    L.append(f"\nCelkem {len(robust)} dvojic (říkadlo, n) z {len(ids) * len(NS)}.\n")
    L.append("## c2) Robustní případy ve všech třech metrikách (slabiky, doby i slova ukážou na stejnou pozici)\n")
    if robust_all:
        L.append(md_table(["říkadlo", "n", "S", "B", "W", "pozice"],
                          [[title(x["id"]), x["n"], x["S"], x["B"], x["W"], x["pos"]] for x in robust_all]))
    else:
        L.append("Žádné.")
    L.append(f"\nCelkem {len(robust_all)} dvojic (říkadlo, n) z {len(ids) * len(NS)} shodných ve všech třech metrikách (ze {len(robust)} shodných ve slabikách a dobách).\n")
    L.append("## d) Kdy rozpočítávající vyřadí sám sebe\n")
    for key, nm in METRICS:
        L.append(f"### Metrika: {nm}\n")
        L.append("Hodnoty n (2..10), při nichž vypadne rozpočítávající.\n")
        L.append(md_table(["říkadlo", "od sebe (poz. 1)", "od souseda (poz. n)"],
                          [[title(i),
                            ", ".join(map(str, self_hits[key]["od_sebe"][i])) or "-",
                            ", ".join(map(str, self_hits[key]["od_souseda"][i])) or "-"]
                           for i in ids if valid(i, key)]))
        L.append("")
    L.append(f"### Souhrn (říkadlo × n=3..8)\n\nOčekávání při náhodě: průměr 1/n přes n=3..8 = {exp:.3f}.\n")
    rows = []
    for key, nm in METRICS:
        for var, vn in (("od_sebe", "od sebe"), ("od_souseda", "od souseda")):
            s = summary[f"{key}_{var}"]
            sh = f"{s['share']:.3f}" if s["share"] is not None else "-"
            rows.append([nm, vn, s["hits"], s["cases"], sh, f"{exp:.3f}"])
    L.append(md_table(["metrika", "varianta", "zásahů", "případů", "podíl", "očekáváno"], rows))
    L.append("\n## e) Pokrytí pozic\n")
    L.append("Dosažitelné pozice = aspoň jedním říkadlem ze souboru. Min. počet = nejmenší množina říkadel, která zasáhne všechny "
             "dosažitelné pozice (přesné řešení). Varianta „volba“: říkadlo nabízí délky (S i B; SBW: S, B i W).\n")
    for key, nm in METRICS + [("SB", "volba slabiky/doby (stará dvojvolba)"), ("SBW", "volba slabiky/doby/slova")]:
        L.append(f"### {nm}\n")
        rows = []
        for n in NS:
            c = cover[n][key]
            ex = ", ".join(title(x) for x in c["example"]) if c["example"] else "-"
            rows.append([n, ", ".join(map(str, c["reachable"])),
                         ", ".join(map(str, c["unreachable"])) or "-",
                         c["min_size"] if c["min_size"] else "-", ex])
        L.append(md_table(["n", "dosažitelné", "nedosažitelné", "min. počet říkadel", "příklad množiny"], rows))
        L.append("")
    L.append("## f) Repertoár pro všechna n=3..8 současně\n")
    L.append("Prvky k pokrytí jsou dvojice (n, pozice); pokrývají se jen ty, které lze v souboru vůbec zasáhnout.\n")
    nm_map = {"S": "slabiky", "B": "doby", "W": "slova", "SB": "volba slabiky/doby (stará dvojvolba)", "SBW": "volba slabiky/doby/slova"}
    rows = [[nm_map[k], v["size"], v["method"], ", ".join(title(x) for x in v["set"]),
             v["uncovered_unreachable_elements"]] for k, v in rep.items()]
    L.append(md_table(["metrika", "velikost", "metoda", "množina", "nedosažitelných prvků (z 33)"], rows))
    L.append("\nPokud je metoda „hladově“, velikost je jen horní mez.\n")
    L.append("## g) Spravedlnost\n")
    for key, nm in METRICS:
        L.append(f"### {nm}: vyřazená pozice pro n=3..8\n")
        L.append(md_table(["říkadlo", "k"] + [f"n={n}" for n in NS38] + ["sám (od sebe)", "sám (od souseda)"],
                          [[title(i), R[i][key]] + [fair[key][i]["elim"][n] for n in NS38] +
                           [f"{fair[key][i]['self_od_sebe']}/6", f"{fair[key][i]['self_od_souseda']}/6"]
                           for i in ids if valid(i, key)]))
        L.append("\nVzdálenost vyřazeného od rozpočítávajícího (0 = on sám; od sebe: pozice−1, od souseda: (pozice−n) mod n):\n")
        L.append(md_table(["říkadlo"] + [f"n={n} (sebe/soused)" for n in NS38],
                          [[title(i)] + [f"{fair[key][i]['offset_from_counter_od_sebe'][n]}/"
                                         f"{fair[key][i]['offset_from_counter_od_souseda'][n]}" for n in NS38]
                           for i in ids if valid(i, key)]))
        L.append("")
    L.append("### Délky k (1..60), které při n=3..8 nikdy neukážou na pozici 1 ani n\n")
    if never:
        L.append(md_table(["k", "říkadla s touto délkou"],
                          [[k, ", ".join(f"{title(i)} ({ {'S': 'slabiky', 'B': 'doby', 'W': 'slova'}[key] })"
                                         for i, key in never_rh[k]) or "žádné"] for k in never]))
    else:
        L.append("Žádné takové k.")
    L.append("\n## h) Histogram délek\n")
    for key, nm in METRICS:
        h = res["histogram"][key]
        L.append(f"### {nm}\n")
        L.append(md_table(["délka", "počet říkadel", ""], [[k, v, "█" * v] for k, v in h.items()]))
        L.append("")
    L.append("## i) Josephus (původní pozice posledního zbylého)\n")
    L.append("Začíná se od pozice 1, po vyřazení od dalšího dítěte. Pořadí vyřazování je v `results.json`.\n")
    for key, nm in METRICS:
        L.append(f"### {nm}\n")
        L.append(md_table(["říkadlo", "k"] + [f"n={n}" for n in NS38],
                          [[title(i), R[i][key]] + [jos[key][i][n]["survivor"] for n in NS38]
                           for i in ids if valid(i, key)]))
        L.append("")
    L.append("## j) Dovětky\n")
    L.append("Děti prodlužují říkadlo dovětkem; délka k = délka základu + délky zvolených dovětků. Zde všechny podmnožiny dovětků (v pořadí, jak jsou v datech).\n")
    for i, ent in addons.items():
        L.append(f"### {title(i)}\n")
        L.append(md_table(["dovětek", "slabik", "dob", "slov"], [[a["label"], a["S"], a["B"], a["W"]] for a in ent["addons"]]))
        L.append("")
        for key, nm in METRICS:
            L.append(f"#### Metrika: {nm}\n")
            L.append(md_table(["varianta", "k"] + [f"n={n}" for n in NS],
                              [[ce["label"], ce[key]["k"]] + [ce[key]["out"][n] for n in NS]
                               for ce in ent["combos"].values()]))
            L.append("")
            L.append(f"Pozice dosažitelné jen tímto říkadlem s volbou dovětků ({nm}):\n")
            L.append(md_table(["n", "dosažitelné pozice", "kolik z n"],
                              [[n, ", ".join(map(str, ent["reachable"][key][n]["positions"])),
                                f"{ent['reachable'][key][n]['count']} z {n}"] for n in NS]))
            L.append("")
    if soap["table"]:
        L.append("## k) Plave mýdlo\n")
        L.append("Jediné říkadlo, u něhož výsledek určuje dítě, na které padne poslední slovo („…jakou barvu asi má?“): řekne barvu a ta se odpočítá od dalšího dítěte, buď po slabikách, nebo po písmenech (každé písmeno zvlášť, „ou“ = 2). Tázané dítě a = ((k−1) mod n)+1, vypadne pozice ((a−1+L) mod n)+1; tázaný vyřadí sám sebe právě když L je dělitelné n. Seznam 15 barev je náš výběr.\n")
        L.append(md_table(["barva", "akuzativ", "slabik", "písmen"], [[c["nom"], c["acc"], c["syl"], c["letters"]] for c in soap_colors]))
        L.append("")
        for key, nm in METRICS:
            L.append(f"### Pevná část: {nm} (k = {soap['fixed'][key]})\n")
            hdr = ["n", "tázaná pozice"]
            for mode, mn in (("slabiky", "slabikování"), ("pismena", "hláskování")):
                hdr += [f"{mn}: dosažitelné pozice", f"{mn}: kolik", f"{mn}: barvy → sám sebe"]
            rows = []
            for n in NS:
                row = [n, soap["table"][key]["slabiky"][n]["asked"]]
                for mode in ("slabiky", "pismena"):
                    e = soap["table"][key][mode][n]
                    row += [", ".join(map(str, e["reachable"])), f"{e['count']} z {n}",
                            (", ".join(e["self_colors"]) or "žádná") + ("" if e["can_save"] else " (vždy sám sebe)")]
                rows.append(row)
            L.append(md_table(hdr, rows))
            L.append("")
            for mode, mn in (("slabiky", "slabikování"), ("pismena", "hláskování")):
                L.append(f"Vypadlá pozice pro každou barvu, {mn}:\n")
                L.append(md_table(["barva"] + [f"n={n}" for n in NS],
                                  [[c["nom"]] + [soap["table"][key][mode][n]["out"][c["nom"]] for n in NS] for c in soap_colors]))
                L.append("")
    with open(os.path.join("results", "results.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"OK: {len(rhymes)} rikadel ze {used}; asserty prosly.")
    for i in ids:
        if i == "ententyky":
            print("Ententyky:", R[i]["S"], R[i]["B"], R[i]["W"],
                  {n: (elim_tab['S'][i][n], elim_tab['B'][i][n], elim_tab['W'][i][n]) for n in (2, 3, 4, 5, 6)})


if __name__ == "__main__":
    main()
