# TeamBoard Backend

AI-powered Knowledge Base B2B API built with Django REST Framework.

## Setup

1. **Start PostgreSQL** (requires Docker Desktop running):

```bash
docker compose up -d
```

2. **Create virtual environment and install dependencies**:

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

3. **Configure environment** — copy `.env.example` to `.env` and adjust if needed.

4. **Run migrations and seed data**:

```bash
python manage.py migrate
python manage.py seed_kb
```

5. **Start the development server**:

```bash
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | Public | Register a company |
| POST | `/api/auth/login/` | Public | Login and get JWT |
| POST | `/api/kb/query/` | JWT | Search knowledge base |
| GET | `/api/admin/usage-summary/` | JWT + Admin | Usage dashboard |

## Admin Access

To test the admin usage summary endpoint, promote a user in PGAdmin:

```sql
UPDATE api_company SET role = 'admin' WHERE user_id = 1;
```

Then log in again and use the new JWT token.

## Postman

Import `TeamBoard.postman_collection.json` and set the `admin_access_token` variable after promoting a user to admin.
