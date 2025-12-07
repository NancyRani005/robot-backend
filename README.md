# Robot Management REST API

A comprehensive REST API for managing robots, their status, activity logs, and vision processing results. Built with FastAPI and SQLite.

## Features

- ✅ Robot Registration API
- ✅ Robot Status Update API
- ✅ Robot Retrieval APIs (list all, get specific)
- ✅ Robot Activity Logs API
- ✅ Vision Results Endpoint
- ✅ Proper HTTP Status Codes & Error Handling
- ✅ SQLite Database Support
- ✅ Docker Support

## Project Structure

```
robot-backend/
├── app/
│   ├── main.py           # FastAPI application entry point
│   ├── models.py         # SQLAlchemy database models
│   ├── schemas.py        # Pydantic schemas for validation
│   ├── database.py       # Database configuration
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── robots.py    # Robot endpoints
│   │   └── logs.py      # Log endpoints
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── Dockerfile           # Docker configuration
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd robot-backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Development Mode

**Option 1: Run from app directory**
```bash
cd robot-backend/app
python main.py
```

**Option 2: Using uvicorn directly**
```bash
cd robot-backend/app
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Option 3: Run from project root**
```bash
cd robot-backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API Base URL:** http://localhost:8000
- **Interactive API Docs:** http://localhost:8000/docs
- **Alternative Docs:** http://localhost:8000/redoc

## API Endpoints

### Robot Endpoints

#### 1. Register a Robot
```http
POST /robots/
Content-Type: application/json

{
  "id": "robot-001",
  "name": "Alpha Bot",
  "type": "Delivery",
  "status": "active",
  "battery_percentage": 100.0,
  "location": "Warehouse A",
  "mode": "idle",
  "error_state": null
}
```

**Response:** `201 Created` with robot details

#### 2. Get All Robots
```http
GET /robots/?skip=0&limit=100
```

**Response:** `200 OK` with list of robots

#### 3. Get Specific Robot
```http
GET /robots/{robot_id}
```

**Response:** `200 OK` with robot details

#### 4. Update Robot Status
```http
PATCH /robots/status/{robot_id}
Content-Type: application/json

{
  "battery_percentage": 75.5,
  "location": "Warehouse B",
  "mode": "active",
  "error_state": null
}
```

**Response:** `200 OK` with updated robot details

**Note:** You can update any combination of:
- `battery_percentage` (0-100)
- `location` (string)
- `mode` (idle, charging, active)
- `error_state` (string or null)
- `status` (string)

### Log Endpoints

#### 1. Create Activity Log
```http
POST /logs/
Content-Type: application/json

{
  "robot_id": "robot-001",
  "activity_type": "movement",
  "message": "Robot moved from Warehouse A to Warehouse B"
}
```

**Response:** `201 Created` with log details

#### 2. Get All Logs
```http
GET /logs/?skip=0&limit=100
```

**Response:** `200 OK` with list of logs

#### 3. Get Robot Logs
```http
GET /logs/robot/{robot_id}?skip=0&limit=100
```

**Response:** `200 OK` with logs for specific robot

#### 4. Get Specific Log
```http
GET /logs/{log_id}
```

**Response:** `200 OK` with log details

### Vision Results Endpoint

#### Store Vision Results
```http
POST /vision/results?robot_id=robot-001
Content-Type: application/json

{
  "detected_objects": ["box", "person"],
  "confidence": 0.95,
  "timestamp": "2025-07-12T10:00:00Z"
}
```

**Response:** `200 OK` with confirmation

## Error Handling

The API uses standard HTTP status codes:

- `200 OK` - Successful GET, PUT, PATCH requests
- `201 Created` - Successful POST requests
- `204 No Content` - Successful DELETE requests
- `404 Not Found` - Resource not found
- `409 Conflict` - Resource already exists (e.g., duplicate robot ID)
- `422 Unprocessable Entity` - Validation error
- `500 Internal Server Error` - Server error

Error responses follow this format:
```json
{
  "detail": "Error message",
  "status_code": 404
}
```

## Database

The application uses SQLite by default. The database file (`robots.db`) will be created automatically in the project root when you first run the application.

### Database Schema

**Robots Table:**
- `id` (String, Primary Key)
- `name` (String)
- `type` (String)
- `status` (String)
- `battery_percentage` (Float)
- `location` (String, nullable)
- `mode` (Enum: idle, charging, active)
- `error_state` (String, nullable)
- `created_at` (DateTime)
- `updated_at` (DateTime)

**Robot Logs Table:**
- `id` (Integer, Primary Key)
- `robot_id` (String, Foreign Key)
- `activity_type` (String)
- `message` (Text)
- `timestamp` (DateTime)

## Docker Support

### Build Docker Image

```bash
docker build -t robot-api .
```

### Run Docker Container

```bash
docker run -p 8000:8000 robot-api
```

The API will be available at http://localhost:8000

## Example Usage

### Using cURL

```bash
# Register a robot
curl -X POST "http://localhost:8000/robots/" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "robot-001",
    "name": "Alpha Bot",
    "type": "Delivery",
    "battery_percentage": 100.0,
    "mode": "idle"
  }'

# Update robot status
curl -X PATCH "http://localhost:8000/robots/status/robot-001" \
  -H "Content-Type: application/json" \
  -d '{
    "battery_percentage": 85.0,
    "mode": "active",
    "location": "Warehouse B"
  }'

# Get all robots
curl -X GET "http://localhost:8000/robots/"

# Create a log
curl -X POST "http://localhost:8000/logs/" \
  -H "Content-Type: application/json" \
  -d '{
    "robot_id": "robot-001",
    "activity_type": "movement",
    "message": "Robot completed delivery task"
  }'
```

### Using Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Register a robot
robot_data = {
    "id": "robot-001",
    "name": "Alpha Bot",
    "type": "Delivery",
    "battery_percentage": 100.0,
    "mode": "idle"
}
response = requests.post(f"{BASE_URL}/robots/", json=robot_data)
print(response.json())

# Update status
update_data = {
    "battery_percentage": 75.0,
    "mode": "active"
}
response = requests.patch(
    f"{BASE_URL}/robots/status/robot-001",
    json=update_data
)
print(response.json())
```

## Development

### Code Structure

- **models.py**: SQLAlchemy ORM models for database tables
- **schemas.py**: Pydantic models for request/response validation
- **database.py**: Database connection and session management
- **routers/robots.py**: All robot-related endpoints
- **routers/logs.py**: All log-related endpoints
- **main.py**: FastAPI app initialization and configuration

### Adding New Features

1. Add new models in `models.py`
2. Add corresponding schemas in `schemas.py`
3. Create router endpoints in `routers/`
4. Include router in `main.py`

## License

This project is provided as-is for educational and development purposes.

