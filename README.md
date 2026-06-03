# Python Project Template

Structure claire avec modules Python et tests associés.

## 📁 Structure

```
project/
├── utils.py            # Fonctions utilitaires (math, chaînes, listes)
├── data_processor.py   # Traitement et analyse de données
├── file_handler.py     # Lecture/écriture JSON et CSV
├── requirements.txt    # Dépendances
└── tests/
    ├── conftest.py             # Configuration pytest
    ├── test_utils.py           # Tests pour utils.py
    ├── test_data_processor.py  # Tests pour data_processor.py
    └── test_file_handler.py    # Tests pour file_handler.py
```

## 🚀 Installation

```bash
pip install -r requirements.txt
```

## 🧪 Lancer les tests

```bash
# Tous les tests
pytest tests/

# Avec couverture de code
pytest tests/ --cov=. --cov-report=term-missing

# Un fichier de test spécifique
pytest tests/test_utils.py -v
```
