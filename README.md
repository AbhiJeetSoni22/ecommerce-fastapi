# E-Commerce FastAPI

A modern e-commerce backend API built with FastAPI and MongoDB.

## Features

- FastAPI framework for high-performance API development
- MongoDB integration with motor (async driver)
- Product management endpoints
- Environment configuration support
- RESTful API design

## Prerequisites

- Python 3.8+
- MongoDB 4.0+
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd ecommerce-fastapi
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

5. Create a `.env` file in the `backend` directory:
```
MONGO_URI=mongodb://localhost:27017
DB_NAME=ecommerce
```

## Running the Application

1. Start MongoDB:
```bash
mongod
```

2. Run the FastAPI server:
```bash
cd backend
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Project Structure

```
ecommerce-fastapi/
├── backend/
│   ├── app/
│   │   ├── main.py           # Application entry point
│   │   ├── service/
│   │   │   └── products.py    # Product service logic
│   │   └── data/
│   │       └── product.json   # Sample product data
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment configuration
└── README.md                  # This file
```

## Endpoints

### Products
- `GET /` - Health check
- `GET /products` - Get all products

## Technologies Used

- **FastAPI** - Web framework
- **MongoDB** - Database
- **Motor** - Async MongoDB driver
- **Python-dotenv** - Environment configuration

## Development

### Adding New Endpoints

1. Create service functions in `app/service/`
2. Add route handlers in `app/main.py`
3. Test using Swagger UI at `/docs`

### Database Connection

MongoDB connection is configured via the `MONGO_URI` environment variable. The connection uses motor for async operations.

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.
