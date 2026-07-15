from app.database import SessionLocal
from app.models.sprint1 import MenuItem
from sqlalchemy import func

def seed_menu_items():
    # Create a new database session (connection).
    db = SessionLocal()

    # # Count how many menu items already exist.
    # existing_items = db.query(MenuItem).count()

    # # If at least one menu item already exists,
    # # stop here to avoid inserting duplicates.
    # if existing_items > 0:
    #     db.close()
    #     return

    menu_items = [
        MenuItem(name="Margherita Pizza", category="Pizza", price = 12.50),
        MenuItem(name="Ceaser Salad", category="Salad", price=8.5),
        MenuItem(name="Coke", category="Drink", price=2.5),
        MenuItem(name="Cheesecake", category="Dessert", price=5)
        
    ]

    # check every menu item individiually

    for item in menu_items:
        # search for an exisiting menu item with same name
        # ignoring upper and lower cases

        existing_item = (
            # sql says lets work with this table
            db.query(MenuItem)
            .filter(func.lower(MenuItem.name) == item.name.lower())
            .first()
        )
    # if it does not exist, insert it.

        if existing_item is None:
            db.add(
                MenuItem(
                    name=item.name,
                    category=item.category,
                    price=item.price
                )

            )
    # db.add_all(menu_items)
    db.commit()
    db.close()