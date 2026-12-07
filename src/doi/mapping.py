"""Map Crossref metadata to reference form fields."""

from typing import Any


def _first(value: Any) -> Any:
    """Crossref often returns text fields as one-item lists."""
    if isinstance(value, list):
        return value[0] if value else ""
    return value or ""


def _authors(metadata: dict[str, Any]) -> str:
    names = []
    for author in metadata.get("author", []):
        given = author.get("given", "")
        family = author.get("family", "")
        name = f"{family}, {given}" if family and given else family or given
        name = name or author.get("name", "")
        if name:
            names.append(name)
    return " and ".join(names)


def _year(metadata: dict[str, Any]) -> str:
    for date_name in ("published-print", "published-online", "issued"):
        date = metadata.get(date_name) or {}
        date_parts = date.get("date-parts", [])
        if date_parts and date_parts[0]:
            return str(date_parts[0][0])
    return ""


def map_crossref_metadata(
    reference_type: str,
    metadata: dict[str, Any],
) -> dict[str, str]:
    """Return available form values; fields absent from Crossref are omitted."""
    fields = {
        "author": _authors(metadata),
        "title": _first(metadata.get("title")),
        "year": _year(metadata),
    }

    if reference_type == "book":
        fields["publisher"] = metadata.get("publisher", "")
    elif reference_type == "article":
        fields.update({
            "journal": (
                _first(metadata.get("container-title"))
                or _first(metadata.get("short-container-title"))
            ),
            "volume": metadata.get("volume", ""),
            "pages": (
                metadata.get("page")
                or metadata.get("article-number", "")
            ),
        })
    elif reference_type == "inproceedings":
        event = metadata.get("event") or {}
        fields.update({
            "series": (
                _first(metadata.get("container-title"))
                or event.get("name", "")
            ),
            "pages": (
                metadata.get("page")
                or metadata.get("article-number", "")
            ),
        })
    else:
        raise ValueError(f"Unknown reference type: {reference_type}")

    return {name: value for name, value in fields.items() if value}