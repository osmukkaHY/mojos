from app import app
from database import db
from sqlalchemy import text
import os
import models.book
import models.article
import models.inproceedings
import models.tag

def setup_db():
    """
      Creating the database
      If database tables already exist, those are dropped before the creation
    """
    db.drop_all()
    db.create_all()
    print("Tables:", list(db.metadata.tables.keys()))

if __name__ == "__main__":
    with app.app_context():
        setup_db()
