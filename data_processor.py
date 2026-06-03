"""
data_processor.py - Traitement et analyse de données
"""
from typing import List, Dict, Any


def filter_by_key(data: List[Dict], key: str, value: Any) -> List[Dict]:
    """Filtre une liste de dicts selon une clé/valeur."""
    return [item for item in data if item.get(key) == value]


def group_by(data: List[Dict], key: str) -> Dict[Any, List[Dict]]:
    """Groupe une liste de dicts par une clé donnée."""
    result: Dict[Any, List[Dict]] = {}
    for item in data:
        group_key = item.get(key)
        result.setdefault(group_key, []).append(item)
    return result


def compute_stats(numbers: List[float]) -> Dict[str, float]:
    """
    Calcule des statistiques de base sur une liste de nombres.
    Retourne min, max, moyenne et somme.
    """
    if not numbers:
        raise ValueError("La liste ne peut pas être vide.")
    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "sum": sum(numbers),
    }


def remove_duplicates(items: list) -> list:
    """Supprime les doublons en conservant l'ordre d'apparition."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def normalize(numbers: List[float]) -> List[float]:
    """Normalise une liste de nombres entre 0 et 1."""
    if not numbers:
        raise ValueError("La liste ne peut pas être vide.")
    min_val = min(numbers)
    max_val = max(numbers)
    if min_val == max_val:
        return [0.0] * len(numbers)
    return [(x - min_val) / (max_val - min_val) for x in numbers]
