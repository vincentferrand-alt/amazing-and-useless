"""Refait trouvailles.json, lu par la version publique, depuis un export de la base.

Usage : python3 outils/exporter.py export.txt
L'export contient une fiche par ligne : {"id": "...", "data": {...}}.
Les fiches marquées « prive » sont toujours laissées de côté.
"""
import json, pathlib, sys

fiches = []
for ligne in pathlib.Path(sys.argv[1]).read_text("utf-8").splitlines():
    try:
        d = json.loads(ligne)
    except ValueError:
        continue
    if isinstance(d, dict) and d.get("id") and d.get("data", {}).get("titre") and not d["data"].get("prive"):
        fiches.append({"id": d["id"], **d["data"]})
if not fiches:
    sys.exit("Aucune fiche publique trouvée : trouvailles.json n'est pas modifié.")
fiches.sort(key=lambda f: f["id"])
sortie = pathlib.Path(__file__).resolve().parent.parent / "trouvailles.json"
sortie.write_text(json.dumps(fiches, ensure_ascii=False, indent=1), "utf-8")
print(len(fiches), "fiches publiques")
