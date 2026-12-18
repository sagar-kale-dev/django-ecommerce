# Django Ecommerce REST API

A beginner-friendly Django REST Framework poc project for a small ecommerce business. It provides product catalog, collections, promotions, reviews, carts, customer profiles, orders, JWT authentication, Django Admin, and interactive API documentation.

This README explains:

- how to create the project from a fresh Python environment;
- how this repository is organized;
- how to configure PostgreSQL and environment variables;
- how to run the project locally or with Docker;
- how to use the API; and
- how Django, REST Framework, models, serializers, viewsets, migrations, and JWT fit together.

---

## Table of contents

1. [What this project does](#what-this-project-does)
2. [Technology stack](#technology-stack)
3. [Prerequisites](#prerequisites)
4. [Project creation: from Python to Django](#project-creation-from-python-to-django)
5. [Run the existing project](#run-the-existing-project)
6. [Environment variables](#environment-variables)
7. [Run with PostgreSQL](#run-with-postgresql)
8. [Run with Docker](#run-with-docker)
9. [Database migrations](#database-migrations)
10. [API overview](#api-overview)
11. [Authentication examples](#authentication-examples)
12. [Django Admin](#django-admin)
13. [API documentation](#api-documentation)
14. [Project structure](#project-structure)
15. [How the code works](#how-the-code-works)
16. [Secrets, exception handling, and logging](#secrets-exception-handling-and-logging)
17. [Useful commands](#useful-commands)
18. [Testing](#testing)
19. [Configuration environments](#configuration-environments)
20. [Troubleshooting](#troubleshooting)
21. [Known project notes](#known-project-notes)

---

## What this project does

The application exposes a JSON REST API for an ecommerce system:

- sign up, log in, refresh JWT tokens, and log out;
- manage an authenticated customer's profile;
- browse products and collections;
- create product reviews;
- manage promotions;
- create carts owned by customers;
- add, update, or remove cart items;
- convert a cart into an order; and
- allow staff users to update order payment status.

The Django Admin interface also allows administrators to manage users, collections, products, promotions, customers, addresses, carts, orders, order items, and reviews.

---

## Technology stack

| Technology                   | Purpose                                                   |
| ---------------------------- | --------------------------------------------------------- |
| Python 3.12                  | Runtime used by the Docker image and project environment  |
| Django 6.1.3                 | Web framework, ORM, migrations, authentication, and Admin |
| Django REST Framework 3.18.3 | REST API framework                                        |
| PostgreSQL                   | Main relational database                                  |
| Simple JWT                   | Access and refresh token authentication                   |
| drf-spectacular              | OpenAPI schema and Swagger UI                             |
| drf-nested-routers           | Nested URLs such as `/api/products/{id}/reviews/`         |
| django-debug-toolbar         | Development-only debugging panel                          |
| psycopg2-binary              | PostgreSQL database driver                                |
| Docker and Docker Compose    | Local containerized deployment                            |

---

## Prerequisites

Before starting, install:

- Python 3.12 or a compatible Python 3 version;
- `pip`;
- PostgreSQL 16 for local PostgreSQL usage, or Docker for containerized usage;
- Git; and
- a terminal or VS Code terminal.

Check Python and pip:

```bash
python3 --version
python3 -m pip --version
```

Check Docker if you plan to use containers:

```bash
docker --version
docker compose version
```

---

## Project creation: from Python to Django

This document records the steps used to create this Django project.

### Prerequisites

- Python 3.x
- pip

---

### Step 1: Create Project Directory

```bash
mkdir ecommerce_app
cd ecommerce_app
```

---

### Step 2: Create Virtual Environment

```bash
python3 -m venv .venv
```

---

### Step 3: Activate Virtual Environment

```bash
source .venv/bin/activate
```

After activation, the terminal should display:

```bash
(.venv)
```

---

### Step 4: Verify pip Installation

```bash
pip list
```

Example output:

```
Package    Version
---------- -------
pip        24.0
```

---

### Step 5: Install Django

```bash
pip install django
```

Verify installation:

```bash
python -m django --version
```

---

### Step 6: Create Django Project

```bash
django-admin startproject core .
```

**Note**

The following command is incorrect:

```bash
django-admin start-project core .
```

Correct command:

```bash
django-admin startproject core .
```

---

### Step 7: Create Django App

```bash
python manage.py startapp store
```

---

### Step 8: Install Django REST Framework (DRF)

Install DRF using pip:

```bash
pip install djangorestframework
```

Add `rest_framework` to the `INSTALLED_APPS` list in `core/settings.py`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party apps
    'rest_framework',

    # Local apps
    'store',
]
```

Verify the installation:

```bash
python manage.py check
```

If everything is configured correctly, you should see:

```
System check identified no issues (0 silenced).
```

---

### Configure PostgreSQL with Django - Step 9: Install PostgreSQL Driver

Install the PostgreSQL adapter:

```bash
pip install psycopg2-binary
```

Verify the installation:

```bash
pip show psycopg2-binary
```

---

### Step 10: Create a PostgreSQL Database

Open the PostgreSQL SQL shell (`psql`) and execute:

```sql
CREATE DATABASE mydb;

CREATE USER myuser WITH PASSWORD 'mypassword';

ALTER ROLE myuser SET client_encoding TO 'utf8';

ALTER ROLE myuser SET default_transaction_isolation TO 'read committed';

ALTER ROLE myuser SET timezone TO 'UTC';

GRANT ALL PRIVILEGES ON DATABASE mydb TO myuser;
```

---

### Step 11: Configure Django Database Settings

Open **`core/settings.py`** and replace the default SQLite configuration:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "ecommerce-app",
        "USER": "myuser",
        "PASSWORD": "myuser",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

> **Note:** Avoid committing passwords to source control. For production projects, store sensitive values in environment variables or a `.env` file.

---

### Step 12: Apply Database Migrations

Create and apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### Step 13: Verify the Connection

#### Start the development server

```bash
python manage.py runserver
```

If the server starts without database errors, the connection is working.

#### Open the PostgreSQL shell

```bash
python manage.py dbshell
```

If the PostgreSQL shell opens successfully, Django is connected to your PostgreSQL database.

![alt text](ecommerce.png)

---

### Step 14: Configure Django REST Framework Settings

Open **`core/settings.py`** and add the following configuration:

```python
REST_FRAMEWORK = {
    "COERCE_DECIMAL_TO_STRING": False,
}
```

#### What does `COERCE_DECIMAL_TO_STRING` do?

When set to `True` (the default), Django REST Framework serializes `DecimalField` values as **strings** instead of floating-point numbers.

---

## Run the existing project

From the repository root:

```bash
cd /home/sagacity-sagar/Practice/Django/django-app-1
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.template .env
```

Edit `.env` using the variable names shown below, then apply migrations and start the server:

```bash
python manage.py migrate
python manage.py runserver
```

If the database is not running or the environment variables are incorrect, Django will fail during startup or migration.

---

## Environment variables

The development settings load `.env` from the repository root. The following names are the ones used by the code:

```dotenv
DB_USER=app_user
DB_PASSWORD=replace-with-a-database-password
DB_NAME=ecommerce_app
DB_HOST=127.0.0.1
DB_PORT=5432
JWT_SIGNING_KEY=replace-with-a-long-random-secret
ENVIRONMENT=dev
```

Important details:

- `DB_HOST=127.0.0.1` is appropriate when PostgreSQL runs directly on the host.
- `DB_HOST=db` is used by the Docker Compose development setup because `db` is the PostgreSQL service name.
- `ENVIRONMENT=dev` tells `config/secretes.py` to read `.env`.
- `JWT_SIGNING_KEY` is used as the JWT HMAC signing key.
- A real secret should be long and random and must not be committed to Git.

The current `.env.template` contains older variable names (`USER`, `PASSWORD`, and `SIGNING_KEY`). For this project, use `DB_USER`, `DB_PASSWORD`, and `JWT_SIGNING_KEY` instead.

Never commit `.env` to version control. Keep `.env.template` as the safe example file.

Create a secure JWT secret with:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

---

## Run with PostgreSQL

### Option A: PostgreSQL running locally

Create a database and database user in PostgreSQL. An example using `psql`:

```sql
CREATE DATABASE ecommerce_app;
CREATE USER app_user WITH PASSWORD 'replace-with-a-database-password';
GRANT ALL PRIVILEGES ON DATABASE ecommerce_app TO app_user;
```

Set `.env`:

```dotenv
DB_USER=app_user
DB_PASSWORD=replace-with-a-database-password
DB_NAME=ecommerce_app
DB_HOST=127.0.0.1
DB_PORT=5432
JWT_SIGNING_KEY=replace-with-a-long-random-secret
ENVIRONMENT=dev
```

Then run:

```bash
python manage.py migrate
python manage.py runserver
```

### Option B: PostgreSQL and app with Docker Compose

Development Compose starts both PostgreSQL and Django:

```bash
docker compose -f docker/docker-compose-dev.yml up --build
```

For background mode:

```bash
docker compose -f docker/docker-compose-dev.yml up --build -d
```

Stop the containers:

```bash
docker compose -f docker/docker-compose-dev.yml down
```

To remove the PostgreSQL data volume as well:

```bash
docker compose -f docker/docker-compose-dev.yml down -v
```

The development Compose file:

- exposes Django on `http://localhost:8000`;
- creates PostgreSQL database `ecommerce_app`;
- creates PostgreSQL user `app_user`;
- waits for PostgreSQL health before starting Django;
- starts Django with `config.settings.dev`.

The Docker container does not automatically run migrations. Run migrations once the database is healthy:

```bash
docker compose -f docker/docker-compose-dev.yml exec ecommerce-app python manage.py migrate
```

Create a Docker superuser:

```bash
docker compose -f docker/docker-compose-dev.yml exec ecommerce-app python manage.py createsuperuser
```

---

## Run with Docker

The `Dockerfile` uses `python:3.12-slim`, disables Python bytecode files, enables unbuffered output, installs `requirements.txt`, and copies the repository into `/app`.

Build and run the development stack:

```bash
docker compose -f docker/docker-compose-dev.yml up --build
```

The UAT and production compose files currently define only the application service and require database and JWT values supplied through the deployment environment:

```bash
docker compose -f docker/docker-compose-uat.yml up --build
docker compose -f docker/docker-compose-prod.yml up --build
```

For a real deployment, set all required variables in the process environment or secret manager. The included `_fetch_remote_secrets()` function is currently a placeholder and returns no values.

---

## Database migrations

Django migrations convert model changes into database schema changes.

Create migration files after changing `app/models.py`:

```bash
python manage.py makemigrations app
```

Apply migrations:

```bash
python manage.py migrate
```

Check migration status:

```bash
python manage.py showmigrations
```

For all migration SQL without applying it:

```bash
python manage.py sqlmigrate app 0003
```

Never edit an applied migration just to fix a live database. Create a new migration instead.

---

## API overview

The project prefix is `/api/`.

### Authentication and profile

| Method  | Endpoint        | Authentication | Purpose                                   |
| ------- | --------------- | -------------- | ----------------------------------------- |
| `POST`  | `/api/signup/`  | Not required   | Create a user and customer                |
| `POST`  | `/api/login/`   | Not required   | Obtain access and refresh tokens          |
| `POST`  | `/api/refresh/` | Not required   | Obtain a new access token                 |
| `POST`  | `/api/logout/`  | Required       | Blacklist a refresh token                 |
| `GET`   | `/api/profile/` | Required       | Read the authenticated customer's profile |
| `PUT`   | `/api/profile/` | Required       | Replace the profile                       |
| `PATCH` | `/api/profile/` | Required       | Partially update the profile              |

### Collections

| Method   | Endpoint                | Access                                         |
| -------- | ----------------------- | ---------------------------------------------- |
| `GET`    | `/api/collections/`     | Admin according to the current view permission |
| `POST`   | `/api/collections/`     | Admin only                                     |
| `GET`    | `/api/collections/{id}` | Admin only                                     |
| `PUT`    | `/api/collections/{id}` | Admin only                                     |
| `PATCH`  | `/api/collections/{id}` | Admin only                                     |
| `DELETE` | `/api/collections/{id}` | Admin only                                     |

> `collection_list` is decorated with `IsAdminUser`, so the Swagger note about public/admin access should be understood in relation to the implementation.

### Products, promotions, carts, orders, and reviews

| Area           | Endpoint pattern                      | Notes                                                                                   |
| -------------- | ------------------------------------- | --------------------------------------------------------------------------------------- |
| Products       | `/api/products/`                      | Read operations are allowed for normal authenticated users; writes require staff        |
| Product detail | `/api/products/{id}/`                 | Includes serializer fields and collection information                                   |
| Promotions     | `/api/promotions/`                    | Staff manage promotions; authenticated users can list/retrieve according to permissions |
| Carts          | `/api/carts/`                         | Users can manage only carts belonging to their customer record                          |
| Cart items     | `/api/carts/{cart_pk}/items/`         | Nested cart-item route                                                                  |
| Reviews        | `/api/products/{product_pk}/reviews/` | Nested product-review route                                                             |
| Orders         | `/api/orders/`                        | Users view their own orders and staff can patch payment status                          |

### Permission behavior

- REST Framework authentication uses JWT by default.
- REST Framework default permission is `IsAuthenticated`.
- `IsAdminOrReadOnly` allows staff to make all product changes and normal users to use safe read methods.
- `IsAdminOrRetrieveOnly` gives staff full promotion access and normal users list/retrieve access.
- `IsStaffForPatch` allows normal users to create/list/retrieve orders but requires staff status for `PATCH`.
- Cart and order querysets are filtered by the authenticated customer.

---

## Authentication examples

### Sign up

```bash
curl -X POST http://127.0.0.1:8000/api/signup/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com",
    "password": "SecurePass123!",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "1234567890",
    "birth_date": "1995-01-15"
  }'
```

### Log in

```bash
curl -X POST http://127.0.0.1:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com",
    "password": "SecurePass123!"
  }'
```

A successful response contains:

```json
{
  "success": true,
  "message": "Login successful",
  "data": {
    "access": "<access-token>",
    "refresh": "<refresh-token>"
  },
  "errors": null
}
```

### Access a protected endpoint

```bash
curl http://127.0.0.1:8000/api/profile/ \
  -H "Authorization: Bearer <access-token>"
```

Token lifetime is configured as:

- access token: 15 minutes;
- refresh token: 7 days;
- refresh-token rotation: enabled;
- refresh-token blacklist after rotation: enabled.

### Refresh an access token

```bash
curl -X POST http://127.0.0.1:8000/api/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh":"<refresh-token>"}'
```

### Log out

```bash
curl -X POST http://127.0.0.1:8000/api/logout/ \
  -H "Authorization: Bearer <access-token>" \
  -H "Content-Type: application/json" \
  -d '{"refresh":"<refresh-token>"}'
```

---

## Django Admin

Create an administrator:

```bash
python manage.py createsuperuser
```

Open:

```text
http://127.0.0.1:8000/admin/
```

The custom user model uses email for login instead of username. The manager also supports email-based user creation and superusers.

![alt text](image-2.png)

---

## API documentation

Two documentation routes are available:

- OpenAPI schema JSON: `http://127.0.0.1:8000/api/schema/`
- Swagger UI: `http://127.0.0.1:8000/api/schema/swagger-ui/`

Swagger UI is useful for:

1. viewing available endpoints;
2. reading request and response fields;
3. testing `POST`, `PATCH`, and `GET` requests; and
4. entering a JWT Bearer token.

The schema title is **Ecommerce App**, version **1.0.0**.

![alt text](fullpage_snapshot_localhost_2026-12-18-01-41-16.png)

---

## Project structure

```text
django-app-1/
├── manage.py                 # Django command-line entry point
├── requirements.txt          # Pinned Python dependencies
├── Dockerfile                # Python/Django container image
├── .env.template             # Example environment variable names
├── app/
│   ├── admin.py              # Django Admin registrations
│   ├── exceptions.py         # Custom application exceptions
│   ├── managers.py           # Email-based custom user manager
│   ├── migrations/           # Database schema migration history
│   ├── models.py             # Ecommerce database models
│   ├── permissions.py        # Custom DRF permissions
│   ├── schema.py             # OpenAPI preprocessing hook
│   ├── serializers.py        # JSON validation and conversion classes
│   ├── tests.py              # Django test module (currently empty)
│   ├── urls.py               # app-level API routes
│   └── views.py              # API viewsets and APIView classes
├── common/
│   └── responses.py          # Standard API JSON response format
├── config/
│   ├── urls.py               # Root URL routing
│   ├── middlewares.py        # Custom exception middleware
│   ├── secretes.py           # Environment and secret loading
│   └── settings/
│       ├── common.py         # Shared settings
│       ├── dev.py            # Development settings
│       ├── uat.py            # UAT settings
│       └── production.py     # Production settings
└── docker/
    ├── docker-compose-dev.yml
    ├── docker-compose-uat.yml
    └── docker-compose-prod.yml
```

---

## How the code works

### Request flow

```text
HTTP request
    ↓
config/urls.py
    ↓
app/urls.py
    ↓
view or viewset in app/views.py
    ↓
permission and JWT authentication
    ↓
serializer in app/serializers.py
    ↓
Django model and ORM in app/models.py
    ↓
PostgreSQL database
    ↓
APIResponse or DRF JSON response
```

### Models

Django models represent database tables. For example, `Product` is a table-like Python class whose fields become database columns. Relationships include:

- one `Collection` to many `Product` records;
- one `Customer` to one `User`;
- one `Cart` to many `CartItem` records;
- one `Order` to many `OrderItem` records; and
- one `Product` to many `Review` records.

`PROTECT` relationships prevent accidental deletion of referenced records. `CASCADE` relationships delete dependent records. `SET_NULL` is used when a collection's featured product is removed.

### Serializers

Serializers serve two main purposes:

1. validate incoming JSON; and
2. convert Django models to JSON for responses.

Examples include:

- `SignupSerializer` for signup payload validation;
- `LoginSerializer` for login validation;
- `ProductSerializer` for products;
- `CartSerializer` for carts and total price; and
- `OrderSerializer` for order items and total price.

### Viewsets

Viewsets group list, create, retrieve, update, and delete actions around a model. Nested routers add parent IDs to child URLs:

- `/api/products/{product_pk}/reviews/`
- `/api/carts/{cart_pk}/items/`

### Cart to order flow

When an order is created:

1. the request contains `cart_id`;
2. the cart is locked and checked against the authenticated user;
3. the cart must contain at least one item;
4. `Order` and `OrderItem` records are created in a database transaction;
5. each order item copies the product's current unit price;
6. the cart is deleted; and
7. the newly created order is returned.

---

## Secrets, exception handling, and logging

### How secrets are loaded

The project loads configuration through `config/secretes.py`.

1. `load_config_values()` starts with a snapshot of the operating-system environment in `os.environ`.
2. It reads `ENVIRONMENT` from that snapshot. If `ENVIRONMENT` is not set, it defaults to `dev`.
3. In development (`ENVIRONMENT=dev`), it reads the root `.env` file through `_parse_env_file()` and adds missing values to the snapshot.
4. Existing non-empty operating-system environment variables take precedence over values in `.env`.
5. In UAT or production, `load_config_values()` calls `_fetch_remote_secrets(environment)` and adds the returned values. Explicit environment variables override remote values.
6. `config/settings/common.py` imports the final snapshot as `configValues` and settings use those values with fallbacks where applicable.

For local development, an example `.env` can contain:

```dotenv
ENVIRONMENT=dev
DB_USER=app_user
DB_PASSWORD=replace-with-a-database-password
DB_NAME=ecommerce_app
DB_HOST=127.0.0.1
DB_PORT=5432
JWT_SIGNING_KEY=replace-with-a-long-random-secret
```

The `_fetch_remote_secrets()` function in `config/secretes.py` is currently a placeholder that returns an empty dictionary. A real deployment must replace it with an integration for a secret provider such as AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, or a Kubernetes secret mechanism.

Never commit `.env` or real database passwords, JWT keys, API keys, or other credentials to Git. Keep `.env` in `.gitignore` and provide safe variable names in `.env.template`.

### How global exception handling works

The project defines custom exceptions in `app/exceptions.py`:

- `AppException` is the base exception;
- `NotFoundError` uses HTTP 404;
- `UnauthorizedError` uses HTTP 401; and
- `PermissionDeniedError` uses HTTP 403.

Each exception contains an HTTP status code, a human-readable message, an error code, and optional details. For example:

```python
raise NotFoundError("Product was not found")
```

`config.middlewares.ExceptionHandlerMiddleware` is registered near the end of `MIDDLEWARE` in `config/settings/common.py`. Django invokes its `process_exception(request, exception)` hook when a view or middleware raises an exception.

When the exception is an `AppException`, the middleware converts it into a JSON response:

```json
{
  "error": "NOT_FOUND",
  "message": "Product was not found",
  "details": null
}
```

The middleware also handles incomplete `AppException` instances with a generic 500 response:

```json
{
  "error": "INTERNAL_SERVER_ERROR",
  "message": "An unexpected error occurred"
}
```

If the exception is not an `AppException`, `process_exception()` returns `None`. Django then follows its normal exception handling and produces the configured error response.

This middleware is intended to standardize application-level errors. Unexpected exceptions should still be investigated using logs and debug tools rather than silently treating every exception as an application error.

### How logging works

The logging configuration is in `config/settings/common.py`.

It creates the `common/logs/` directory and writes Django and application logs to:

```text
common/logs/django.log
```

The active configuration includes:

- INFO as the minimum level for the configured Django and `app` loggers;
- a `FileHandler` for writing log records to `django.log`; and
- a standard formatter containing timestamp, level, logger name, and message.

Example format:

```text
2026-12-18 10:30:00,123 [INFO] app.views: User login request initiated
```

Application modules create a named logger such as:

```python
import logging

logger = logging.getLogger(__name__)
```

For example, `app/views.py` uses `logger.info(...)` during login to record events such as:

- login request initiated;
- user found;
- active user confirmed; and
- refresh token generated.

The configured `django` and `app` loggers write to the file handler and set `propagate=False`, preventing duplicate forwarding to a parent logger. The root logger is currently commented out.

### Recommended logging practice

- log events and operational context, not passwords or complete tokens;
- use `logger.exception(...)` for unexpected exceptions with a traceback;
- use `logger.info(...)` for normal lifecycle events;
- use `logger.warning(...)` for recoverable issues; and
- use `logger.error(...)` for application failures that require attention.

For production, a file or log collector may forward `django.log` to a centralized platform. The comment in `common.py` also describes a future stdout-based pipeline for Fluent Bit and object storage, but the current active handler is a file handler.

### How API responses are standardized

The project uses `common/responses.py` and the `APIResponse` class to keep JSON response payloads consistent across API views.

`APIResponse` is a DRF-based response builder. It provides static methods for common result types:

- `success()` returns HTTP 200 by default and builds a successful response;
- `created()` uses HTTP 201 for newly created resources;
- `deleted()` uses HTTP 204 for successful deletion responses; and
- `error()` builds a failed response with an appropriate HTTP status code.

A success response has this shape:

```json
{
  "success": true,
  "message": "Success",
  "data": {},
  "errors": null
}
```

An error response has this shape:

```json
{
  "success": false,
  "message": "Something went wrong",
  "data": null,
  "errors": null
}
```

Views call `APIResponse` instead of constructing different response dictionaries manually. For example:

```python
return APIResponse.success(
    data={"access": "<access-token>", "refresh": "<refresh-token>"},
    message="Login successful",
)

return APIResponse.error(
    message="Invalid email or password",
    status_code=status.HTTP_401_UNAUTHORIZED,
)
```

This standardization makes client handling easier because successful and failed responses consistently provide `success`, `message`, `data`, and `errors` fields. It should be used for normal API business responses, while custom `AppException` classes and `ExceptionHandlerMiddleware` can handle raised application exceptions as standardized JSON errors.

---

## Useful commands

### Environment

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip freeze
```

### Django development

```bash
python manage.py runserver
python manage.py check
python manage.py shell
python manage.py createsuperuser
```

### Database and model tools

```bash
python manage.py makemigrations app
python manage.py migrate
python manage.py showmigrations
python manage.py sqlmigrate app 0003
python manage.py dbshell
```

### Docker

```bash
docker compose -f docker/docker-compose-dev.yml up --build
docker compose -f docker/docker-compose-dev.yml up --build -d
docker compose -f docker/docker-compose-dev.yml exec ecommerce-app python manage.py migrate
docker compose -f docker/docker-compose-dev.yml down
docker compose -f docker/docker-compose-dev.yml down -v
```

---

## Testing

Run Django tests:

```bash
python manage.py test
```

The current `app/tests.py` contains no test cases. A useful first test suite would cover:

- signup and duplicate email validation;
- login and invalid credentials;
- access to protected profile endpoints;
- product read permissions versus staff write permissions;
- cart ownership restrictions;
- adding duplicate cart items;
- order creation from a cart;
- order staff-only status updates; and
- collection deletion when associated products exist.

For more verbose test output:

```bash
python manage.py test -v 2
```

---

## Configuration environments

Settings are split into:

- `config/settings/common.py`: shared settings;
- `config/settings/dev.py`: PostgreSQL and JWT settings for development;
- `config/settings/uat.py`: UAT settings;
- `config/settings/production.py`: production settings.

Select settings explicitly:

```bash
export DJANGO_SETTINGS_MODULE=config.settings.dev
python manage.py runserver
```

Or set it before another command:

```bash
DJANGO_SETTINGS_MODULE=config.settings.uat python manage.py check
```

For non-development environments, `config/secretes.py` is intended to use remote secret values, but the remote secret-manager implementation is currently a placeholder.

---

## Troubleshooting

### `ModuleNotFoundError: No module named 'django'`

Activate the virtual environment and install dependencies:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Database connection refused

Confirm:

- PostgreSQL is running;
- `DB_HOST` and `DB_PORT` are correct;
- `.env` is in the repository root; and
- `ENVIRONMENT=dev` is set in `.env` or the process environment.

For Docker Compose, use `DB_HOST=db`.

### `KeyError` for `DB_NAME`, `DB_USER`, or `JWT_SIGNING_KEY`

Make sure all required environment keys are present. The settings require:

```dotenv
DB_USER
DB_PASSWORD
DB_NAME
DB_HOST
DB_PORT
JWT_SIGNING_KEY
```

### Migration table already exists or migration state is inconsistent

Do not delete migration files. Check the database state first:

```bash
python manage.py showmigrations
python manage.py migrate
```

For a disposable local database, Docker can be reset with:

```bash
docker compose -f docker/docker-compose-dev.yml down -v
docker compose -f docker/docker-compose-dev.yml up --build -d
```

### Debug toolbar or static file issues

Debug Toolbar is enabled through `INSTALLED_APPS` and middleware. `INTERNAL_IPS` includes `127.0.0.1`. Django static files are not deployed in a production web server configuration yet; a production deployment should define the static serving strategy and add a WSGI/ASGI server such as Gunicorn or Uvicorn behind a reverse proxy.

### Docker Compose cannot find PostgreSQL

Wait for the `db` health check, then inspect status and logs:

```bash
docker compose -f docker/docker-compose-dev.yml ps
docker compose -f docker/docker-compose-dev.yml logs db
```

---

## Known project notes

For beginners and maintainers, be aware of these current implementation details:

1. `ALLOWED_HOSTS` is empty in common settings, so production deployment must configure approved host names.
2. The development secret key is hard-coded in `config/settings/dev.py`. Replace it and move it to environment secrets for real deployment.
3. `.env.template` is outdated relative to the code: use `DB_USER`, `DB_PASSWORD`, and `JWT_SIGNING_KEY`.
4. UAT and production secret loading are placeholders and require a real AWS, GCP, Vault, Kubernetes, or container-platform secret integration.
5. UAT and production Compose files do not currently provide PostgreSQL services or database environment variables.
6. `app/tests.py` currently contains no test cases.
7. The order implementation does not perform inventory checks because the current `Product` model has no inventory field.
8. The collection API function name and schema behavior are inconsistent in a few places, but the implemented permission for `collection_list` is currently admin-only.
9. Production settings use `DEBUG=True` in the existing file. Change it to `False` for production and use an actual production secret key, allowed hosts, TLS, and production server.
10. Database migrations should be included and applied before using the application; Docker Compose does not currently run migrations automatically.
