from sqlalchemy import (
    Text,
)
from sqlalchemy.orm import (
    mapped_column,
    Mapped,
)

from database import db


class Tag(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    tag_name: Mapped[str] = mapped_column(Text)

