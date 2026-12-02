# 👗 E-Fashion – Online Cloth Shopping Website

E-Fashion is a web-based e-commerce application built with **Django** where customers can browse clothing products, add them to a cart, place orders and track them, while the admin manages products, customers and order status.

---

## 📌 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [File Descriptions](#-file-descriptions)
- [Database Models](#-database-models)
- [URL Routes](#-url-routes)
- [Installation & Setup](#-installation--setup)
- [Running on Windows (server.bat)](#-running-on-windows-serverbat)
- [Configuration Notes](#-configuration-notes)
- [Future Improvements](#-future-improvements)
- [Contributing](#-contributing)
- [Author](#-author)

---

## ✨ Features

### 👤 Customer / User
- Register a new account and log in / log out
- Forgot / reset password
- Browse available cloth products
- Add products to the cart and view the cart
- Place orders and view order history (**My Orders**)
- Manage delivery address
- Contact the store through a contact form

### 🛠️ Admin
- Admin login and dashboard
- Add new products (name, cost, description, image)
- View and manage all products (soft delete supported)
- View registered customers
- View customer orders
- Track orders by status: **Approved**, **Rejected**, **Delivered**

---

## 🧰 Tech Stack

| Layer      | Technology                      |
|------------|---------------------------------|
| Backend    | Python, Django 2.2.x            |
| Database   | SQLite3 (default)               |
| Frontend   | HTML, CSS, Bootstrap (`form-control` classes), JavaScript |
| Media      | Django media handling (product images) |

---

## 📁 Project Structure

```
E-FASHION/
│
├── manage.py                  # Django command-line utility
├── server.bat                 # Windows script to migrate & run the server
├── db.sqlite3                 # SQLite database (includes sample data)
├── media/                     # Uploaded product images
├── static/                    # Global static files
│
├── clothfashion/              # Django project configuration
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py                # WSGI entry point
│   └── asgi.py                # ASGI entry point
│
└── ecloth/                    # Main application
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── form.py                # Django forms (AddTablet, Register, Login, Contact, Password)
    ├── models.py              # Database models
    ├── tests.py
    ├── urls.py                # App-level URL routes
    ├── views.py               # View functions
    ├── static/                # App static files (CSS/JS/images)
    └── templates/             # HTML templates
```

> Adjust the tree above if your folder layout differs.

---

## 📄 File Descriptions

| File | Description |
|------|-------------|
| `manage.py` | Django's command-line utility (`runserver`, `migrate`, `createsuperuser`, ...). Uses `clothfashion.settings`. |
| `db.sqlite3` | SQLite database with Django tables and the `ecloth_*` tables. Contains sample data: registered users, products and customer orders. |
| `server.bat` | Windows batch file that runs `makemigrations`, `migrate` and `runserver`. |
| `clothfashion/__init__.py` | Marks the folder as a Python package. |
| `clothfashion/settings.py` | Project settings: installed apps (`ecloth`), SQLite database, media and static file paths. |
| `clothfashion/urls.py` | Root URL configuration: `/admin/`, `/ecloth/` (includes `ecloth.urls`), media and static files. |
| `clothfashion/wsgi.py` | WSGI entry point for deployment. |
| `clothfashion/asgi.py` | ASGI entry point for async-capable servers. |
| `ecloth/__init__.py` | Marks the app as a Python package. |
| `ecloth/apps.py` | App configuration (`EclothConfig`). |
| `ecloth/models.py` | Database models (`customerOrder`, `UserOrder`, `productdetails`, `RegisterData`, `ContactData`). |
| `ecloth/form.py` | Form classes: `AddTabletForm`, `RegisterForm`, `LoginForm`, `ContactForm`, `PasswordForm`. |
| `ecloth/views.py` | View functions for home, registration, login, cart, orders and admin pages. |
| `ecloth/urls.py` | App-level URL routes. |
| `ecloth/admin.py` | Django admin registrations (currently empty). |
| `ecloth/tests.py` | Test cases (currently empty). |

---

## 🗄️ Database Models

| Model             | Purpose                                                       |
|-------------------|---------------------------------------------------------------|
| `RegisterData`    | Stores registered customer details (name, gender, username, email, mobile, address) |
| `productdetails`  | Product catalogue (name, cost, description, upload date, image filename, soft-delete flag) |
| `customerOrder`   | Customer orders (product, quantity, total cost, order date, status, current status – default `PENDING`) |
| `UserOrder`       | Additional order records linked to the logged-in user         |
| `ContactData`     | Messages submitted through the Contact Us form                |

---

## 🔗 URL Routes

All app routes are served under the `/ecloth/` prefix (e.g. `http://127.0.0.1:8000/ecloth/`).

| Route                     | Description                     |
|---------------------------|---------------------------------|
| `/ecloth/`                | Home page                       |
| `/ecloth/register/`       | User registration               |
| `/ecloth/login/`          | Login                           |
| `/ecloth/logout/`         | Logout                          |
| `/ecloth/forgot/`         | Forgot password                 |
| `/ecloth/contact/`        | Contact form                    |
| `/ecloth/userhome/`       | User home                       |
| `/ecloth/viewcart/`       | View cart                       |
| `/ecloth/myorders/`       | User's orders                   |
| `/ecloth/customeraddress/`| Customer delivery address       |
| `/ecloth/adminhome/`      | Admin dashboard                 |
| `/ecloth/adminaddproduct/`| Add product (admin)             |
| `/ecloth/adminviewproduct/`| View products (admin)          |
| `/ecloth/adminviewcustomer/`| View customers (admin)        |
| `/ecloth/adminapprovedorders/` | Approved orders (admin)    |
| `/ecloth/adminrejectedorders/` | Rejected orders (admin)    |
| `/ecloth/admindeliveredorders/`| Delivered orders (admin)   |
| `/admin/`                 | Django built-in admin site      |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.6 – 3.9 (recommended for Django 2.2; see the note below for newer versions)
- pip
- Git

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/E-FASHION.git
   cd E-FASHION
   ```

2. **Create and activate a virtual environment** (recommended)
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux / macOS
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install "django==2.2.12" pillow
   ```
   *(Pillow is required for image uploads.)*

   > Using a newer Python (3.10+)? Install a newer Django (e.g. `pip install django pillow`) and
   > check `settings.py` – options such as `USE_L10N` are deprecated in Django 4+/5.

4. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for Django admin)
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open in browser**
   ```
   http://127.0.0.1:8000/ecloth/
   ```

> **Note:** The included `db.sqlite3` already contains sample data, so you can skip the migration step
> if you want to start with the existing records. Delete it to start with a fresh database.

---

## 🪟 Running on Windows (server.bat)

A helper script is included. Edit the project path inside it to match where you cloned the project, then double-click it:

```bat
cd\
cd C:\PROJECT\E-FASHION
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

---

## ⚙️ Configuration Notes

- **`SECRET_KEY`** – Replace the key in `clothfashion/settings.py` and load it from an environment variable before deploying. Never publish a real production key.
- **`DEBUG`** – Set to `False` in production and fill in `ALLOWED_HOSTS`.
- **Media files** – Uploaded images are stored in `/media/` (`MEDIA_URL = '/media/'`).
- **Database** – SQLite is used by default; switch to MySQL/PostgreSQL in `DATABASES` for production.
- **Passwords** – Make sure passwords are hashed (e.g. Django's `make_password` / built-in `User` model) before using this project in production.

---

## 🔮 Future Improvements

- Online payment gateway integration
- Product categories, search and filters
- Email / SMS order notifications
- Product reviews and ratings
- Use Django's built-in authentication and password hashing
- REST API and responsive UI improvements

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 👨‍💻 Author

**Medha**
