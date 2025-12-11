from typing import Optional, TYPE_CHECKING
from uuid import UUID
from enum import Enum
from sqlmodel import Field, Relationship
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.client import Client
    from app.models.restaurant import Restaurant


class NoteType(str, Enum):
    GENERAL = "general"
    PREFERENCE = "preference"
    ALLERGY = "allergy"
    BEHAVIOR = "behavior"
    VIP = "vip"


class Note(BaseModel, table=True):
    __tablename__ = "notes"

    client_id: UUID = Field(foreign_key="clients.id", index=True)
    restaurant_id: Optional[UUID] = Field(default=None, foreign_key="restaurants.id", index=True)
    note_type: NoteType = Field(default=NoteType.GENERAL)
    content: str = Field(max_length=2000)
    created_by: str = Field(max_length=255)

    client: Optional["Client"] = Relationship(back_populates="notes")
    restaurant: Optional["Restaurant"] = Relationship(back_populates="notes")
