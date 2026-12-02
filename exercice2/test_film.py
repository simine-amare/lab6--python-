import unittest
from dataclasses import FrozenInstanceError
from film import Film, exporter_favoris_json, importer_favoris_json


class TestFilm(unittest.TestCase):
    def test_creation_et_immutabilite(self):
        film = Film("Matrix", "Lana & Lilly Wachowski", 1999, 8.7)
        self.assertEqual(film.titre, "Matrix")
        self.assertEqual(film.note, 8.7)
        self.assertTrue(film.est_classique())

        # Vérifie que l'objet est bien immuable (frozen=True)
        with self.assertRaises(FrozenInstanceError):
            film.note = 9.5

    def test_est_classique_limite_2000(self):
        film_1999 = Film("Fight Club", "David Fincher", 1999, 8.8)
        film_2000 = Film("Gladiator", "Ridley Scott", 2000, 8.5)
        self.assertTrue(film_1999.est_classique())
        self.assertFalse(film_2000.est_classique())

    def test_serialisation_et_deserialisation_json(self):
        original = Film("Interstellar", "Christopher Nolan", 2014, 8.6)
        json_str = original.to_json()
        reconstitue = Film.from_json(json_str)
        self.assertEqual(original, reconstitue)

    def test_tri_par_note_croissante(self):
        f_moyen = Film("Film A", "Réalisateur A", 2015, 6.5)
        f_bon = Film("Film B", "Réalisateur B", 2018, 8.0)
        f_excellent = Film("Film C", "Réalisateur C", 1995, 9.5)

        tries = sorted([f_excellent, f_moyen, f_bon])
        self.assertEqual(tries, [f_moyen, f_bon, f_excellent])

    def test_favoris_json(self):
        favoris = [
            Film("Parasite", "Bong Joon-ho", 2019, 8.5),
            Film("Seven", "David Fincher", 1995, 8.6)
        ]
        json_favoris = exporter_favoris_json(favoris)
        favoris_importes = importer_favoris_json(json_favoris)
        self.assertEqual(favoris, favoris_importes)

    def test_cas_limites_et_erreurs(self):
        # Titre vide ou nul
        with self.assertRaises(ValueError):
            Film("", "Nolan", 2010, 8.0)
        with self.assertRaises(ValueError):
            Film(None, "Nolan", 2010, 8.0)

        # Note hors bornes (< 0 ou > 10)
        with self.assertRaises(ValueError):
            Film("Test", "Réal", 2010, -1.0)
        with self.assertRaises(ValueError):
            Film("Test", "Réal", 2010, 10.5)

        # Types invalides (booléen ou chaîne pour la note/année)
        with self.assertRaises(ValueError):
            Film("Test", "Réal", "2010", 8.0)
        with self.assertRaises(ValueError):
            Film("Test", "Réal", 2010, True)
        with self.assertRaises(ValueError):
            Film("Test", "Réal", 2010, "huit")

        # JSON vide ou invalide
        with self.assertRaises(ValueError):
            Film.from_json("")


if __name__ == "__main__":
    unittest.main()