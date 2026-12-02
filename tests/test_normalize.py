import unittest

from src.normalize import normalize


class TestNormalize(unittest.TestCase):
    def test_removes_spaces_from_either_end(self):
        cases = [
            ("  texto simples", "texto simples"),
            ("texto simples   ", "texto simples"),
            ("  texto simples   ", "texto simples"),
        ]
        for original, expected in cases:
            with self.subTest(original=original):
                self.assertEqual(normalize(original), expected)

    def test_converts_letters_to_lowercase(self):
        cases = [
            ("SEM BORDAS", "sem bordas"),
            ("AÇÃO ÚTIL", "ação útil"),
            ("STRAẞE", "straße"),
        ]
        for original, expected in cases:
            with self.subTest(original=original):
                self.assertEqual(normalize(original), expected)

    def test_preserves_each_run_of_internal_spaces(self):
        self.assertEqual(normalize("  OlÁ  MUNDO   AZUL  "), "olá  mundo   azul")

    def test_preserves_already_normalized_text(self):
        self.assertEqual(normalize("já  normalizado"), "já  normalizado")

    def test_normalizes_empty_and_space_only_inputs(self):
        for original in ("", " ", "   "):
            with self.subTest(original=original):
                self.assertEqual(normalize(original), "")

    def test_normalizes_a_single_letter(self):
        self.assertEqual(normalize(" A "), "a")
