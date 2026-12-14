import unittest

from mcre_cli import STAGES, make_worksheet, render_markdown

class MCREWorksheetTest(unittest.TestCase):
    def test_nine_distinct_stages(self):
        self.assertEqual(len(STAGES), 9)
        self.assertEqual(len({s[0] for s in STAGES}), 9)

    def test_en_es_questions_present(self):
        for language in ("en", "es"):
            worksheet = make_worksheet("topic", language)
            self.assertEqual(len(worksheet), 9)
            self.assertTrue(all(row[2].strip() for row in worksheet))

    def test_no_invented_answers(self):
        rendered = render_markdown("Why?", "en")
        self.assertEqual(rendered.count("_No response provided_"), 9)
        self.assertNotIn("H1", rendered)

    def test_user_answers_preserved(self):
        rendered = render_markdown("¿Por qué?", "es", {"observe": "Hojas caídas; sustrato húmedo"})
        self.assertIn("Hojas caídas; sustrato húmedo", rendered)
        self.assertEqual(rendered.count("_Sin respuesta_"), 8)

    def test_invalid_language_rejected(self):
        with self.assertRaises(ValueError):
            make_worksheet("topic", "fr")

if __name__ == "__main__":
    unittest.main()
