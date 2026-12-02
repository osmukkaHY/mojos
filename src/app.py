"""Main file for reference tool"""

from os import getenv
from dotenv import load_dotenv
from flask import (
    abort,
    Flask,
    redirect,
    render_template,
    request,
    url_for,
)
from flask_sqlalchemy import SQLAlchemy  # pylint: disable=unused-import

from book.model import Book  # pylint: disable=unused-import
from article.model import Article  # pylint: disable=unused-import
from inproceedings.model import Inproceedings  # pylint: disable=unused-import
from tag.model import Tag  # pylint: disable=unused-import

from book.repository import (
    add_book,
    get_book,
    get_books,
    edit_book,
    delete_book,
    search_books,
)
from article.repository import (
    add_article,
    get_article,
    get_articles,
    edit_article,
    delete_article,
    search_articles,
)
from inproceedings.repository import (
    add_inproceedings,
    get_inproceeding,
    get_inproceedings,
    edit_inproceeding,
    delete_inproceedings,
    search_inproceedings,
)
from tag.repository import (
    add_tag,
    get_tags,
)
from database import db, create_db
from validators import parse_year


load_dotenv()


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = getenv("DATABASE_URI")
# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db.init_app(app)
create_db(app)


@app.route("/", methods=["GET", "POST"])
def index():
    """Render the front page."""
    query = (request.args.get("q") or request.args.get(
        "user_search") or "").strip()
    selected_types = set(request.args.getlist("reference_type"))
    show_all_types = not selected_types

    books = []
    articles = []
    inproceedingss = []
    if show_all_types or "book" in selected_types:
        books = search_books(query) if query else get_books()
    if show_all_types or "article" in selected_types:
        articles = search_articles(query) if query else get_articles()
    if show_all_types or "inproceedings" in selected_types:
        inproceedingss = (
            search_inproceedings(query) if query else get_inproceedings()
        )

    bibtex = None
    if request.method == "POST":
        if "book_id" in request.form:
            book_id = request.form.get("book_id")
            bibtex = bibtex_format_book(book_id)
        elif "article_id" in request.form:
            article_id = request.form.get("article_id")
            bibtex = bibtex_format_article(article_id)
        elif "inproceeding_id" in request.form:
            inproceeding_id = request.form.get("inproceeding_id")
            bibtex = bibtex_format_inproceeding(inproceeding_id)

    return render_template(
        "index.html",
        books=books,
        articles=articles,
        inproceedings=inproceedingss,
        query=query,
        selected_types=selected_types,
        bibtex=bibtex
    )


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


def bibtex_format_article(article_id):
    """Generates BibTeX-format string for article.

       Returns: a dictionary with the bibtex string, reference type and the reference id 
    """
    article_data = get_article(db, article_id)

    bibtex = f"""@article{{{article_data["reference_name"]},
    author = {{{article_data["author"]}}},
    title = {{{article_data["title"]}}},
    journal = {{{article_data["journal"]}}},
    year = {{{article_data["year"]}}},
    pages = {{{article_data["pages"]}}}
}}"""

    return {"string": bibtex, "reference_type": "article", "reference_id": article_data["id"]}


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


@app.route("/bibtex")
def generate_bibtex():
    books = get_books(),
    articles = get_articles(),
    inproceedings = get_inproceedings(),

    book_bibtexs = []
    book_strings = []
    for book in books[0]:
        formatted_book_string = bibtex_format_book(book["id"])
        book_bibtexs.append(formatted_book_string)
        book_strings = [bibtex["string"] for bibtex in book_bibtexs] 

    article_bibtexs = []
    article_strings = []
    for article in articles[0]:
        formatted_article_string = bibtex_format_article(article["id"])
        article_bibtexs.append(formatted_article_string)
        article_strings = [bibtex["string"] for bibtex in article_bibtexs] 

    inproceeding_bibtexs = []
    inproceeding_strings = []
    for inproceeding in inproceedings[0]:
        formatted_inproceeding_string = bibtex_format_inproceeding(inproceeding["id"])
        inproceeding_bibtexs.append(formatted_inproceeding_string)
        inproceeding_strings = [bibtex["string"] for bibtex in inproceeding_bibtexs]

    return render_template("bibtex-export.html",
                           book_bibtex=book_strings,
                           article_bibtex=article_strings,
                           inproceeding_bibtex=inproceeding_strings,
                           )




@app.route("/book", methods=["GET", "POST"])
def book():
    """API request for form rendering"""

    reference_name = ""
    author = ""
    title = ""
    year = ""
    publisher = ""
    tag = ""
    error_message = None
    if request.method == "POST":
        reference_name = request.form.get("reference_name")
        author = request.form.get("author")
        title = request.form.get("title")
        year = request.form.get("year")
        publisher = request.form.get("publisher")
        tag = request.form.get("tag")

        try:
            year_int = parse_year(year)
        except ValueError as err:
            error_message = str(err)

        else:
            add_book(db, reference_name, title,
                     author, year_int, publisher, tag)

    return render_template(
        "book.html",
        reference_name=reference_name,
        author=author,
        title=title,
        year=year,
        publisher=publisher,
        tag=tag,
        error=error_message,
        is_edit=False
    )


@app.route("/inproceedings", methods=["GET", "POST"])
def inproceedings():
    """Render the conference publication form."""
    reference_name = ""
    author = ""
    title = ""
    year = ""
    series = ""
    pages = ""
    tag = ""
    error_message = None

    if request.method == "POST":
        reference_name = request.form.get("reference_name")
        author = request.form.get("author")
        title = request.form.get("title")
        year = request.form.get("year")
        series = request.form.get("series", "")
        pages = request.form.get("pages", "")
        tag = request.form.get("tag", "")

        try:
            year_int = parse_year(year)
        except ValueError as err:
            error_message = str(err)
        else:
            add_inproceedings(
                db, reference_name, title, author, year_int, series, pages, tag
            )

    return render_template(
        "inproceeding.html",
        reference_name=reference_name,
        author=author,
        title=title,
        year=year,
        series=series,
        pages=pages,
        tag=tag,
        error=error_message,
        is_edit=False,
    )


@app.route("/article", methods=["GET", "POST"])
def article():
    """Render the article form and recieve form inputs"""
    reference_name = ""
    title = ""
    author = ""
    year = ""
    journal = ""
    pages = ""
    tag = ""
    error_message = None

    if request.method == "POST":
        reference_name = request.form.get("reference_name")
        title = request.form.get("title")
        author = request.form.get("author")
        year = request.form.get("year")
        journal = request.form.get("journal")
        pages = request.form.get("pages")
        tag = request.form.get("tag", "")

        try:
            year_int = parse_year(year)
        except ValueError as err:
            error_message = str(err)
        else:
            add_article(db, reference_name, title,
                        author, year_int, journal, pages, tag)

    return render_template(
        "article.html",
        reference_name=reference_name,
        author=author,
        title=title,
        year=year,
        journal=journal,
        pages=pages,
        tag=tag,
        error=error_message,
        is_edit=False,
    )


@app.route("/book/<int:book_id>/delete", methods=["POST"])
def delete_book_route(book_id):
    """Delete a book."""
    delete_book(db, book_id)
    return redirect(url_for("index"))


@app.route("/book/<int:book_id>/edit", methods=["GET", "POST"])
def edit_book_route(book_id):
    """Edit a book."""
    book_to_edit = get_book(db, book_id)
    if book_to_edit is None:
        abort(404)

    if request.method == "POST":
        reference_name = request.form.get("reference_name")
        title = request.form.get("title")
        author = request.form.get("author")
        year = request.form.get("year")
        publisher = request.form.get("publisher")
        tag = request.form.get("tag")

        try:
            year_int = parse_year(year)
        except ValueError as err:
            error_message = str(err)
        else:
            edit_book(db, book_id, reference_name,
                      title, author, year_int, publisher, tag)
            return redirect(url_for("index"))

        book_to_edit = {
            "id": book_id,
            "reference_name": reference_name,
            "title": title,
            "author": author,
            "year": year,
            "publisher": publisher,
            "tag": tag
        }
    else:
        error_message = None

    return render_template(
        "book.html",
        book=book_to_edit,
        is_edit=True,
        reference_name=book_to_edit["reference_name"],
        author=book_to_edit["author"],
        title=book_to_edit["title"],
        year=book_to_edit["year"],
        publisher=book_to_edit["publisher"],
        tag=book_to_edit["tag"],
        error=error_message
    )


@app.route("/article/<int:article_id>/delete", methods=["POST"])
def delete_article_route(article_id):
    """Delete an article."""
    delete_article(db, article_id)
    return redirect(url_for("index"))


@app.route("/article/<int:article_id>/edit", methods=["GET", "POST"])
def edit_article_route(article_id):
    """Edit an article."""
    article_to_edit = get_article(db, article_id)
    if article_to_edit is None:
        abort(404)

    if request.method == "POST":
        reference_name = request.form.get("reference_name")
        title = request.form.get("title")
        author = request.form.get("author")
        year = request.form.get("year")
        journal = request.form.get("journal")
        pages = request.form.get("pages")
        tag = request.form.get("tag", "")

        try:
            year_int = parse_year(year)
        except ValueError as err:
            error_message = str(err)
        else:
            edit_article(db, article_id, reference_name, title, author,
                         year_int, journal, pages, tag)
            return redirect(url_for("index"))

        article_to_edit = {
            "id": article_id,
            "reference_name": reference_name,
            "title": title,
            "author": author,
            "year": year,
            "journal": journal,
            "pages": pages,
            "tag": tag,
        }
    else:
        error_message = None

    return render_template(
        "article.html",
        article=article_to_edit,
        is_edit=True,
        reference_name=article_to_edit["reference_name"],
        author=article_to_edit["author"],
        title=article_to_edit["title"],
        year=article_to_edit["year"],
        journal=article_to_edit["journal"],
        pages=article_to_edit["pages"],
        tag=article_to_edit["tag"],
        error=error_message,
    )


@app.route("/inproceedings/<int:inproceedings_id>/delete", methods=["POST"])
def delete_inproceedings_route(inproceedings_id):
    """Delete an inproceedings."""
    delete_inproceedings(db, inproceedings_id)
    return redirect(url_for("index"))


@app.route("/inproceedings/<int:inproceedings_id>/edit", methods=["GET", "POST"])
def edit_inproceedings_route(inproceedings_id):
    """Edit an inproceedings."""
    inproceeding_to_edit = get_inproceeding(db, inproceedings_id)
    if inproceeding_to_edit is None:
        abort(404)

    if request.method == "POST":
        reference_name = request.form.get("reference_name")
        title = request.form.get("title")
        author = request.form.get("author")
        year = request.form.get("year")
        series = request.form.get("series", "")
        pages = request.form.get("pages", "")
        tag = request.form.get("tag", "")

        try:
            year_int = parse_year(year)
        except ValueError as err:
            error_message = str(err)
        else:
            edit_inproceeding(
                db, inproceedings_id, reference_name, title, author,
                year_int, series, pages, tag
            )
            return redirect(url_for("index"))

        inproceeding_to_edit = {
            "id": inproceedings_id,
            "reference_name": reference_name,
            "title": title,
            "author": author,
            "year": year,
            "series": series,
            "pages": pages,
            "tag": tag,
        }
    else:
        error_message = None

    return render_template(
        "inproceeding.html",
        inproceeding=inproceeding_to_edit,
        is_edit=True,
        reference_name=inproceeding_to_edit["reference_name"],
        author=inproceeding_to_edit["author"],
        title=inproceeding_to_edit["title"],
        year=inproceeding_to_edit["year"],
        series=inproceeding_to_edit["series"],
        pages=inproceeding_to_edit["pages"],
        tag=inproceeding_to_edit["tag"],
        error=error_message,
    )


@app.route("/search")
def search():
    """Search for references in the database."""
    query = (request.args.get("user_search") or "").strip()
    return redirect(url_for("index", q=query))

@app.route("/tags", methods=["GET"])
def tags():
    tags = get_tags()
    tag_response = {}
    for tag in tags:
        tag_response[tag["id"]] = tag["tag_name"]
    return tag_response

@app.route("/tags", methods=["POST"])
def post_tags():
    tag_name = request.form.get("tag_name")
    add_tag(db, tag_name)
    return {}, 201



if __name__ == '__main__':
    app.run()
