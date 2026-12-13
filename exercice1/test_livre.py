import unittest

from livre import Livre


class TestLivre(unittest.TestCase):
    def setUp(self):
        self.livre = Livre("1984", "George Orwell", 1949, 9.90)

    def test_serialisation_json(self):
        attendu = '{"titre": "1984", "auteur": "George Orwell", "annee": 1949, "prix": 9.9}'
        self.assertEqual(self.livre.to_json(), attendu)

    def test_reconstruction_json(self):
        copie = Livre.from_json(self.livre.to_json())
        self.assertEqual(copie, self.livre)

    def test_promotion_cree_un_nouvel_objet(self):
        reduit = self.livre.promo(7.5)
        self.assertEqual(reduit.prix, 7.5)
        self.assertEqual(self.livre.prix, 9.9)
        self.assertIsNot(reduit, self.livre)

    def test_comparaison_par_prix(self):
        cher = Livre("Livre B", "Auteur B", 2000, 15.0)
        self.assertLess(self.livre, cher)
        self.assertEqual(sorted([cher, self.livre]), [self.livre, cher])

    def test_immutabilite(self):
        with self.assertRaises(AttributeError):
            self.livre.prix = 12.0

    def test_champs_invalides(self):
        with self.assertRaises(ValueError):
            Livre("", "Auteur", 2000, 10.0)
        with self.assertRaises(TypeError):
            Livre("Titre", "Auteur", True, 10.0)
        with self.assertRaises(ValueError):
            Livre("Titre", "Auteur", 2000, -1)

    def test_promo_invalide(self):
        with self.assertRaises(ValueError):
            self.livre.promo(12)
        with self.assertRaises(TypeError):
            self.livre.promo("5")

    def test_json_invalide(self):
        with self.assertRaises(ValueError):
            Livre.from_json('["pas", "un", "livre"]')
        with self.assertRaises(ValueError):
            Livre.from_json('{"titre": "1984"}')


if __name__ == "__main__":
    unittest.main()
