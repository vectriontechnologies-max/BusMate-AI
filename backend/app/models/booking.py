from sqlalchemy import Column

from sqlalchemy import Integer

from sqlalchemy import String

from app.core.database import Base


class Booking(Base):

    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)

    passenger_name = Column(String)

    source = Column(String)

    destination = Column(String)

    seat_number = Column(String)

    bus_number = Column(String)

    booking_status = Column(String)