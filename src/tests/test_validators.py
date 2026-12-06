"""Unit tests for validators"""

import unittest
from datetime import date

from validators import (MAX_REFERENCE_NAME,
                        MAX_TEXT,
                        MIN_LENGTH,
                        MIN_YEAR,
                        parse_reference_name,
                        parse_text,
                        parse_year,
                        validate_reference)


class TestParseYear(unittest.TestCase):
    def setUp(self):
        self.this_year = date.today().year

    def test_valid_year_returned_as_int(self):
        self.assertEqual(parse_year("2000"), 2000)

    def test_lower_limit_accepted(self):
        self.assertEqual(parse_year(str(MIN_YEAR)), MIN_YEAR)

    def test_upper_limit_accepted(self):
        self.assertEqual(parse_year(str(self.this_year)), self.this_year)

    def test_year_below_limit_error(self):
        with self.assertRaises(ValueError):
            parse_year(str(MIN_YEAR - 1))

    def test_year_above_limit_error(self):
        with self.assertRaises(ValueError):
            parse_year(str(self.this_year + 1))

    def test_non_int_input_error(self):
        for value in ["", "kirja", "2000.5", None]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_year(value)


class TestParseText(unittest.TestCase):
    def test_valid_text_returned(self):
        self.assertEqual(parse_text("Hyvin tehty", "Nimen"), "Hyvin tehty")

    def test_whitespace_around_removed(self):
        self.assertEqual(parse_text("  Hyvin tehty ", "Nimen"), "Hyvin tehty")

    def test_lower_limit_accepted(self):
        text = "a" * MIN_LENGTH
        self.assertEqual(parse_text(text, "Nimen"), text)

    def test_upper_limit_accepted(self):
        text = "a" * MAX_TEXT
        self.assertEqual(parse_text(text, "Nimen"), text)

    def test_too_short_error(self):
        with self.assertRaises(ValueError):
            parse_text("a" * (MIN_LENGTH - 1), "Nimen")

    def test_too_long_error(self):
        with self.assertRaises(ValueError):
            parse_text("a" * (MAX_TEXT + 1), "Nimen")

    def test_whitespace_not_counted(self):
        with self.assertRaises(ValueError):
            parse_text("  ab  ", "Nimen")

    def test_empty_error(self):
        for value in ["", "   ", None]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_text(value, "Nimen")

    def test_error_message(self):
        with self.assertRaises(ValueError) as context:
            parse_text("ab", "Nimen")
        self.assertEqual(str(context.exception),
                         f"Nimen pitää olla {MIN_LENGTH}-{MAX_TEXT} merkkiä pitkä")


class TestParseReferenceName(unittest.TestCase):
    def test_valid_key_returned(self):
        self.assertEqual(parse_reference_name("Mojos2026"), "Mojos2026")

    def test_lower_limit_accepted(self):
        key = "a" * MIN_LENGTH
        self.assertEqual(parse_reference_name(key), key)

    def test_upper_limit_accepted(self):
        key = "a" * MAX_REFERENCE_NAME
        self.assertEqual(parse_reference_name(key), key)

    def test_too_short_error(self):
        with self.assertRaises(ValueError):
            parse_reference_name("a" * (MIN_LENGTH - 1))

    def test_too_long_error(self):
        with self.assertRaises(ValueError):
            parse_reference_name("a" * (MAX_REFERENCE_NAME + 1))


class TestValidateReference(unittest.TestCase):
    def setUp(self):
        common = {
            "reference_name": "Mojos2026",
            "author": "MOJO S",
            "title": "Hieno Projekti",
            "year": "2026",
        }
        self.data = {
            "book": {**common, "publisher": "Ohjelmistotuotanto"},
            "article": {**common, "journal": "Yliopisto"},
            "inproceedings": {**common, "series": "Tietojenkäsittely"},
        }

    def test_valid_reference_of_every_type(self):
        for ref_type, data in self.data.items():
            with self.subTest(ref_type=ref_type):
                fields, errors = validate_reference(ref_type, data)
                self.assertEqual(errors, {})
                self.assertEqual(fields["year"], 2026)

    def test_invalid_year_of_every_type(self):
        for ref_type, data in self.data.items():
            for year in [str(MIN_YEAR - 1), "vuosi", ""]:
                with self.subTest(ref_type=ref_type, year=year):
                    _, errors = validate_reference(ref_type,
                                                   {**data, "year": year})
                    self.assertIn("year", errors)

    def test_reference_name_max_30_other_fields_max_200(self):
        data = {**self.data["book"], "title": "a" * MAX_TEXT}
        _, errors = validate_reference("book", data)
        self.assertEqual(errors, {})

        too_long = "a" * (MAX_REFERENCE_NAME + 1)
        data = {**self.data["book"], "reference_name": too_long}
        _, errors = validate_reference("book", data)
        self.assertEqual(list(errors), ["reference_name"])

    def test_missing_type_specific_field(self):
        fields = {"book": "publisher", "article": "journal",
                  "inproceedings": "series"}
        for ref_type, field in fields.items():
            with self.subTest(ref_type=ref_type):
                data = dict(self.data[ref_type])
                del data[field]
                _, errors = validate_reference(ref_type, data)
                self.assertEqual(list(errors), [field])

    def test_all_errors_reported_at_once(self):
        data = {"reference_name": "a", "author": "", "title": "ab",
                "year": "x", "journal": ""}
        _, errors = validate_reference("article", data)
        self.assertEqual(set(errors), {"reference_name", "author", "title",
                                       "year", "journal"})

    def test_values_cleaned(self):
        data = {**self.data["book"], "title": "  Hieno Projekti  "}
        fields, _ = validate_reference("book", data)
        self.assertEqual(fields["title"], "Hieno Projekti")


if __name__ == "__main__":
    unittest.main()