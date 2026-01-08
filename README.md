# 🛒 Django Shop Project

A simple yet well-structured e-commerce backend built with Django.
This project demonstrates clean architecture, session-based cart handling,
order management, and Django admin customization.

---

## 🚀 Features

- Product & Category management
- Session-based shopping cart
- Order & OrderItem system
- Django Admin customization
- Atomic order creation
- Environment-based settings (dev / prod)
- Clean and scalable project structure

---

## 🧱 Tech Stack

- Python 3.x
- Django
- SQLite (development)
- PostgreSQL (production-ready)
- Django Admin
- Session Framework

---

## 📂 Project Structure

```

shop/
├── core/
├── cart/
├── orders/
├── products/
├── accounts/
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── dev.py
│   │   └── prod.py
│   └── urls.py
├── manage.py
└── requirements.txt

````

---

## ⚙️ Setup (Development)

```bash
git clone https://github.com/hosseinpeymanideveloper/shop.git
cd shop
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
````

Create `.env` file:

```env
DJANGO_SECRET_KEY=unsafe-dev-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Run migrations:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## 🧪 Testing Cart Flow

* Add product: `/cart/add/<product_id>/`
* Create order: `/orders/create/`
* Check orders in Django Admin

---

## 🔐 Security Notes

* `.env` is excluded from GitHub
* SECRET_KEY is environment-based
* Ready for production deployment

---

## 🧑‍💻 Author

**Hossein Peymani**
Built as a learning-oriented, production-aware Django project.

---

## 📄 License

MIT License
