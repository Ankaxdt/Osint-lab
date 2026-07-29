"""Génération de rapports OSINT au format Markdown.

Structure alignée sur le gabarit habituel du service :
INFORMATION / CONTEXTE / RECHERCHES / OBSERVATION / RENSEIGNEMENT / SOURCES.
"""
from __future__ import annotations

from datetime import datetime

SECTIONS = ["INFORMATION", "CONTEXTE", "RECHERCHES", "OBSERVATION", "RENSEIGNEMENT", "SOURCES"]


def build_report(titre: str, contenu: dict) -> str:
    """Construit un rapport Markdown structuré.

    `contenu` est un dict dont les clés correspondent (idéalement) aux
    sections listées dans SECTIONS. Une section absente ou vide est
    simplement omise du rapport final.
    """
    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    lignes = [f"# {titre}", "", f"*Généré le {date}*", ""]
    for section in SECTIONS:
        valeur = contenu.get(section)
        if not valeur:
            continue
        lignes.append(f"## {section}")
        lignes.append("")
        if isinstance(valeur, (list, tuple)):
            for item in valeur:
                lignes.append(f"- {item}")
        else:
            lignes.append(str(valeur))
        lignes.append("")
    return "\n".join(lignes)


def save_report(markdown: str, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(markdown)
