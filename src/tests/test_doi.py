"""Basic test for filling a reference form from a DOI."""

import unittest
from unittest.mock import patch

with patch("database.create_db"):
    from app import app


class TestDoiFormLookup(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        self.doi = "https://doi.org/10.1234/example"
        self.metadata = {
            "author": [{"given": "Jane", "family": "Doe"}],
            "title": ["Example article"],
            "issued": {"date-parts": [[2024]]},
            "container-title": ["Example Journal"],
            "page": "10-20",
        }

    def test_lookup_fills_article_form(self):
        with (
            patch("app.fetch_crossref_metadata",
                  return_value=self.metadata) as fetch_metadata,
            patch("app.add_article") as add_article,
        ):
            form = self.client.get("/article")
            response = self.client.post(
                "/article",
                data={"action": "doi_lookup", "doi": self.doi},
            )

        self.assertIn(b'name="action" value="doi_lookup"', form.data)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'name="author" value="Doe, Jane"', response.data)
        self.assertIn(b'name="title" value="Example article"', response.data)
        self.assertIn(b'name="year" value="2024"', response.data)
        self.assertIn(b'name="journal" value="Example Journal"', response.data)
        self.assertIn(b'name="pages" value="10-20"', response.data)
        fetch_metadata.assert_called_once_with(self.doi)
        add_article.assert_not_called()


if __name__ == "__main__":
    unittest.main()
