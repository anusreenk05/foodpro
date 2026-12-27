# 🍔 FoodPro: Restaurant Management System

A Django web application that connects restaurants and their customers. Sellers manage menus and track bookings, while customers browse food items and place orders.

> 🎓 A shared project from a full-stack web development internship.

## ✨ Features

### 👤 Customers
- Register and log in
- Browse food items and view details
- Place orders with a chosen quantity
- View booking history and profile

### 🏪 Sellers
- Register and log in
- Add, update and remove menu items with images
- View customer bookings

### 🔐 Admin
- Manage users, sellers, products and bookings at `/admin/`

## 🛠️ Tech Stack

- Python 3.13 and Django 6.0.5
- SQLite
- HTML, CSS and Bootstrap 4.4

## ⚙️ How to Run

Requires Python 3.12 or higher.

```bash
git clone https://github.com/YOUR-USERNAME/foodpro.git
cd foodpro
python -m venv env
env\Scripts\activate        # Linux/macOS: source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

## 📊 Project Structure

```
foodpro/
├── foodpro/     # Settings and main URLs
├── sellerapp/   # Seller and menu features
├── userapp/     # Customer and booking features
├── template/    # HTML templates
├── static/      # CSS, JS and images
├── media/       # Uploaded images
└── manage.py
```

## ⚠️ Known Limitations

This is a learning project and is not ready for production.

- Passwords are stored in plain text
- Debug mode is enabled
- Some views do not check the login session
- No email verification

## 🚀 Future Improvements

- Password hashing
- Search and filters
- Logout and order status tracking
- Online payments
- Ratings and reviews

## 📄 License

MIT License. See [LICENSE](LICENSE).

## 👩‍💻 Repository

Maintained by **Anusree N K**, BCA student, St. Thomas College (Autonomous), Thrissur
