"""
file_handler.py - Lecture et écriture de fichiers CSV et JSON
"""
import csv
import json
from pathlib import Path
from typing import List, Dict, Any


def read_json(filepath: str) -> Any:
    """Lit un fichier JSON et retourne son contenu."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {filepath}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(data: Any, filepath: str, indent: int = 2) -> None:
    """Écrit des données dans un fichier JSON."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)


def read_csv(filepath: str) -> List[Dict[str, str]]:
    """Lit un fichier CSV et retourne une liste de dicts."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {filepath}")
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(data: List[Dict], filepath: str) -> None:
    """Écrit une liste de dicts dans un fichier CSV."""
    if not data:
        raise ValueError("Aucune donnée à écrire.")
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
