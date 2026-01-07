# Image Classification System

An image identification and NSFW classification system built with Python (FastAPI) and JavaScript.

## Features

- Image upload and processing
- General image identification
- NSFW content classification
- RESTful API
- Docker support

## Tech Stack

**Backend:**
- Python 3.11
- FastAPI
- TensorFlow
- uv (package manager)

**DevOps:**
- Docker & Docker Compose
- Git

## Getting Started

### Prerequisites

- Python 3.12+
- Docker & Docker Compose
- uv package manager

### Local Development (without Docker)

1. Clone the repository:
```bash
git clone <your-repo-url>
cd image-classification-system
```

2. Install dependencies:
```bash
cd backend
uv sync
```

3. Create `.env` file:
```bash
cp backend/.env.example backend/.env
```

4. Run the server:
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

5. Access the API:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### Docker Development

1. Build and start containers:
```bash
# Production mode
docker-compose up -d

# Development mode (with hot reload)
docker-compose -f docker-compose.dev.yml up
```

2. View logs:
```bash
docker-compose logs -f backend
```

3. Stop containers:
```bash
docker-compose down
```

### Using Makefile
```bash
make build      # Build containers
make up         # Start containers
make up-dev     # Start in dev mode
make down       # Stop containers
make logs       # View logs
make clean      # Clean up everything
```

## Project Structure
```
image-classification-system/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── utils/
│   │   └── database/
│   ├── uploads/
│   ├── pretrained_models/
│   ├── tests/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── pyproject.toml
│   └── .env
├── docker-compose.yml
├── docker-compose.dev.yml
├── Makefile
├── .gitignore
└── README.md
```

## API Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.