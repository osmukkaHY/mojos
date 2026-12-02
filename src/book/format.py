from database import db
from .repository import get_book


def bibtex_format_book(book_id):
    """Generates BibTeX-format string for book.

       Returns: a dictionary with the bibtex string, reference type and the reference id 
    """
    book_data = get_book(db, book_id)

    bibtex = f"""@book{{{book_data["reference_name"]},
    author = {{{book_data["author"]}}},
    title = {{{book_data["title"]}}},
    year = {{{book_data["year"]}}},
    publisher = {{{book_data["publisher"]}}}
}}"""

    return {"string": bibtex, "reference_type": "book", "reference_id": book_data["id"]}