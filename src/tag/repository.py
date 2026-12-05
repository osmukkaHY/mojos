from sqlalchemy import text

from database import db


def add_tag(
    db,
    tag_name: str,
) -> None:
    """Adds a tag to the database."""

    sql = text(
        "INSERT INTO Tag (tag_name) VALUES (:tag_name)")
    db.session.execute(sql, {"tag_name": tag_name})
    db.session.commit()


def get_tags():
    """Gets all tags from the database.

    Returns: 
        A list of dictionaries, each representing a tag with keys 'id' and 'tag_name'.
    """

    return db.session.execute(
        text("SELECT id, tag_name FROM Tag ORDER BY id")
    ).mappings().all()


def get_tag_names():
    """Gets distinct tag names from the tag table and references."""

    return db.session.execute(
        text("""
            SELECT TRIM(tag_name) AS tag_name FROM Tag
            WHERE tag_name IS NOT NULL AND TRIM(tag_name) != ''
            UNION
            SELECT TRIM(tag) AS tag_name FROM Book
            WHERE tag IS NOT NULL AND TRIM(tag) != ''
            UNION
            SELECT TRIM(tag) AS tag_name FROM Article
            WHERE tag IS NOT NULL AND TRIM(tag) != ''
            UNION
            SELECT TRIM(tag) AS tag_name FROM Inproceedings
            WHERE tag IS NOT NULL AND TRIM(tag) != ''
            ORDER BY tag_name
        """)
    ).mappings().all()


def get_tag(db, tag_id: int):
    """Gets a single tag from the database.

    Args: 
        db: The database connection.
        tag_id (int): The id of the tag to get.

    Returns: 
        A dictionary representing the tag, or None if not found.
    """

    return db.session.execute(
        text("SELECT id, tag_name FROM Book WHERE id = :id"),
        {"id": tag_id},
    ).mappings().first()


def delete_tag(db, tag_id: int):
    """Delete a tag from the database."""
    db.session.execute(
        text("DELETE FROM Tag WHERE id = :id"),
        {"id": tag_id}
    )
    db.session.commit()
