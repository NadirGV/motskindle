"""Prépare cartes-X.json (lu par une Kindle) à partir de cartes exportées de la page.

Usage : python cartes.py DOSSIER X   (X = une lettre ; un fichier JSON par carte)
N'écrit rien si aucune carte n'est trouvée, pour ne jamais vider une liste par erreur.
"""
import json
import pathlib
import re
import sys


def lire(dossier):
    lus = []
    for f in pathlib.Path(dossier).rglob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        d = d.get("data", d) if isinstance(d, dict) else {}
        if not isinstance(d, dict) or not d.get("mot") or not d.get("sens"):
            continue
        paquet = " ".join(str(d.get("paquet") or "Vocabulaire").split())[:60]
        rang = d.get("rang") if isinstance(d.get("rang"), (int, float)) else 0
        lus.append((str(d.get("ajoute", "")), rang, str(d["mot"])[:200], str(d["sens"])[:400], paquet))
    paquets, noms, vus = {}, {}, set()
    for _, _, mot, sens, paquet in sorted(lus):
        cle = paquet.casefold()
        if (cle, mot.casefold()) in vus:
            continue
        vus.add((cle, mot.casefold()))
        noms.setdefault(cle, paquet)
        paquets.setdefault(cle, []).append({"front": mot, "back": sens})
    return [{"nom": noms[c], "cartes": cartes} for c, cartes in paquets.items()]


if __name__ == "__main__":
    lettre = sys.argv[2]
    if not re.fullmatch("[a-z]", lettre):
        sys.exit("La liste doit être une lettre minuscule.")
    sortie = pathlib.Path(__file__).with_name(f"cartes-{lettre}.json")
    paquets = lire(sys.argv[1])
    if not paquets:
        sys.exit("Aucune carte trouvée : fichier laissé tel quel.")
    total = sum(len(p["cartes"]) for p in paquets)
    texte = json.dumps({"paquets": paquets}, ensure_ascii=False, indent=1) + "\n"
    if sortie.exists() and sortie.read_text(encoding="utf-8") == texte:
        print(f"Inchangé : {total} cartes")
    else:
        sortie.write_text(texte, encoding="utf-8")
        print(f"Mis à jour : {total} cartes")
