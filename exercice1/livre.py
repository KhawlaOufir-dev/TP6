from dataclasses import asdict, dataclass
from functools import total_ordering
import json


@total_ordering
@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def __post_init__(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")
        if not isinstance(self.auteur, str) or not self.auteur.strip():
            raise ValueError("L'auteur doit être une chaîne non vide.")
        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")
        if self.annee <= 0:
            raise ValueError("L'année doit être positive.")
        if isinstance(self.prix, bool) or not isinstance(self.prix, (int, float)):
            raise TypeError("Le prix doit être numérique.")
        if self.prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit représenter un objet.")
        champs = {"titre", "auteur", "annee", "prix"}
        if set(donnees) != champs:
            raise ValueError("Le JSON doit contenir exactement : titre, auteur, annee, prix.")
        return cls(**donnees)

    def promo(self, prix_reduit):
        if isinstance(prix_reduit, bool) or not isinstance(prix_reduit, (int, float)):
            raise TypeError("Le prix réduit doit être numérique.")
        if prix_reduit < 0 or prix_reduit > self.prix:
            raise ValueError("Le prix réduit doit être compris entre 0 et le prix actuel.")
        return Livre(self.titre, self.auteur, self.annee, prix_reduit)

    def __lt__(self, autre):
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())
    print("Livre classique :", livre)
    print("Prix promotionnel :", livre.promo(7.50))
