from sqlalchemy import text

from database import db


def add_article(
    db,
    reference_name: str,
    title: str,
    author: str,
    year: int,
    journal: str,
    pages: str,
    tag: str,
    volume: str | None = None,
) -> None:
    """Adds an article to the database."""

    sql = text(
        "INSERT INTO Article (reference_name, title, author, year, journal, pages, tag, volume) VALUES (:reference_name, :title, :author, :year, :journal, :pages, :tag, :volume)")
    db.session.execute(sql, {"reference_name": reference_name, "title": title,
                       "author": author, "year": year, "journal": journal, "pages": pages, "tag": tag, "volume": volume})
    db.session.commit()


def get_articles():
    """Gets all articles from the database.

    Returns: 
        A list of dictionaries, each representing an article with keys 'id', 'reference_name', 'title', 'author', 'year', 'journal', 'volume', 'pages' and 'tag'.
    """

    return db.session.execute(
        text("SELECT id, reference_name, title, author, year, journal, volume, pages, tag "
             "FROM Article ORDER BY id")
    ).mappings().all()


def get_article(db, article_id: int):
    """Gets a single article from the database.

    Args:
        db: The database connection.
        article_id: The ID of the article to get.

    Returns:
        A dictionary representing the article, or None if not found.
    """

    return db.session.execute(
        text("SELECT id, reference_name, title, author, year, journal, volume, pages, tag "
             "FROM Article WHERE id = :id"),
        {"id": article_id},
    ).mappings().first()


def delete_article(db, article_id: int):
    """Delete an article from the database."""
    db.session.execute(
        text("DELETE FROM Article WHERE id = :id"),
        {"id": article_id}
    )
    db.session.commit()


def edit_article(
    db,
    article_id: int,
    reference_name: str,
    title: str,
    author: str,
    year: int,
    journal: str,
    pages: str,
    tag: str,
    volume: str | None = None,
):
    """Edit an article in the database."""
    db.session.execute(
        text("UPDATE Article SET reference_name = :reference_name, "
             "title = :title, author = :author, year = :year, "
             "journal = :journal, pages = :pages, tag = :tag, "
             "volume = :volume WHERE id = :id"),
        {"id": article_id, "reference_name": reference_name, "title": title,
         "author": author, "year": year, "journal": journal, "pages": pages, "tag": tag,
         "volume": volume}
    )
    db.session.commit()


def search_articles(query):
    """Search articles matching query from the database."""
    pattern = f"%{query}%"
    return db.session.execute(
        text("""
            SELECT id, reference_name, title, author, year, journal, volume, pages, tag
            FROM Article
            WHERE lower(reference_name) LIKE lower(:pattern)
               OR lower(title) LIKE lower(:pattern)
               OR lower(author) LIKE lower(:pattern)
               OR lower(journal) LIKE lower(:pattern)
               OR lower(volume) LIKE lower(:pattern)
            ORDER BY id
        """),
        {"pattern": pattern},
    ).mappings().all()
