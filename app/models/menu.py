from decimal import Decimal
from typing import Optional, TYPE_CHECKING
from uuid import UUID
from sqlmodel import Field, Relationship
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.restaurant import Restaurant
    from app.models.order import OrderItem


class MenuItem(BaseModel, table=True):
    __tablename__ = "menu_items"

    restaurant_id: UUID = Field(foreign_key="restaurants.id", index=True)
    name: str = Field(max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    price: Decimal = Field(decimal_places=2, max_digits=10)
    category: str = Field(max_length=100, index=True)
    is_available: bool = Field(default=True)

    restaurant: Optional["Restaurant"] = Relationship(back_populates="menu_items")
    order_items: list["OrderItem"] = Relationship(back_populates="menu_item")
