
from fastapi import FastAPI, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from auth import router as auth_router, get_current_user
from database import Base, engine, get_db
from auth import router as auth_router
from cart import router as cart_router
from models import User, Restaurant, Dish, CartItem, Order, OrderItem
from orders import router as orders_router


app = FastAPI(
    title="Twiggy Commerce API",
    description="AI-powered restaurant ordering system",
    version="1.0.0"
)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "https://twiggy-genie-kydw.vercel.app"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router)
app.include_router(cart_router)
app.include_router(orders_router)

Base.metadata.create_all(bind=engine)
import seed_data


@app.get("/")
def home():
    return {
        "message": "Welcome to Twiggy Commerce API!",
        "status": "Running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Get all restaurants
@app.get("/restaurants")
def get_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()


# Search restaurants using filters
@app.get("/restaurants/search")
def search_restaurants(
    cuisine: str | None = None,
    diet: str | None = None,
    max_price: float | None = Query(default=None, ge=0),
    min_rating: float | None = Query(default=None, ge=0, le=5),
    is_open: bool | None = None,
    db: Session = Depends(get_db)
):
    if diet is not None and diet.lower() not in ["veg", "non-veg"]:
        raise HTTPException(
            status_code=400,
            detail="Diet must be veg or non-veg"
        )

    query = db.query(Restaurant)

    # Join dishes when food preference or price is selected
    if diet is not None or max_price is not None:
        query = query.join(
            Dish,
            Restaurant.id == Dish.restaurant_id
        )

    if cuisine:
        query = query.filter(
            Restaurant.cuisine.ilike(f"%{cuisine}%")
        )

    if diet is not None:
        query = query.filter(
            Dish.is_veg == (diet.lower() == "veg")
        )

    if max_price is not None:
        query = query.filter(Dish.price <= max_price)

    if min_rating is not None:
        query = query.filter(
            Restaurant.rating >= min_rating
        )

    if is_open is not None:
        query = query.filter(
            Restaurant.is_open == is_open
        )

    return query.distinct().all()


# Get all dishes
@app.get("/dishes")
def get_dishes(db: Session = Depends(get_db)):
    return db.query(Dish).all()


# Get dishes from a particular restaurant
@app.get("/restaurants/{restaurant_id}/dishes")
def get_restaurant_dishes(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    return db.query(Dish).filter(
        Dish.restaurant_id == restaurant_id
    ).all()

@app.get("/restaurants/{restaurant_id}/details")
def get_restaurant_details(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    dishes = db.query(Dish).filter(
        Dish.restaurant_id == restaurant_id
    ).all()

    return {
        "restaurant": {
            "id": restaurant.id,
            "name": restaurant.name,
            "address": restaurant.address,
            "cuisine": restaurant.cuisine,
            "rating": restaurant.rating,
            "is_veg": restaurant.is_veg,
            "is_open": restaurant.is_open
        },
        "dishes": [
            {
                "id": dish.id,
                "name": dish.name,
                "description": dish.description,
                "price": dish.price,
                "is_veg": dish.is_veg
            }
            for dish in dishes
        ]
    }
@app.get("/recommendations")
def get_recommendations(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    dishes = db.query(Dish).join(
        Restaurant,
        Dish.restaurant_id == Restaurant.id
    ).filter(
        Dish.price <= user.default_budget,
        Restaurant.is_open == True
    ).all()

    recommendations = []

    user_allergens = [
        a.strip().lower()
        for a in (user.allergens or "").split(",")
        if a.strip().lower() not in ["", "none", "no"]
    ]

    for dish in dishes:

        if user.diet == "veg" and not dish.is_veg:
            continue

        dish_allergens = [
            a.strip().lower()
            for a in (dish.allergens or "").split(",")
        ]

        if any(a in dish_allergens for a in user_allergens):
            continue
        restaurant = db.query(Restaurant).filter(
          Restaurant.id == dish.restaurant_id
        ).first()
        recommendations.append({
            "dish_id": dish.id,
            "dish_name": dish.name,
            "price": dish.price,
            "is_veg": dish.is_veg,
            "restaurant": restaurant.name if restaurant else None
        })

    return {
        "user": user.name,
        "diet": user.diet,
        "budget": user.default_budget,
        "recommendations": recommendations
    }
@app.get("/dishes/search")
def search_dishes(
    keyword: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    dishes = db.query(Dish).filter(
        Dish.name.ilike(f"%{keyword}%")
    ).all()

    return {
        "keyword": keyword,
        "count": len(dishes),
        "results": [
            {
                "id": dish.id,
                "name": dish.name,
                "price": dish.price,
                "is_veg": dish.is_veg
            }
            for dish in dishes
        ]
    }