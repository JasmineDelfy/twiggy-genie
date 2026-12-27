# 🍽️ Twiggy Genie – AI-Powered Restaurant Ordering System

## 📌 About the Project

Twiggy Genie is a web-based restaurant discovery and food ordering application developed to make online food ordering simple and convenient.

The application allows users to explore restaurants, view food menus, search for restaurants, add dishes to their shopping cart, place orders and manage their order history.

It also supports personalized food recommendations based on user preferences.

## ✨ Features

- **Restaurant Listing:** View available restaurants.
- **Restaurant Search:** Search restaurants by name or cuisine.
- **Menu Browsing:** Explore dishes and their prices.
- **User Authentication:** Register and login securely.
- **Personalized Recommendations:** Get food suggestions based on user preferences.
- **Add to Cart:** Add dishes to the shopping cart.
- **Cart Management:** View selected items, quantities and total price.
- **Place Orders:** Submit food orders with a delivery address.
- **Order History:** View previously placed orders.
- **Cancel Orders:** Cancel eligible orders.

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- FastAPI
- SQLAlchemy

### Database
- SQLite

### Authentication
- JWT (JSON Web Token)

### Development Tools
- Visual Studio Code
- Git
- GitHub

## 📂 Project Structure

```text
twiggy-genie/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── auth.py
│   ├── cart.py
│   ├── orders.py
│   ├── seed_data.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/JasmineDelfy/twiggy-genie.git
```

### 2. Open the Project Folder

```bash
cd twiggy-genie
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

```bash
pip install -r backend/requirements.txt
```

### 6. Start the Backend Server

Run this command from the main project folder:

```bash
uvicorn main:app --reload --reload-dir backend --app-dir backend
```

### 7. Open the Frontend

Open the `frontend` folder in Visual Studio Code.

Right-click `index.html` and select **Open with Live Server**.

### 8. Access API Documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

## 🚀 Application Workflow

1. User opens the Twiggy Genie website.
2. User explores available restaurants.
3. User searches for a restaurant and views its menu.
4. User logs into the application.
5. User adds selected dishes to the cart.
6. User reviews the cart and total amount.
7. User enters the delivery address.
8. User places the order.
9. User views order history and manages eligible cancellations.

## 🎯 Project Objective

The main objective of Twiggy Genie is to develop a convenient restaurant ordering platform that simplifies restaurant discovery, food selection, cart management and order processing through a user-friendly web interface.

## 🔮 Future Enhancements

- Online payment integration.
- Live order tracking.
- Restaurant owner dashboard.
- Customer reviews and ratings.
- Advanced AI-based food recommendations.
- Mobile application integration.

## 👩‍💻 Developer

**Jasmine Delfy J S**

Information Technology

Velammal Institute of Technology

Anna University

## 📜 License

This project is developed for academic and educational purposes.
