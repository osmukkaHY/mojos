"""Checking if years are valid"""

from datetime import date

MIN_YEAR = 1800
MIN_LENGTH = 3
MAX_REFERENCE_NAME = 30
MAX_TEXT = 200

REQUIRED_FIELDS = {
    "book": ["reference_name", "author", "title", "year", "publisher"],
    "article": ["reference_name", "author", "title", "year", "journal"],
    "inproceedings": ["reference_name", "author", "title", "year", "series"],
}

FIELD_NAMES = {
    "author": "Kirjoittajan",
    "title": "Nimen",
    "publisher": "Julkaisijan",
    "journal": "Lehden",
    "series": "Konferenssijulkaisun",
}

def parse_year(value):
    """Return the year as an integer or raise ValueError, if it's invalid."""
    max_year = date.today().year
    message = f"Vuoden pitää olla kokonaisluku väliltä {MIN_YEAR}-{max_year}"

    try:
        year = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(message) from exc

    if MIN_YEAR > year or max_year < year:
        raise ValueError(message)
    return year

def parse_text(value, name, max_length=MAX_TEXT):
    """Return the text without surrounding whitespace or raise ValueError,
    if it's not MIN_LENGTH-max_length characters long."""
    text = value.strip() if isinstance(value, str) else ""
    if not MIN_LENGTH <= len(text) <= max_length:
        raise ValueError(f"{name} pitää olla {MIN_LENGTH}-{max_length} "
                         "merkkiä pitkä")
    return text

def parse_reference_name(value):
    """Return the cite key or raise ValueError, if it's invalid."""
    return parse_text(value, "Viiteavaimen", MAX_REFERENCE_NAME)


def validate_reference(ref_type, data):
    """Check the required fields of a reference.

    Return (fields, errors). Fields has the cleaned values and errors maps
    field names to error messages. Raise ValueError for an unknown type.
    """

    fields = {}
    errors = {}
    for field in REQUIRED_FIELDS[ref_type]:
        value = data.get(field)
        try:
            if field == "year":
                fields[field] = parse_year(value)
            elif field == "reference_name":
                fields[field] = parse_reference_name(value)
            else:
                fields[field] = parse_text(value, FIELD_NAMES[field])
        except ValueError as error:
            errors[field] = str(error)
    return fields, errors
