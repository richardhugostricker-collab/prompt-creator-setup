#!/usr/bin/env python3
"""Contrôle un skill prompt-creator généré, puis crée son archive.

Usage : python verifier.py <dossier prompt-creator> [--zip <dossier de sortie>] [--interdits "Nom,Autre mot"]
Lecture seule sur le skill, aucune connexion réseau, bibliothèque standard seulement.
Code de sortie : 0 si tout est bon, 1 s'il reste une erreur.
"""
import argparse
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

MOTS_CONSEIL, MOTS_MAX = 1300, 1800
SENSIBLE = {
    "adresse mail": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "numéro de téléphone": r"(?<![\w/])(?:\+\d{1,3}[ .-]?|0)[1-9](?:[ .-]?\d{2}){4}(?!\d)",
    "clé ou jeton probable": r"\b(?:sk|ghp|gho|xox[abp]|AIza)[-_A-Za-z0-9]{16,}",
    "IBAN probable": r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,}\b",
    "identifiant de document probable": r"(?<![\w/-])(?=[\w-]*\d)(?=[\w-]*[a-z])(?=[\w-]*[A-Z])[\w-]{28,}(?![\w-])",
    "document privé (identifiant ou lien)": r"(?:docs|drive)\.google\.com/\S+|claude\.ai/(?:chat|artifact)/\S+",
}


def sans_accent(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))


def fichiers_du_skill(dossier: Path):
    """Tout sauf fichiers cachés, caches et anciennes archives."""
    for f in sorted(dossier.rglob("*")):
        cache = any(p.startswith(".") or p == "__pycache__" for p in f.relative_to(dossier).parts)
        if f.is_file() and not cache and f.suffix not in (".zip", ".skill"):
            yield f


def controler(dossier: Path, interdits=()):
    erreurs, alertes = [], []
    skill = dossier / "SKILL.md"
    if not skill.is_file():
        return [f"SKILL.md introuvable dans {dossier}"], []
    texte = skill.read_text(encoding="utf-8")
    entete = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", texte, re.S)
    if not entete:
        erreurs.append("en-tête YAML absent (--- name, description ---)")
    else:
        nom = re.search(r"^name:\s*[\"']?([^\"'\n]+)", entete[1], re.M)
        desc = re.search(r"^description:\s*(.+)$", entete[1], re.M)
        if not nom or not re.fullmatch(r"[a-z0-9-]{1,64}", nom[1].strip()):
            erreurs.append("name : minuscules, chiffres et tirets seulement")
        elif nom[1].strip() != dossier.resolve().name:
            erreurs.append(f"le dossier doit s'appeler « {nom[1].strip()} »")
        if not desc:
            erreurs.append("description absente")
        else:
            valeur = desc[1].strip()
            if len(valeur.strip("\"'")) > 1024:
                erreurs.append("description de plus de 1024 caractères")
            if re.search(r"[<>]", valeur):
                erreurs.append("description : retirer les chevrons < >")
            if valeur[0] not in "\"'" and ": " in valeur:
                erreurs.append("description contenant « : » : la mettre entre guillemets")
            if valeur[0] == '"' and '"' in valeur[1:-1].replace('\\"', ""):
                erreurs.append("description : guillemets doubles à l'intérieur")
    mots = len([m for m in texte.split() if re.search(r"\w", m)])
    if mots > MOTS_MAX:
        erreurs.append(f"SKILL.md : {mots} mots, maximum {MOTS_MAX}")
    elif mots > MOTS_CONSEIL:
        alertes.append(f"SKILL.md : {mots} mots, viser {MOTS_CONSEIL}")

    autres = [f for f in dossier.rglob("SKILL*.md") if f != skill]
    if autres:
        erreurs.append(f"un seul SKILL.md permis, retirer {autres[0].relative_to(dossier).as_posix()}")

    for fichier in fichiers_du_skill(dossier):
        nom_court = fichier.relative_to(dossier).as_posix()
        try:
            contenu = fichier.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            alertes.append(f"{nom_court} : fichier non lisible en texte, à vérifier à l'œil")
            contenu = ""
        for champ in re.findall(r"\[\[.*?\]\]", contenu, re.S):
            erreurs.append(f"{nom_court} : champ à remplir {champ[:60]}")
        if "<!--" in contenu:
            erreurs.append(f"{nom_court} : commentaire du gabarit à retirer")
        for mot in interdits:
            # sans accents, pluriel compris, dans le texte et le nom du fichier
            if re.search(rf"(?<!\w){re.escape(sans_accent(mot))}[sx]?(?!\w)", sans_accent(nom_court.replace("_", " ") + "\n" + contenu)):
                erreurs.append(f"{nom_court} : contient « {mot} »")
        for quoi, motif in SENSIBLE.items():
            for trouve in re.finditer(motif, contenu):
                ligne = contenu.count("\n", 0, trouve.start()) + 1
                alertes.append(f"{nom_court}, ligne {ligne} : {quoi}, à vérifier")
        for renvoi in re.findall(r"`((?:references|assets|scripts)/[\w./-]+\.\w+)`", contenu):
            if not (dossier / renvoi).is_file():
                erreurs.append(f"{nom_court} : renvoi cassé vers {renvoi}")
    for fichier in (dossier / "references").rglob("*.md") if (dossier / "references").is_dir() else []:
        if fichier.name not in texte:
            alertes.append(f"{fichier.relative_to(dossier).as_posix()} n'est cité nulle part dans SKILL.md")
    return erreurs, alertes


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dossier", type=Path)
    p.add_argument("--zip", type=Path, metavar="SORTIE")
    p.add_argument("--interdits", default="", metavar="MOTS", help="mots qui ne doivent pas apparaître, séparés par des virgules")
    a = p.parse_args()
    erreurs, alertes = controler(a.dossier, [m.strip() for m in a.interdits.split(",") if m.strip()])
    for e in erreurs:
        print("ERREUR ", e)
    for w in alertes:
        print("ALERTE ", w)
    if erreurs:
        print(f"\n{len(erreurs)} erreur(s) à corriger.")
        return 1
    print("\nAucune erreur." + (" Relis les alertes avec la personne." if alertes else ""))
    if a.zip:
        a.zip.mkdir(parents=True, exist_ok=True)
        cible = a.zip / f"{a.dossier.resolve().name}.zip"
        racine = a.dossier.resolve()
        with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED) as z:
            for f in fichiers_du_skill(racine):
                z.write(f, f"{racine.name}/{f.relative_to(racine).as_posix()}")
        print("Archive :", cible)
    return 0


if __name__ == "__main__":
    sys.exit(main())
