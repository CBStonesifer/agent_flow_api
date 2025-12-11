from decimal import Decimal
from typing import Optional, TYPE_CHECKING
from uuid import UUID
from enum import Enum
from sqlmodel import Field, Relationship
from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.reservation import Reservation
    from app.models.menu import MenuItem


class OrderStatus(str, Enum):
    OPEN = "open"
    SUBMITTED = "submitted"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Order(BaseModel, table=True):
    __tablename__ = "orders"

    reservation_id: UUID = Field(foreign_key="reservations.id", index=True)
    status: OrderStatus = Field(default=OrderStatus.OPEN)
    total: Decimal = Field(default=Decimal("0.00"), decimal_places=2, max_digits=10)

    reservation: Optional["Reservation"] = Relationship(back_populates="orders")
    items: list["OrderItem"] = Relationship(back_populates="order")


class OrderItem(BaseModel, table=True):
    __tablename__ = "order_items"

    order_id: UUID = Field(foreign_key="orders.id", index=True)
    menu_item_id: UUID = Field(foreign_key="menu_items.id", index=True)
    quantity: int = Field(default=1, ge=1)
    price_at_time: Decimal = Field(decimal_places=2, max_digits=10)
    notes: Optional[str] = Field(default=None, max_length=500)

    order: Optional["Order"] = Relationship(back_populates="items")
    menu_item: Optional["MenuItem"] = Relationship(back_populates="order_items")
