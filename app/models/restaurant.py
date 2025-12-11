from typing import Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.reservation import Reservation
    from app.models.menu import MenuItem
    from app.models.note import Note


class Restaurant(BaseModel, table=True):
    __tablename__ = "restaurants"

    name: str = Field(max_length=255, index=True)
    address: str = Field(max_length=500)
    city: str = Field(max_length=100)
    state: str = Field(max_length=50)
    zip_code: str = Field(max_length=20)
    phone: Optional[str] = Field(default=None, max_length=20)
    email: Optional[str] = Field(default=None, max_length=255)

    reservations: list["Reservation"] = Relationship(back_populates="restaurant")
    menu_items: list["MenuItem"] = Relationship(back_populates="restaurant")
    notes: list["Note"] = Relationship(back_populates="restaurant")
