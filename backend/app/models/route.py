from sqlalchemy import Column

from sqlalchemy import Integer

from sqlalchemy import String

from app.core.database import Base


class Route(Base):

    __tablename__ = "routes"

    id = Column(Integer, primary_key=True)

    source = Column(String)

    destination = Column(String)

    distance = Column(Integer)