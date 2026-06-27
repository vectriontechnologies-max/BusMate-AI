from sqlalchemy import Column

from sqlalchemy import Integer

from sqlalchemy import Float

from sqlalchemy import String

from app.core.database import Base


class GPSLocation(Base):

    __tablename__ = "gps"

    id = Column(Integer, primary_key=True)

    bus_number = Column(String)

    latitude = Column(Float)

    longitude = Column(Float)

    speed = Column(Float)