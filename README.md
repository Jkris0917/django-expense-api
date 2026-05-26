# 📋 Expense Tracker API — Django + DRF

A RESTful API built with Django and Django REST Framework.
Full CRUD with PostgreSQL backend and category-based reporting.

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/expenses/` | List all expenses |
| POST | `/api/expenses/` | Create expense |
| GET | `/api/expenses/<id>/` | Get one expense |
| PUT | `/api/expenses/<id>/` | Update expense |
| DELETE | `/api/expenses/<id>/` | Delete expense |
| GET | `/api/summary/` | Totals by category |

## Tech stack

- Python 3.12
- Django 6.0
- Django REST Framework
- PostgreSQL
- python-dotenv

## Setup

```bash
git clone https://github.com/jkris0917/django-expense-api
cd django-expense-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Create .env file:
# DB_NAME=expense_tracker_django
# DB_USER=postgres
# DB_PASSWORD=yourpassword
# DB_HOST=localhost
# DB_PORT=5432

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## What I learned

- Django project structure and app architecture
- Django ORM — models, migrations, querysets
- Django REST Framework serializers and API views
- Database aggregation with `annotate()` and `Sum()`
- Django Admin panel configuration

---

# 📋 経費管理API — Django + DRF

DjangoとDjango REST Frameworkで作ったRESTful APIです。
PostgreSQLを使った完全なCRUD操作とカテゴリ別集計に対応しています。

## 使い方

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```