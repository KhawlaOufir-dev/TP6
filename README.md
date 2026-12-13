# TP6 — Python : décorateurs `@dataclass`

Ce dépôt contient les deux exercices sur les classes de données Python.

## Structure
```
TP6/
├── README.md
├── exercice1/
│   ├── livre.py
│   └── test_livre.py
└── exercice2/
    ├── film.py
    └── test_film.py
```

## Prérequis
Python 3.10 ou supérieur. Aucune dépendance externe : les exercices utilisent uniquement la bibliothèque standard.

## Exercice 1 — Livre
- `@dataclass(frozen=True, slots=True)` : objets immuables et sans dictionnaire d'instance.
- Validation des champs.
- Sérialisation avec `asdict` et `json`.
- `promo(prix_reduit)` crée un nouvel objet sans modifier l'original.
- `from_json()` reconstruit un livre depuis une chaîne JSON.
- Comparaison par prix croissant, tout en conservant l'égalité sur l'ensemble des champs.

Exécution :
```bash
python exercice1/livre.py
python -m unittest discover -s exercice1 -p "test_*.py" -v
```

## Exercice 2 — Film
- Classe `Film` immuable avec `frozen=True` et optimisée avec `slots=True`.
- Validation du titre, du réalisateur, de l'année et de la note (de 0 à 10).
- Sérialisation JSON, chargement avec `from_json()`.
- `est_classique()` retourne vrai si l'année est antérieure à 2000.
- Comparaison par note croissante.
- Sérialisation et chargement d'une liste de films favoris.

Exécution :
```bash
python exercice2/film.py
python -m unittest discover -s exercice2 -p "test_*.py" -v
```

Les tests couvrent les cas normaux, l'immuabilité, les limites et les types invalides.
