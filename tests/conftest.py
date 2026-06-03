"""
tests/conftest.py - Configuration globale de pytest
"""
import sys
from pathlib import Path

# Ajoute le dossier racine au PYTHONPATH pour que les imports fonctionnent
sys.path.insert(0, str(Path(__file__).parent.parent))
