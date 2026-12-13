from dataclasses import asdict, dataclass
from functools import total_ordering
import json


@total_ordering
@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")
        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur doit être une chaîne non vide.")
        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")
        if self.annee <= 0:
            raise ValueError("L'année doit être positive.")
        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError("La note doit être numérique.")
        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être comprise entre 0 et 10.")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit représenter un objet.")
        champs = {"titre", "realisateur", "annee", "note"}
        if set(donnees) != champs:
            raise ValueError("Le JSON doit contenir exactement : titre, realisateur, annee, note.")
        return cls(**donnees)

    def est_classique(self):
        return self.annee < 2000

    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note


def favoris_to_json(favoris):
    if not isinstance(favoris, list) or not all(isinstance(film, Film) for film in favoris):
        raise TypeError("Les favoris doivent être une liste d'objets Film.")
    return json.dumps([asdict(film) for film in favoris], ensure_ascii=False)


def favoris_from_json(chaine):
    donnees = json.loads(chaine)
    if not isinstance(donnees, list):
        raise ValueError("Le JSON des favoris doit être une liste.")
    return [Film.from_json(json.dumps(element, ensure_ascii=False)) for element in donnees]


if __name__ == "__main__":
    film = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)
    print(film.to_json())
    print("Classique :", film.est_classique())
    print("Favoris :", favoris_to_json([film]))
