from datetime import datetime
from typing import Optional, TYPE_CHECKING
from uuid import UUID
from enum import Enum
from sqlmodel import Field, Relationship
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.client import Client
    from app.models.restaurant import Restaurant
    from app.models.order import Order


class ReservationStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    SEATED = "seated"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    NO_SHOW = "no_show"


class Reservation(BaseModel, table=True):
    __tablename__ = "reservations"

    client_id: UUID = Field(foreign_key="clients.id", index=True)
    restaurant_id: UUID = Field(foreign_key="restaurants.id", index=True)
    reservation_time: datetime = Field(index=True)
    party_size: int = Field(default=2, ge=1)
    status: ReservationStatus = Field(default=ReservationStatus.PENDING)
    special_requests: Optional[str] = Field(default=None, max_length=1000)

    client: Optional["Client"] = Relationship(back_populates="reservations")
    restaurant: Optional["Restaurant"] = Relationship(back_populates="reservations")
    orders: list["Order"] = Relationship(back_populates="reservation")
