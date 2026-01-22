# 🚀 FastAPI Clean Architecture Template

> Production-ready FastAPI template with Clean Architecture, Domain-Driven Design patterns, and enterprise-grade features

[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.14+-blue.svg)](https://www.python.org)
[![SQLModel](https://img.shields.io/badge/SQLModel-latest-orange.svg)](https://sqlmodel.tiangolo.com)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-purple.svg)](https://docs.pydantic.dev)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [API Documentation](#api-documentation)
- [Key Patterns](#key-patterns)
- [Database Migrations](#database-migrations)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)

---

## Features

### 🏗️ Architecture & Design Patterns
- **Clean Architecture** - Clear separation of concerns with layered architecture
- **Domain-Driven Design (DDD)** - Tactical patterns including Entities, Value Objects, and Repositories
- **Repository Pattern** - Abstract data access with generic base repository
- **Unit of Work Pattern** - Transaction management and consistency
- **Dependency Injection** - Modern FastAPI dependency injection with `Annotated` types

### 🔐 Security & Authentication
- **Auth0 Integration** - JWT-based authentication ready to use
- **AWS Parameter Store** - Secure secret management with caching (30-min TTL)
- **Environment-based Configuration** - Support for local, development, and production environments

### 💾 Database & ORM
- **SQLModel** - Pydantic-based ORM combining SQLAlchemy and Pydantic
- **Alembic Migrations** - Database version control and migrations
- **Generic Pagination** - Reusable pagination with automatic page calculation
- **Type-Safe Models** - Full type safety from database to API

### 🎯 Data Validation & Transformation
- **Pydantic v2** - Latest Pydantic with improved performance
- **Value Objects** - Immutable, validated domain objects (e.g., `EmailVO`)
- **DTO Pattern** - Clear separation between domain and API layers
- **Automatic Transformations** - Field validators and serializers

### 🛠️ Developer Experience
- **Docker Compose** - Local development environment with PostgreSQL
- **Type Hints Everywhere** - 100% type coverage
- **Hot Reload** - Fast development with auto-reload
- **Clean Code** - Follows SOLID principles and best practices

---

## Architecture

This project implements **Clean Architecture** with four distinct layers:

```
┌─────────────────────────────────────────────────────────────┐
│                       API Layer (FastAPI)                    │
│  • Routers    • DTOs    • Dependencies    • Middlewares     │
└────────────────────────────┬────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────┐
│                    Application Layer                         │
│           • Use Cases    • Business Orchestration            │
└────────────────────────────┬────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────┐
│                      Domain Layer                            │
│  • Entities    • Value Objects    • Repository Interfaces    │
│  • Domain Services    • Domain Exceptions                    │
└────────────────────────────┬────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────┐
│                  Infrastructure Layer                        │
│  • Database Models    • Repository Implementations           │
│  • External Services    • Configuration                      │
└─────────────────────────────────────────────────────────────┘
```

### Dependency Rule
Dependencies only flow **inward**. The domain layer has no dependencies on outer layers.

---

## Project Structure

```
fastapi-clean-architecture/
├── src/
│   ├── api/                       # API Layer (FastAPI)
│   │   ├── dependencies/          # Dependency injection
│   │   │   └── user_dependency.py
│   │   ├── dtos/                  # Data Transfer Objects
│   │   │   ├── base_dto.py        # Generic pagination DTOs
│   │   │   └── user_dto.py
│   │   └── routers/               # API endpoints
│   │       └── user_router.py
│   │
│   ├── application/               # Application Layer
│   │   └── use_cases/             # Business logic orchestration
│   │       └── user_case.py
│   │
│   ├── domain/                    # Domain Layer (Core Business Logic)
│   │   ├── entities/              # Domain entities
│   │   │   ├── base_entity.py
│   │   │   └── user_entity.py
│   │   ├── value_objects/         # Immutable value objects
│   │   │   └── email_vo.py
│   │   ├── repositories/          # Repository interfaces
│   │   │   ├── i_base_repository.py
│   │   │   ├── i_user_repository.py
│   │   │   └── i_unit_of_work.py
│   │   └── exceptions/            # Domain exceptions
│   │       └── http_exceptions.py
│   │
│   ├── infra/                     # Infrastructure Layer
│   │   ├── models/                # Database models (SQLModel)
│   │   │   ├── base_model.py
│   │   │   └── user_model.py
│   │   ├── repositories/          # Repository implementations
│   │   │   ├── base_sql_repository.py
│   │   │   ├── user_repository.py
│   │   │   └── unit_of_work.py
│   │   ├── config/                # Configuration
│   │   │   ├── env_config.py
│   │   │   ├── env_service.py
│   │   │   └── secrets_service.py  # AWS Parameter Store
│   │   └── sources/               # External services
│   │       ├── auth_service.py    # Auth0 integration
│   │       └── postgres_source.py
│   │
│   └── main.py                    # Application entry point
│
├── migrations/                    # Alembic migrations
│   ├── env.py
│   └── versions/
│       └── 1768686476_428c1cbb82a2_users_table.py
│
├── docker-compose.yml            # Local development setup
├── Dockerfile.local              # Dev container for VSCode, VSCode forks, or any IDE supporting dev containers
├── Pipfile                       # Python dependencies
├── alembic.ini                   # Alembic configuration
└── env-example.txt               # Environment variables template
```

---

## Getting Started

### Prerequisites

- **Python 3.14+**
- **Docker & Docker Compose**
- **pipenv** (or use pip with requirements.txt)

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd fastapi-clean-architecture
```

### 2. Environment Setup

```bash
# Copy environment example
cp env-example.txt .env

# Update .env with your configuration
nano .env
```

Required environment variables:
```bash
PYTHON_ENV=local              # local | development | production
SERVICE_NAME=fastapi
AWS_REGION=us-east-1
POSTGRES_URL=postgresql://admin:admin@postgres:5432/fastapi_db
AUTH0_DOMAIN=your-domain.auth0.com
AUTH0_API_AUDIENCE=https://your-api-audience.com
```

### 3. Start with Docker Compose

```bash
# Start PostgreSQL and app
docker-compose up -d

# Check logs
docker-compose logs -f devcontainer-fastapi
```

### 4. Run Database Migrations

```bash
# Enter the container
docker exec -it devcontainer-fastapi bash

# Run migrations
alembic upgrade head
```

### 5. Start the Development Server

```bash
# Using FastAPI CLI (recommended for development)
fastapi dev src/main.py

# Or using pipenv
pipenv run dev
```

### 6. Access the Application

- **API Documentation (Swagger)**: http://localhost:8000/docs
- **API Documentation (ReDoc)**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `PYTHON_ENV` | Environment mode | `local`, `development`, `production` |
| `SERVICE_NAME` | Service identifier | `fastapi` |
| `AWS_REGION` | AWS region for Parameter Store | `us-east-1` |
| `POSTGRES_URL` | PostgreSQL connection string | `postgresql://user:pass@host:5432/db` |
| `AUTH0_DOMAIN` | Auth0 tenant domain | `your-app.us.auth0.com` |
| `AUTH0_API_AUDIENCE` | Auth0 API identifier | `https://your-api.com` |

### AWS Parameter Store (Production)

For production environments, sensitive values are fetched from AWS SSM Parameter Store.

**Naming Convention:** `/environment/project_name/env_var_name`

Examples:
- `/production/fastapi/postgres_password`
- `/development/fastapi/auth0_client_secret`

```python
from infra.config.secrets_service import get_secret

# Automatically cached for 30 minutes
db_password = get_secret("/production/fastapi/postgres_password")
```

**Features:**
- ✅ Automatic caching (30-minute TTL)
- ✅ LRU eviction (max 256 entries)
- ✅ Graceful fallback for local development
- ✅ Type-safe secret retrieval

### AWS IAM Permissions

Applications running in AWS require proper IAM permissions to access Parameter Store.

#### For EC2 / Elastic Beanstalk

Your EC2 instance profile role must have the following IAM policy attached:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ssm:GetParameter",
        "ssm:GetParameters",
        "ssm:GetParametersByPath"
      ],
      "Resource": "arn:aws:ssm:*:*:parameter/production/fastapi/*"
    }
  ]
}
```

**Setup:**
1. Create an IAM role with the policy above
2. Attach the role to your EC2 instance or Elastic Beanstalk environment
3. The application will automatically use the instance credentials

#### For Lambda Functions

Your Lambda execution role must have the same IAM policy attached:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ssm:GetParameter",
        "ssm:GetParameters",
        "ssm:GetParametersByPath"
      ],
      "Resource": "arn:aws:ssm:*:*:parameter/production/fastapi/*"
    }
  ]
}
```

**Setup:**
1. Navigate to your Lambda function in AWS Console
2. Go to Configuration → Permissions
3. Add the policy to the Lambda execution role
4. The application will automatically use the Lambda credentials

> **Note:** Adjust the `Resource` ARN to match your environment (`production`, `development`) and AWS region.

---

## API Documentation

### Pagination

All list endpoints support standardized pagination:

**Request:**
```http
GET /users?page=1&page_size=10
```

**Response:**
```json
{
  "data": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "first_name": "John",
      "last_name": "Doe",
      "email": "john.doe@example.com"
    }
  ],
  "page": 1,
  "page_size": 10,
  "total_items": 95,
  "total_pages": 10
}
```

**Features:**
- Automatic page calculation
- Configurable page size (1-100)
- Total count included
- Type-safe with generics

### User Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/users` | Get paginated users |
| `GET` | `/users/list` | Get all users (no pagination) |
| `GET` | `/users/{id}` | Get user by ID |
| `POST` | `/users` | Create new user |
| `PATCH` | `/users/{id}` | Update user |

---

## Key Patterns

### 1. Value Objects

Immutable, self-validating domain primitives:

```python
from domain.value_objects.email_vo import EmailVO

# Automatically validated and normalized
email = EmailVO("John.Doe@Example.COM")
# Result: EmailVO(root="john.doe@example.com")

# Frozen - cannot be modified
email.root = "other@email.com"  # ❌ Raises error
```

**Features:**
- Email validation with Pydantic
- Automatic lowercase normalization
- Immutable (frozen)
- Type-safe

### 2. Generic Repository Pattern

Base repository with common operations:

```python
class BaseSQLRepository(IBaseRepository):
    def get_all(self) -> List[T]: ...
    def get_by_id(self, id: UUID) -> Optional[T]: ...
    def create(self, payload: T) -> T: ...
    def update(self, id: UUID, payload: T) -> None: ...
    def remove(self, id: UUID) -> None: ...
    def get_paginated(self, page: int, page_size: int) -> Tuple[List[T], int]: ...
    def count(self) -> int: ...
```

**Benefits:**
- Code reuse across entities
- Consistent data access patterns
- Easy to test and mock
- Type-safe with TypeVar

### 3. Unit of Work Pattern

Transaction management and consistency:

```python
def update_user(self, id: UUID, payload: UserEntity) -> None:
    with self.uow as uow:
        user = uow.users.get_by_id(id)
        if not user:
            raise not_found_exception(f"User with id {id} not found")
        uow.users.update(id=id, payload=payload)
        uow.commit()  # All or nothing
```

**Features:**
- Automatic transaction handling
- Context manager for cleanup
- Rollback on exceptions
- Session management

### 4. Dependency Injection (Modern FastAPI)

Type-safe dependency injection with `Annotated`:

```python
# Define once
UserCaseDependency = Annotated[UserCase, Depends(user_case)]

# Use everywhere
@router.get("/users")
def list_users(
    user_case: UserCaseDependency,
    pagination: Annotated[PaginationReqDTO, Depends()]
):
    ...
```

**Benefits:**
- Clean, readable code
- Easy to test (dependency override)
- No boilerplate
- IDE autocomplete

### 5. Generic Pagination DTO

Reusable pagination response:

```python
# Works with any DTO type
return PaginationResDTO[GetUserByIdResDTO](
    data=users,
    page=pagination.page,
    page_size=pagination.page_size,
    total_items=total
)
```

**Features:**
- Generic type support
- Automatic page transformation (0-indexed → 1-indexed)
- Auto-calculated `total_pages`
- Pydantic validation

---

## Database Migrations

### Create a New Migration

```bash
# Auto-generate migration from models
alembic revision --autogenerate -m "add_new_table"

# Create empty migration
alembic revision -m "custom_migration"
```

### Run Migrations

```bash
# Upgrade to latest
alembic upgrade head

# Upgrade to specific revision
alembic upgrade <revision_id>

# Downgrade one version
alembic downgrade -1

# Show current version
alembic current
```

### Migration Structure

```python
def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('first_name', sa.String(), nullable=False),
        sa.Column('last_name', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_users_email', 'users', ['email'], unique=True)

def downgrade() -> None:
    op.drop_index('ix_users_email', table_name='users')
    op.drop_table('users')
```

---

## Testing

### Run Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src tests/

# Specific test file
pytest tests/test_user_case.py

# With verbose output
pytest -v
```

### Test Structure

```
tests/
├── unit/
│   ├── test_value_objects.py
│   └── test_repositories.py
├── integration/
│   └── test_user_endpoints.py
└── conftest.py
```

### Example Test

```python
def test_email_vo_normalization():
    email = EmailVO("John.Doe@Example.COM")
    assert email.root == "john.doe@example.com"

def test_email_vo_immutability():
    email = EmailVO("test@example.com")
    with pytest.raises(ValidationError):
        email.root = "other@example.com"
```

---

## Deployment

### Running in Production

```bash
# Using FastAPI CLI (recommended for production)
fastapi run src/main.py

# Or using pipenv
pipenv run production
```

### Docker Build

```bash
# Build production image
docker build -t fastapi-app:latest .

# Run production container
docker run -p 8000:8000 \
  -e PYTHON_ENV=production \
  -e POSTGRES_URL=<production-db-url> \
  fastapi-app:latest
```

### AWS Deployment Checklist

- [ ] Configure AWS Parameter Store secrets
- [ ] Set up RDS PostgreSQL instance
- [ ] Configure Auth0 production tenant
- [ ] Set environment variables
- [ ] Run database migrations

---

## Development

### Code Quality

```bash
# Format code
autopep8 --in-place --recursive src/

# Type checking (if using mypy)
mypy src/

# Linting
pylint src/
```

### Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Set up hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

---

## Learn More

### Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLModel Documentation](https://sqlmodel.tiangolo.com)
- [Pydantic Documentation](https://docs.pydantic.dev)

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Contribution Guidelines

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Use type hints everywhere
- Write docstrings for public methods
- Keep functions small and focused
- Write tests for new features

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Author

**Miguel Caballero Gil**
- LinkedIn: [Miguel Caballero Gil](https://www.linkedin.com/in/miguelcabgil/)
- GitHub: [@miguelcabgil](https://github.com/miguelcabgil)

---

## Show Your Support

Give a ⭐️ if this project helped you!

---

## Acknowledgments

- FastAPI team for an amazing framework
- SQLModel for combining the best of SQLAlchemy and Pydantic
- Clean Architecture community for architectural patterns
- Domain-Driven Design community for tactical patterns

---

**Built with ❤️ using FastAPI, Clean Architecture, and Domain-Driven Design**
