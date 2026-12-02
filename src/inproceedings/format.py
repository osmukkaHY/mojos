from database import db
from .repository import get_inproceeding

def bibtex_format_inproceeding(inproceeding_id):
    """Generates BibTeX-format string for inproceedings.

       Returns: a dictionary with the bibtex string, reference type and the reference id 
    """
    inproceeding_data = get_inproceeding(db, inproceeding_id)

    bibtex = f"""@inproceedings{{{inproceeding_data["reference_name"]},
    author = {{{inproceeding_data["author"]}}},
    title = {{{inproceeding_data["title"]}}},
    year = {{{inproceeding_data["year"]}}},
    series = {{{inproceeding_data["series"]}}},
    pages = {{{inproceeding_data["pages"]}}}
}}"""

    return {"string": bibtex, "reference_type": "inproceeding", "reference_id": inproceeding_data["id"]}

