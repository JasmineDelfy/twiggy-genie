# 🍽️ Twiggy Genie

## AI-Powered Restaurant Ordering System

### About the Project
Twiggy Genie is a web-based restaurant discovery
and food ordering application.

It allows users to explore restaurants, view food
menus, add dishes to their shopping cart, place
orders and manage their order history.

### Features
- Restaurant Listing
- Restaurant Search
- Food Menu Display
- User Authentication
- Add to Cart
- Shopping Cart Management
- Place Order
- Order History
- Cancel Order

### Technologies Used

Frontend:
- HTML
- CSS
- JavaScript

Backend:
- Python
- FastAPI
- SQLAlchemy

Database:
- SQLite

Authentication:
- JWT

### Project Structure

twiggy-genie/
|
|-- backend/
|-- frontend/
|-- .gitignore
|-- README.md

### How to Run the Project

1. Install Python.
2. Install the required packages:

   pip install -r backend/requirements.txt

3. Start the backend:

   uvicorn main:app --reload --reload-dir backend --app-dir backend

4. Open the frontend folder in VS Code.
5. Run index.html using Live Server.

### API Documentation

After starting the backend, open:

http://127.0.0.1:8000/docs

### Project Objective

To develop a convenient restaurant ordering
application with restaurant discovery, menu
browsing and order management features.