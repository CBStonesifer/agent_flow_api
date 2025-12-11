import random
from datetime import datetime, timedelta
from decimal import Decimal
from sqlmodel import Session
from app.models import (
    Client, Restaurant, Reservation, ReservationStatus,
    MenuItem, Order, OrderItem, OrderStatus, Note, NoteType
)
from app.utils.database import engine, create_db_and_tables

FIRST_NAMES = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
               "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
               "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Lisa", "Daniel", "Nancy"]

LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
              "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
              "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White"]

RESTAURANTS = [
    ("The Golden Fork", "123 Main St", "Austin", "TX", "78701"),
    ("Bella Italia", "456 Oak Ave", "Austin", "TX", "78702"),
    ("Sushi Master", "789 Elm Blvd", "Austin", "TX", "78703"),
    ("Steakhouse Prime", "321 Cedar Ln", "Austin", "TX", "78704"),
    ("Taco Fiesta", "654 Pine Dr", "Austin", "TX", "78705"),
]

MENU_CATEGORIES = {
    "Appetizers": [
        ("Bruschetta", 8.99), ("Calamari", 12.99), ("Spring Rolls", 7.99),
        ("Soup of the Day", 6.99), ("Caesar Salad", 9.99)
    ],
    "Main Course": [
        ("Grilled Salmon", 24.99), ("Ribeye Steak", 34.99), ("Chicken Parmesan", 18.99),
        ("Pasta Carbonara", 16.99), ("Fish Tacos", 14.99), ("Lobster Tail", 44.99)
    ],
    "Desserts": [
        ("Tiramisu", 8.99), ("Cheesecake", 7.99), ("Chocolate Lava Cake", 9.99),
        ("Ice Cream Sundae", 6.99)
    ],
    "Beverages": [
        ("Soda", 2.99), ("Iced Tea", 2.99), ("Coffee", 3.99),
        ("Glass of Wine", 9.99), ("Craft Beer", 7.99)
    ]
}

NOTE_CONTENTS = [
    (NoteType.PREFERENCE, "Prefers booth seating near window"),
    (NoteType.PREFERENCE, "Likes extra bread with meals"),
    (NoteType.ALLERGY, "Allergic to shellfish - IMPORTANT"),
    (NoteType.ALLERGY, "Gluten intolerant - needs GF options"),
    (NoteType.ALLERGY, "Peanut allergy - severe"),
    (NoteType.BEHAVIOR, "Very generous tipper"),
    (NoteType.BEHAVIOR, "Tends to arrive 10 mins early"),
    (NoteType.VIP, "Local food blogger - comp dessert"),
    (NoteType.VIP, "Restaurant investor - priority seating"),
    (NoteType.GENERAL, "Celebrating anniversary next visit"),
    (NoteType.GENERAL, "Referred by another regular"),
]

STAFF_NAMES = ["Alice Manager", "Bob Host", "Carol Server", "Dave Bartender"]


def populate_database():
    create_db_and_tables()

    with Session(engine) as session:
        clients = []
        for i in range(50):
            client = Client(
                first_name=random.choice(FIRST_NAMES),
                last_name=random.choice(LAST_NAMES),
                email=f"client{i + 1}@example.com",
                phone=f"512-555-{1000 + i:04d}"
            )
            session.add(client)
            clients.append(client)
        session.commit()
        for c in clients:
            session.refresh(c)
        print(f"Created {len(clients)} clients")

        restaurants = []
        for name, address, city, state, zip_code in RESTAURANTS:
            restaurant = Restaurant(
                name=name,
                address=address,
                city=city,
                state=state,
                zip_code=zip_code,
                phone=f"512-555-{random.randint(1000, 9999)}",
                email=f"info@{name.lower().replace(' ', '')}.com"
            )
            session.add(restaurant)
            restaurants.append(restaurant)
        session.commit()
        for r in restaurants:
            session.refresh(r)
        print(f"Created {len(restaurants)} restaurants")

        menu_items = []
        for restaurant in restaurants:
            for category, items in MENU_CATEGORIES.items():
                for name, price in items:
                    item = MenuItem(
                        restaurant_id=restaurant.id,
                        name=name,
                        description=f"Delicious {name.lower()} prepared fresh daily",
                        price=Decimal(str(price)),
                        category=category,
                        is_available=random.random() > 0.1
                    )
                    session.add(item)
                    menu_items.append(item)
        session.commit()
        for m in menu_items:
            session.refresh(m)
        print(f"Created {len(menu_items)} menu items")

        reservations = []
        now = datetime.utcnow()
        for _ in range(200):
            days_offset = random.randint(-60, 30)
            hour = random.choice([11, 12, 13, 17, 18, 19, 20, 21])
            res_time = now.replace(hour=hour, minute=random.choice([0, 15, 30, 45])) + timedelta(days=days_offset)

            if days_offset < -7:
                status = random.choice(
                    [ReservationStatus.COMPLETED, ReservationStatus.NO_SHOW, ReservationStatus.CANCELLED])
            elif days_offset < 0:
                status = random.choice(
                    [ReservationStatus.COMPLETED, ReservationStatus.COMPLETED, ReservationStatus.NO_SHOW])
            else:
                status = random.choice([ReservationStatus.PENDING, ReservationStatus.CONFIRMED])

            reservation = Reservation(
                client_id=random.choice(clients).id,
                restaurant_id=random.choice(restaurants).id,
                reservation_time=res_time,
                party_size=random.randint(1, 8),
                status=status,
                special_requests=random.choice(
                    [None, "Birthday celebration", "Anniversary dinner", "Window seat please", "Quiet table"])
            )
            session.add(reservation)
            reservations.append(reservation)
        session.commit()
        for res in reservations:
            session.refresh(res)
        print(f"Created {len(reservations)} reservations")

        orders = []
        completed_reservations = [r for r in reservations if r.status == ReservationStatus.COMPLETED]
        for reservation in completed_reservations:
            order = Order(
                reservation_id=reservation.id,
                status=OrderStatus.COMPLETED,
                total=Decimal("0.00")
            )
            session.add(order)
            orders.append(order)
        session.commit()
        for o in orders:
            session.refresh(o)
        print(f"Created {len(orders)} orders")

        order_item_count = 0
        for order in orders:
            reservation = next(r for r in reservations if r.id == order.reservation_id)
            restaurant_menu = [m for m in menu_items if m.restaurant_id == reservation.restaurant_id]

            num_items = random.randint(2, 6)
            order_total = Decimal("0.00")

            for menu_item in random.sample(restaurant_menu, min(num_items, len(restaurant_menu))):
                quantity = random.randint(1, 3)
                order_item = OrderItem(
                    order_id=order.id,
                    menu_item_id=menu_item.id,
                    quantity=quantity,
                    price_at_time=menu_item.price,
                    notes=random.choice([None, None, "Extra sauce", "No onions", "Well done"])
                )
                session.add(order_item)
                order_total += menu_item.price * quantity
                order_item_count += 1

            order.total = order_total
            session.add(order)
        session.commit()
        print(f"Created {order_item_count} order items")

        note_count = 0
        for client in random.sample(clients, 30):
            num_notes = random.randint(1, 3)
            for _ in range(num_notes):
                note_type, content = random.choice(NOTE_CONTENTS)
                note = Note(
                    client_id=client.id,
                    restaurant_id=random.choice([None] + [r.id for r in restaurants]),
                    note_type=note_type,
                    content=content,
                    created_by=random.choice(STAFF_NAMES)
                )
                session.add(note)
                note_count += 1
        session.commit()
        print(f"Created {note_count} notes")

        print("\nDatabase populated successfully!")


if __name__ == "__main__":
    populate_database()
