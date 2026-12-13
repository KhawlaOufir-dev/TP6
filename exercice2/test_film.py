import unittest

from film import Film, favoris_from_json, favoris_to_json


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)

    def test_serialisation_et_chargement(self):
        copie = Film.from_json(self.film.to_json())
        self.assertEqual(copie, self.film)

    def test_est_classique(self):
        self.assertTrue(self.film.est_classique())
        recent = Film("Film récent", "Réalisateur", 2020, 7.0)
        self.assertFalse(recent.est_classique())

    def test_comparaison_par_note(self):
        autre = Film("Autre film", "Autre réalisateur", 2005, 8.0)
        self.assertGreater(self.film, autre)
        self.assertEqual(sorted([self.film, autre]), [autre, self.film])

    def test_immutabilite(self):
        with self.assertRaises(AttributeError):
            self.film.note = 10.0

    def test_limites_note(self):
        self.assertEqual(Film("Min", "R", 2000, 0).note, 0)
        self.assertEqual(Film("Max", "R", 2000, 10).note, 10)
        with self.assertRaises(ValueError):
            Film("T", "R", 2000, -0.1)
        with self.assertRaises(ValueError):
            Film("T", "R", 2000, 10.1)

    def test_valeurs_nulles_et_types_invalides(self):
        with self.assertRaises(ValueError):
            Film(None, "Réalisateur", 2000, 5.0)
        with self.assertRaises(ValueError):
            Film("Titre", "", 2000, 5.0)
        with self.assertRaises(TypeError):
            Film("Titre", "Réalisateur", "2000", 5.0)
        with self.assertRaises(TypeError):
            Film("Titre", "Réalisateur", 2000, "excellent")

    def test_json_invalide(self):
        with self.assertRaises(ValueError):
            Film.from_json("[]")
        with self.assertRaises(ValueError):
            Film.from_json('{"titre": "Seul"}')

    def test_serialisation_liste_favoris(self):
        liste = [self.film, Film("Parasite", "Bong Joon-ho", 2019, 8.6)]
        resultat = favoris_from_json(favoris_to_json(liste))
        self.assertEqual(resultat, liste)

    def test_favoris_invalides(self):
        with self.assertRaises(TypeError):
            favoris_to_json(["pas un film"])
        with self.assertRaises(ValueError):
            favoris_from_json('{"pas": "une liste"}')


if __name__ == "__main__":
    unittest.main()
