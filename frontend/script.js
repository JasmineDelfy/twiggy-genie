
const API_URL = "https://twiggy-genie-i5ka.onrender.com";

// Load restaurants from backend
async function loadRestaurants() {
    const restaurantList = document.getElementById("restaurantList");

    try {
        const response = await fetch(`${API_URL}/restaurants`);

        if (!response.ok) {
            throw new Error("Unable to load restaurants");
        }

        const restaurants = await response.json();

        restaurantList.innerHTML = "";

        if (restaurants.length === 0) {
            restaurantList.innerHTML = "<p>No restaurants found.</p>";
            return;
        }

        restaurants.forEach(restaurant => {
            const card = document.createElement("div");
            card.className = "restaurant-card";
                card.innerHTML = `
                <h3>${restaurant.name}</h3>
                <p>${restaurant.cuisine || "Various Cuisine"}</p>
                <p>⭐ ${restaurant.rating}</p>
                <p>${restaurant.address || ""}</p>
                <p>${restaurant.is_open ? "Open" : "Closed"}</p>
                <button class="menu-btn">View Menu</button>
`;
card.querySelector(".menu-btn").addEventListener("click", () => {
    loadMenu(restaurant.id);
});   

            restaurantList.appendChild(card);
        });

    } catch (error) {
        restaurantList.innerHTML =
            "<p>Unable to connect to backend. Please start the server.</p>";
        console.error(error);
    }
}

// Search restaurants
async function searchRestaurants() {
    const searchValue = document
        .getElementById("searchInput")
        .value.trim()
        .toLowerCase();

    const restaurantList = document.getElementById("restaurantList");

    restaurantList.innerHTML = "<p>Searching...</p>";

    try {
        const response = await fetch(`${API_URL}/restaurants`);

        if (!response.ok) {
            throw new Error("Restaurant search failed");
        }

        const restaurants = await response.json();

        const filteredRestaurants = restaurants.filter(restaurant =>
            restaurant.name.toLowerCase().includes(searchValue) ||
            (restaurant.cuisine || "").toLowerCase().includes(searchValue)
        );

        restaurantList.innerHTML = "";

        if (filteredRestaurants.length === 0) {
            restaurantList.innerHTML =
                "<p>No matching restaurants found.</p>";
            return;
        }

        filteredRestaurants.forEach(restaurant => {
            const card = document.createElement("div");
            card.className = "restaurant-card";

            card.innerHTML = `
                <h3>${restaurant.name}</h3>
                <p>${restaurant.cuisine || "Various Cuisine"}</p>
                <p>⭐ ${restaurant.rating}</p>
                <p>${restaurant.address || ""}</p>
                <p>${restaurant.is_open ? "Open" : "Closed"}</p>
                <button class="menu-btn">View Menu</button>
            `;

            card.querySelector(".menu-btn").addEventListener("click", () => {
                loadMenu(restaurant.id);
            });

            restaurantList.appendChild(card);
        });

    } catch (error) {
        restaurantList.innerHTML =
            "<p>Restaurant search failed.</p>";
        console.error(error);
    }
}
async function loadMenu(restaurantId) {
    const menuList = document.getElementById("menuList");

    menuList.innerHTML = "<p>Loading menu...</p>";

    try {
        const response = await fetch(
            `${API_URL}/restaurants/${restaurantId}/dishes`
        );

        if (!response.ok) {
            throw new Error("Unable to load menu");
        }

        const dishes = await response.json();

        menuList.innerHTML = "";

        if (dishes.length === 0) {
            menuList.innerHTML = "<p>No dishes available.</p>";
            return;
        }

        dishes.forEach(dish => {
            const card = document.createElement("div");
            card.className = "restaurant-card";
            
            card.innerHTML = `
            <h3>${dish.name}</h3>
            <p>${dish.description || ""}</p>
            <p>Price: ₹${dish.price}</p>
            <p>${dish.is_veg ? "Vegetarian" : "Non-Vegetarian"}</p>
            <button class="add-cart-btn">Add to Cart</button>
`;

card.querySelector(".add-cart-btn").addEventListener("click", () => {
    addToCart(dish.id);
});

            menuList.appendChild(card);
        });

        document.getElementById("menu").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        menuList.innerHTML = "<p>Unable to load menu.</p>";
        console.error(error);
    }
}
async function loginUser() {
    const email = document.getElementById("loginEmail").value;
    const password = document.getElementById("loginPassword").value;
    const message = document.getElementById("loginMessage");

    if (!email || !password) {
        message.textContent = "Please enter email and password.";
        return;
    }

    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                password: password
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Login failed");
        }

        localStorage.setItem("access_token", data.access_token);

        message.textContent = "Login successful!";
        await loadCart();
        
    } catch (error) {
        message.textContent = error.message;
        console.error(error);
    }
}
async function addToCart(dishId) {
    const token = localStorage.getItem("access_token");

    if (!token) {
        alert("Please login first!");
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/cart/add?dish_id=${dishId}&quantity=1`,
            {
                method: "POST",
                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(data.detail));
        }

        alert("Item added to cart successfully!");
        await loadCart();

    } catch (error) {
        console.error("Add to cart error:", error);
        alert("Add to cart failed: " + error.message);
    }
    console.log("loadCart function called");
}
async function loadMenu(restaurantId) {
    const menuList = document.getElementById("menuList");

    menuList.innerHTML = "<p>Loading menu...</p>";

    try {
        const response = await fetch(
            `${API_URL}/restaurants/${restaurantId}/dishes`
        );

        if (!response.ok) {
            throw new Error("Unable to load menu");
        }

        const dishes = await response.json();

        menuList.innerHTML = "";

        if (dishes.length === 0) {
            menuList.innerHTML = "<p>No dishes available.</p>";
            return;
        }

        dishes.forEach(dish => {
            const card = document.createElement("div");
            card.className = "restaurant-card";

            card.innerHTML = `
                <h3>${dish.name}</h3>
                <p>${dish.description || ""}</p>
                <p>Price: ₹${dish.price}</p>
                <p>${dish.is_veg ? "Vegetarian" : "Non-Vegetarian"}</p>
                <button class="add-cart-btn">Add to Cart</button>
            `;

            card.querySelector(".add-cart-btn")
                .addEventListener("click", () => {
                    addToCart(dish.id);
                });

            menuList.appendChild(card);
        });

        document.getElementById("menu").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        menuList.innerHTML = "<p>Unable to load menu.</p>";
        console.error("Menu error:", error);
    }
}
async function loadCart() {
    const token = localStorage.getItem("access_token");
    const cartList = document.getElementById("cartList");
    const cartTotal = document.getElementById("cartTotal");

    if (!token) {
        cartList.innerHTML = "<p>Please login to view your cart.</p>";
        return;
    }

    try {
        const response = await fetch(`${API_URL}/cart/`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load cart");
        }

        cartList.innerHTML = "";

        if (!data.items || data.items.length === 0) {
            cartList.innerHTML = "<p>Your cart is empty.</p>";
            cartTotal.textContent = "Total: ₹0";
            return;
        }

        data.items.forEach(item => {
            const card = document.createElement("div");
            card.className = "restaurant-card";

            card.innerHTML = `
                <h3>${item.dish}</h3>
                <p>Price: ₹${item.price}</p>
                <p>Quantity: ${item.quantity}</p>
                <p>Subtotal: ₹${item.subtotal}</p>
            `;

            cartList.appendChild(card);
        });

        cartTotal.textContent = `Total: ₹${data.total}`;

    } catch (error) {
        cartList.innerHTML = "<p>Unable to load cart.</p>";
        console.error("Cart error:", error);
    }
}async function placeOrder() {
    const token = localStorage.getItem("access_token");
    const address = document.getElementById("deliveryAddress").value.trim();

    if (!token) {
        alert("Please login first!");
        return;
    }

    if (!address) {
        alert("Please enter your delivery address!");
        return;
    }

    try {
        const response = await fetch(`${API_URL}/orders/place`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify({
                delivery_address: address
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(data.detail));
        }

        alert("Order placed successfully!");
        await loadCart();

    } catch (error) {
        alert("Order failed: " + error.message);
        console.error(error);
    }
}
async function loadOrders() {
    const token = localStorage.getItem("access_token");
    const orderList = document.getElementById("orderList");

    if (!token) {
        orderList.innerHTML = "<p>Please login first.</p>";
        return;
    }

    orderList.innerHTML = "<p>Loading orders...</p>";

    try {
        const response = await fetch(`${API_URL}/orders/`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(data.detail));
        }

        orderList.innerHTML = "";

        if (!data.orders || data.orders.length === 0) {
            orderList.innerHTML = "<p>No previous orders found.</p>";
            return;
        }

        data.orders.forEach(order => {
            const card = document.createElement("div");
            card.className = "restaurant-card";

            let itemsHTML = "";

            order.items.forEach(item => {
                itemsHTML += `
                    <p>${item.dish} -
                    Quantity: ${item.quantity} -
                    Price: ₹${item.price}</p>
                `;
            });

          card.innerHTML = `
    <h3>Order #${order.order_id}</h3>
    <p>Total Amount: ₹${order.total_amount}</p>
    <p>Status: <strong>${order.status}</strong></p>
    <p>Delivery Address: ${order.delivery_address}</p>
    <h4>Ordered Items:</h4>
    ${itemsHTML}
    ${order.status === "Placed" ? `
        <button class="cancel-order-btn"
            onclick="cancelOrder(${order.order_id})">
            Cancel Order
        </button>
    ` : ""}
`;

            orderList.appendChild(card);
        });

    } catch (error) {
        orderList.innerHTML = "<p>Unable to load orders.</p>";
        console.error("Orders error:", error);
    }
}
async function cancelOrder(orderId) {
    const token = localStorage.getItem("access_token");

    if (!confirm("Are you sure you want to cancel this order?")) {
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/orders/${orderId}/cancel`,
            {
                method: "DELETE",
                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(data.detail));
        }

        alert("Order cancelled successfully!");
        await loadOrders();

    } catch (error) {
        alert("Cancellation failed: " + error.message);
        console.error(error);
    }
}
document.addEventListener("DOMContentLoaded", loadRestaurants);