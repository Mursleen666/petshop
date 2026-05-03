# PetStore Pro - Django Pet Online Store

A full-featured Pet Online Store management system built with Django + Django REST Framework.

## Features
- **Dashboard** with stats overview
- **Pets** – CRUD for dogs, cats, birds, fish, rabbits, hamsters, reptiles
- **Products** – CRUD for pet accessories/food with categories
- **Customers** – Customer management
- **Orders** – Order management with status tracking (pending → confirmed → shipped → delivered)
- **REST API** – Full RESTful API with DRF Browsable API at `/api/`
- **Django Admin** – Built-in admin panel at `/admin/`

## REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/api/pets/` | List / Create pets |
| GET/PUT/DELETE | `/api/pets/{id}/` | Retrieve / Update / Delete pet |
| GET | `/api/pets/available/` | Only available pets |
| POST | `/api/pets/{id}/toggle_availability/` | Toggle availability |
| GET/POST | `/api/products/` | List / Create products |
| GET | `/api/products/by_category/?category_id=1` | Filter by category |
| GET/POST | `/api/customers/` | List / Create customers |
| GET | `/api/customers/{id}/orders/` | Customer's orders |
| GET/POST | `/api/orders/` | List / Create orders |
| GET | `/api/orders/by_status/?status=pending` | Filter by status |
| POST | `/api/orders/{id}/add_item/` | Add item to order |
| POST | `/api/orders/{id}/change_status/` | Update order status |
| GET/POST | `/api/categories/` | List / Create categories |

## Setup Instructions

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py migrate
```

### 3. Create admin user (optional)
```bash
python manage.py createsuperuser
```

### 4. Start the development server
```bash
python manage.py runserver
```

### 5. Open in browser
- Web UI: http://127.0.0.1:8000/
- REST API: http://127.0.0.1:8000/api/
- Admin: http://127.0.0.1:8000/admin/

## Project Structure
```
pet_store/
├── manage.py
├── requirements.txt
├── db.sqlite3          (auto-created after migrate)
├── project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/
│   ├── models.py       # Category, Pet, Product, Customer, Order, OrderItem
│   ├── views.py        # Web views (CRUD)
│   ├── api_views.py    # DRF ViewSets
│   ├── serializers.py  # DRF Serializers
│   ├── forms.py        # Django ModelForms
│   ├── urls.py         # Web URL patterns
│   ├── api_urls.py     # API URL patterns
│   ├── admin.py        # Admin config
│   └── migrations/
└── templates/
    ├── base.html
    ├── index.html      # Dashboard
    ├── form.html       # Generic form
    ├── pets/
    ├── products/
    ├── customers/
    ├── orders/
    └── categories/
```
