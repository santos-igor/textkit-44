import unittest

from textkit.slug import slugify


class SlugTest(unittest.TestCase):
    def test_joins_words_with_dashes(self):
        self.assertEqual(slugify("release notes"), "release-notes")

    def test_drops_punctuation(self):
        self.assertEqual(slugify("what's new?"), "what-s-new")

    def test_lowercases_uppercase_input(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_lowercases_mixed_input(self):
        self.assertEqual(slugify("Acme Docs v2"), "acme-docs-v2")


if __name__ == "__main__":
    unittest.main()
