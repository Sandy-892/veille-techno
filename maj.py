"""Crée resumes.json à partir de l'export de la page Claude (un résumé JSON par ligne).
Utilisation : py maj.py export.txt"""
import json
import sys

CHAMPS = ("titre", "theme", "date", "texte", "lien", "cree")
resumes = []
with open(sys.argv[1], encoding="utf-8") as f:
    for ligne in f:
        ligne = ligne.strip()
        if not ligne.startswith("{"):
            continue
        doc = json.loads(ligne)
        if "id" in doc and doc.get("data", {}).get("titre"):
            resumes.append({"id": doc["id"], **{c: doc["data"].get(c, "") for c in CHAMPS}})

if not resumes:
    sys.exit("Aucun résumé trouvé : resumes.json n'est pas modifié.")
resumes.sort(key=lambda r: (str(r["date"]), r["cree"] or 0), reverse=True)
with open("resumes.json", "w", encoding="utf-8") as f:
    json.dump(resumes, f, ensure_ascii=False, indent=1)
print(len(resumes), "résumés")
