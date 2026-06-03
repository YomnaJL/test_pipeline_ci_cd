"""
utils.py - Fonctions utilitaires générales
"""


def add(a: float, b: float) -> float:
    """Retourne la somme de a et b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Retourne la différence de a et b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Retourne le produit de a et b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Retourne la division de a par b. Lève une exception si b == 0."""
    if b == 0:
        raise ValueError("Division par zéro impossible.")
    return a / b


def is_palindrome(s: str) -> bool:
    """Retourne True si la chaîne s est un palindrome (insensible à la casse)."""
    cleaned = s.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def flatten(nested: list) -> list:
    """Aplatit une liste imbriquée en une liste simple."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
