# FastAPI REST API

A production-ready FastAPI REST API with comprehensive structure for scalability and maintainability.

## 🚀 Features

- **FastAPI Framework**: Modern, fast web framework for building APIs
- **Database Integration**: SQLAlchemy ORM with PostgreSQL
- **Authentication & Authorization**: JWT-based authentication
- **API Documentation**: Automatic OpenAPI/Swagger documentation
- **Testing**: Comprehensive test suite with pytest
- **Docker Support**: Containerized application with Docker Compose
- **Code Quality**: Black, isort, flake8, mypy for code formatting and linting
- **Database Migrations**: Alembic for database schema management
- **Logging**: Structured logging with JSON format
- **CORS Support**: Cross-Origin Resource Sharing configuration
- **Rate Limiting**: API rate limiting capabilities
- **Health Checks**: Application health monitoring

## 📁 Project Structure

```
fastapi-rest-api/
├── app/                    # Application code
│   ├── api/               # API routes
│   │   └── v1/           # API version 1
│   │       └── endpoints/ # API endpoints
│   ├── core/             # Core functionality
│   │   ├── config/       # Configuration
│   │   ├── security/     # Security utilities
│   │   └── database/     # Database configuration
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic
│   └── utils/            # Utility functions
├── tests/                # Test files
│   ├── unit/            # Unit tests
│   └── integration/     # Integration tests
├── docs/                # Documentation
├── scripts/             # Utility scripts
├── deployment/          # Deployment configurations
│   ├── docker/         # Docker configurations
│   └── kubernetes/     # Kubernetes manifests
├── logs/               # Log files
├── requirements.txt    # Production dependencies
├── requirements-dev.txt # Development dependencies
├── Dockerfile         # Docker image definition
├── docker-compose.yml # Production Docker Compose
├── docker-compose.dev.yml # Development Docker Compose
├── alembic.ini        # Database migration configuration
└── pyproject.toml     # Project configuration
```

## 🛠️ Installation

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis (optional, for caching)
- Docker & Docker Compose (optional)

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fastapi-rest-api
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements-dev.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**
   ```bash
   # Create PostgreSQL database
   createdb fastapi_db
   
   # Run migrations
   alembic upgrade head
   ```

6. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

### Docker Development

1. **Start services**
   ```bash
   docker-compose -f docker-compose.dev.yml up -d
   ```

2. **Run migrations**
   ```bash
   docker-compose -f docker-compose.dev.yml exec app alembic upgrade head
   ```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test types
pytest -m unit
pytest -m integration
```

## 📚 API Documentation

Once the application is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🚀 Deployment

### Docker Production

```bash
# Build and run production containers
docker-compose up -d
```

### Environment Variables

Key environment variables for production:

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT secret key
- `ENVIRONMENT`: production/development
- `DEBUG`: True/False

## 🔧 Development

### Code Quality

```bash
# Format code
black app/ tests/
isort app/ tests/

# Lint code
flake8 app/ tests/
mypy app/

# Run all quality checks
pre-commit run --all-files
```

### Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Support

For support and questions, please open an issue in the repository.
