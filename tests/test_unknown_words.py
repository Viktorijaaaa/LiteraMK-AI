import unittest

from src.validation.query_validator import validate_query


class TestUnknownWords(unittest.TestCase):

    def test_unknown_word_without_confirmation(self):

        valid, _ = validate_query("печалбарство")

        self.assertFalse(valid)

    def test_unknown_word_with_confirmation(self):

        valid, _ = validate_query(
            "печалбарство",
            allow_unknown=True
        )

        self.assertTrue(valid)

    def test_repeated_letters(self):

        valid, _ = validate_query(
            "фффффффф",
            allow_unknown=True
        )

        self.assertFalse(valid)

    def test_numeric_input(self):

        valid, _ = validate_query(
            "123456",
            allow_unknown=True
        )

        self.assertFalse(valid)


if __name__ == "__main__":

    unittest.main()