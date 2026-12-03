"""Copie dans sounds/ les enregistrements xeno-canto utilisés par index.html (fichiers d'origine, non modifiés),
et écrit sounds/CREDITS.md avec l'auteur et la licence de chaque son.
Les fichiers déjà présents ne sont pas retéléchargés."""
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "sounds"
OUT.mkdir(exist_ok=True)

line = next(l for l in (ROOT / "index.html").read_text(encoding="utf-8").splitlines() if l.startswith("const DATA = "))
data = json.loads(line[len("const DATA = "):].rstrip().rstrip(";"))


def safe_url(u):
    # encode les caractères non ASCII sans toucher aux %XX déjà présents
    p = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(p.path, safe="/%@+,()-._~!$&'*;="), p.query, ""))


def fetch(url, dest):
    for attempt in range(4):
        try:
            req = urllib.request.Request(safe_url(url), headers={"User-Agent": "orthoptera-revision/1.0 (github.com/thibautbazatolle-bit/orthoptera)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                body = r.read()
            if not (body[:3] == b"ID3" or body[:1] == b"\xff"):
                raise ValueError("pas un fichier mp3")
            tmp = dest.with_suffix(".part")
            tmp.write_bytes(body)
            tmp.replace(dest)
            return True
        except Exception as e:  # noqa: BLE001
            print(f"  essai {attempt + 1} échoué : {e}", flush=True)
            time.sleep(5 * (attempt + 1))
    return False


failed = []
credits = ["# Crédits des enregistrements", "",
           "Copies non modifiées d'enregistrements publiés sur [xeno-canto.org](https://xeno-canto.org), "
           "utilisées à des fins non commerciales pour l'apprentissage. Chaque son reste sous la licence choisie par son auteur.", "",
           "| Fichier | Espèce | Auteur | Licence | Source |", "|---|---|---|---|---|"]
for sp in data:
    for rec in sp.get("recs", []):
        name = f"XC{rec['id']}.mp3"
        dest = OUT / name
        if not dest.exists():
            print(f"téléchargement {name} ({sp['sci']})", flush=True)
            if not fetch(rec["src"], dest):
                failed.append(name)
        credits.append(f"| {name} | *{sp['sci']}* | {rec.get('rec', '')} | [{rec.get('licName', '')}]({rec.get('lic', '')}) | https://xeno-canto.org/{rec['id']} |")

(OUT / "CREDITS.md").write_text("\n".join(credits) + "\n", encoding="utf-8")
total = sum(f.stat().st_size for f in OUT.glob("*.mp3"))
print(f"{len(list(OUT.glob('*.mp3')))} sons, {total / 1e6:.1f} Mo ; échecs : {failed or 'aucun'}")
big = [f.name for f in OUT.glob("*.mp3") if f.stat().st_size > 19_000_000]
if big:
    print("::warning::fichiers > 19 Mo (non servis par jsDelivr, le secours xeno-canto sera utilisé) : " + ", ".join(big))
sys.exit(0)
