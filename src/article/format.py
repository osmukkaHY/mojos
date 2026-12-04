from database import db
from .repository import get_article


def bibtex_format_article(article_id):
    """Generates BibTeX-format string for article.

       Returns: a dictionary with the bibtex string, reference type and the reference id 
    """
    article_data = get_article(db, article_id)
    volume = article_data.get("volume") or ""

    bibtex = f"""@article{{{article_data["reference_name"]},
    author = {{{article_data["author"]}}},
    title = {{{article_data["title"]}}},
    journal = {{{article_data["journal"]}}},
    year = {{{article_data["year"]}}},
    volume = {{{volume}}},
    pages = {{{article_data["pages"]}}}
}}"""

    return {"string": bibtex, "reference_type": "article", "reference_id": article_data["id"]}