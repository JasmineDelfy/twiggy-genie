
from database import SessionLocal, Base, engine
from models import Restaurant, Dish

# Create database tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    # Sample restaurants
    restaurants_data = [
        {
            "name": "Spice Garden",
            "address": "Chennai, Tamil Nadu",
            "cuisine": "Indian",
            "is_veg": False,
            "rating": 4.5,
            "is_open": True,
            "prep_time": 25
        },
        {
            "name": "Green Leaf",
            "address": "Chennai, Tamil Nadu",
            "cuisine": "South Indian",
            "is_veg": True,
            "rating": 4.7,
            "is_open": True,
            "prep_time": 20
        },
        {
            "name": "Pizza Corner",
            "address": "Chennai, Tamil Nadu",
            "cuisine": "Italian",
            "is_veg": False,
            "rating": 4.2,
            "is_open": True,
            "prep_time": 30
        }
    ]

    for data in restaurants_data:
        existing = db.query(Restaurant).filter(
            Restaurant.name == data["name"]
        ).first()

        if not existing:
            db.add(Restaurant(**data))

    db.commit()

    # Add sample dishes
    dishes_data = [
        {
            "name": "Paneer Butter Masala",
            "description": "Creamy paneer curry",
            "price": 220,
            "is_veg": True,
            "spice_level": "Medium",
            "allergens": "Milk",
            "restaurant_name": "Spice Garden"
        },
        {
            "name": "Chicken Biryani",
            "description": "Traditional chicken biryani",
            "price": 250,
            "is_veg": False,
            "spice_level": "Hot",
            "allergens": "None",
            "restaurant_name": "Spice Garden"
        },
        {
            "name": "Masala Dosa",
            "description": "Crispy dosa with potato filling",
            "price": 100,
            "is_veg": True,
            "spice_level": "Mild",
            "allergens": "None",
            "restaurant_name": "Green Leaf"
        },
        {
            "name": "Margherita Pizza",
            "description": "Classic cheese pizza",
            "price": 180,
            "is_veg": True,
            "spice_level": "Mild",
            "allergens": "Milk, Gluten",
            "restaurant_name": "Pizza Corner"
        }
    ]

    for data in dishes_data:
        restaurant_name = data.pop("restaurant_name")

        restaurant = db.query(Restaurant).filter(
            Restaurant.name == restaurant_name
        ).first()

        existing_dish = db.query(Dish).filter(
            Dish.name == data["name"],
            Dish.restaurant_id == restaurant.id
        ).first()

        if restaurant and not existing_dish:
            db.add(
                Dish(
                    **data,
                    restaurant_id=restaurant.id
                )
            )

    db.commit()

    print("Restaurant and dish data added successfully!")

finally:
    db.close()
