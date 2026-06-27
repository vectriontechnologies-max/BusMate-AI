from sqlalchemy import Column

from sqlalchemy import Integer

from sqlalchemy import String

from app.core.database import Base


class Bus(Base):

    __tablename__ = "buses"

    id = Column(Integer, primary_key=True)

    bus_number = Column(String)

    route = Column(String)

    driver = Column(String)

    capacity = Column(Integer)

    status = Column(String)