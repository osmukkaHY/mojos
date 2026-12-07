"""Unit tests for BibTeX generation functions"""

import unittest
from unittest.mock import patch
from book.format import bibtex_format_book
from article.format import bibtex_format_article
from inproceedings.format import bibtex_format_inproceeding

class TestBibtexFormatFunctions(unittest.TestCase):
    def setUp(self):
        common = {
            "id": 1,
            "reference_name": "Mojos2026",
            "author": "MOJO S",
            "title": "Hieno Projekti",
            "year": "2026",
        }
        self.data = {
            "book": {**common, "publisher": "Ohjelmistotuotanto"},
            "article": {**common, "journal": "Yliopisto", "volume": "10", "pages": "1-3"},
            "inproceedings": {**common, "series": "Tietojenkäsittely", "pages": "1-3"},
        }

        self.book = self.data["book"]
        self.article = self.data["article"]
        self.inproceedings = self.data["inproceedings"]


    def test_bibtex_string_for_book_generated_correctly(self):
        expected_bibtex = """@book{Mojos2026,
    author = {MOJO S},
    title = {Hieno Projekti},
    year = {2026},
    publisher = {Ohjelmistotuotanto}
}"""
        with patch("book.format.get_book", return_value=self.book):
            result = bibtex_format_book(self.book["id"])

        self.assertEqual(result["string"], expected_bibtex)

    def test_book_return_dict_reference_type_is_correct(self):
        with patch("book.format.get_book", return_value=self.book):
            result = bibtex_format_book(self.book["id"])

        self.assertEqual(result["reference_type"], "book")

    def test_book_return_dict_reference_id_is_correct(self):
        with patch("book.format.get_book", return_value=self.book):
            result = bibtex_format_book(self.book["id"])

        self.assertEqual(result["reference_id"], 1)



    def test_bibtex_string_for_article_generated_correctly(self):
        expected_bibtex = """@article{Mojos2026,
    author = {MOJO S},
    title = {Hieno Projekti},
    journal = {Yliopisto},
    year = {2026},
    volume = {10},
    pages = {1-3}
}"""

        with patch("article.format.get_article", return_value=self.article):
            result = bibtex_format_article(self.article["id"])

        self.assertEqual(result["string"], expected_bibtex)

    def test_article_return_dict_reference_type_is_correct(self):
        with patch("article.format.get_article", return_value=self.article):
            result = bibtex_format_article(self.article["id"])

        self.assertEqual(result["reference_type"], "article")

    def test_article_return_dict_reference_id_is_correct(self):
        with patch("article.format.get_article", return_value=self.article):
            result = bibtex_format_article(self.article["id"])

        self.assertEqual(result["reference_id"], 1)


    def test_bibtex_string_for_inproceedings_generated_correctly(self):
        expected_bibtex = """@inproceedings{Mojos2026,
    author = {MOJO S},
    title = {Hieno Projekti},
    year = {2026},
    series = {Tietojenkäsittely},
    pages = {1-3}
}"""
        with patch("inproceedings.format.get_inproceeding", return_value=self.inproceedings):
            result = bibtex_format_inproceeding(self.inproceedings["id"])

        self.assertEqual(result["string"], expected_bibtex)

    def test_inproceeding_return_dict_reference_type_is_correct(self):
        with patch("inproceedings.format.get_inproceeding", return_value=self.inproceedings):
            result = bibtex_format_inproceeding(self.inproceedings["id"])

        self.assertEqual(result["reference_type"], "inproceeding")

    def test_inproceeding_return_dict_reference_id_is_correct(self):
        with patch("inproceedings.format.get_inproceeding", return_value=self.inproceedings):
            result = bibtex_format_inproceeding(self.inproceedings["id"])

        self.assertEqual(result["reference_id"], 1)