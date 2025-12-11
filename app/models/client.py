from typing import Optional, TYPE_CHECKING
from sqlmodel import Field, Relationship
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.reservation import Reservation
    from app.models.note import Note


class Client(BaseModel, table=True):
    __tablename__ = "clients"

    first_name: str = Field(max_length=100)
    last_name: str = Field(max_length=100)
    email: str = Field(max_length=255, unique=True, index=True)
    phone: Optional[str] = Field(default=None, max_length=20)

    reservations: list["Reservation"] = Relationship(back_populates="client")
    notes: list["Note"] = Relationship(back_populates="client")

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"
