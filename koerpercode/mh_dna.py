#!/usr/bin/env python3
"""Liest MyHeritage-Rohdaten lokal und zeigt eine kleine, vorsichtige Auswertung.
Nichts wird hochgeladen. Aufruf: python3 mh_dna.py datei.csv [--mit-sensiblen]"""
import csv, json, sys, zipfile, io, pathlib

def open_text(path):
    p = pathlib.Path(path)
    if p.suffix == ".zip":
        z = zipfile.ZipFile(p)
        name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
        return io.TextIOWrapper(z.open(name), encoding="utf-8")
    return open(p, encoding="utf-8")

def parse(path, wanted=None):
    """Gibt {rsid: genotyp} zurück. Kommentarzeilen (#) werden übersprungen."""
    out = {}
    with open_text(path) as f:
        lines = (l for l in f if l.strip() and not l.startswith("#"))
        for row in csv.reader(lines):
            if not row or row[0].upper() == "RSID":
                continue
            rsid, geno = row[0].strip().lower(), row[3].strip().upper()
            if wanted is None or rsid in wanted:
                out[rsid] = geno
    return out

def report(path, with_sensitive=False):
    snps = json.load(open(pathlib.Path(__file__).with_name("snps.json"), encoding="utf-8"))
    use = {k: v for k, v in snps.items() if with_sensitive or not v["sensitive"]}
    data = parse(path, set(use))
    lines = ["KÖRPERCODE – DNA-Hinweise (keine Diagnose, kein Arzt-Ersatz)", ""]
    missing = []
    for rsid, s in use.items():
        g = data.get(rsid)
        if not g or g in ("--", "00"):
            missing.append(f"{s['gene']} {rsid}")
            continue
        text = s["map"].get(g, f"Genotyp {g} nicht eingeordnet")
        lines += [f"{s['topic']} ({s['gene']}, {rsid}): {g}",
                  f"  Befund: {text}",
                  f"  Belastbarkeit: {s['evidence']}",
                  f"  Nächster Schritt: {s['todo']}", ""]
    if missing:
        lines.append("Nicht im Chip enthalten (fehlt, nicht „unauffällig“): " + ", ".join(missing))
    if not with_sensitive:
        lines.append("Sensible Gene (z. B. APOE) sind aus. Aktivieren mit --mit-sensiblen.")
    return "\n".join(lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(report(sys.argv[1], "--mit-sensiblen" in sys.argv))
