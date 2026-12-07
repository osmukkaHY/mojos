"""Helpers for retrieving publication metadata from Crossref."""

import json
import re
from typing import Any
from urllib.parse import quote, unquote
from urllib.request import Request, urlopen


_DOI_PATTERN = re.compile(r"10\.\d{4,9}/[^\s?#]+")
_CROSSREF_API = "https://api.crossref.org/works/"


def _extract_doi(doi_input: str) -> str:
    """Find a DOI in a link or other text."""
    if not isinstance(doi_input, str) or not doi_input.strip():
        raise ValueError("DOI-linkki vaaditaan.")

    match = _DOI_PATTERN.search(doi_input)
    if not match:
        raise ValueError("Syötteestä ei löytynyt DOI-tunnistetta.")
    return unquote(match.group())


def fetch_crossref_metadata(doi_link: str) -> dict[str, Any]:
    """Fetch and return Crossref's unmodified metadata from a DOI."""
    doi = _extract_doi(doi_link)
    url = f"{_CROSSREF_API}{quote(doi, safe='/')}"
    request = Request(url, headers={"User-Agent": "mojos/0.1"})

    with urlopen(request, timeout=10) as response:
        payload = json.loads(response.read())

    if not isinstance(payload, dict) or not isinstance(payload.get("message"), dict):
        raise ValueError("Haku palautti virheellisen tuloksen.")
    return payload["message"]
