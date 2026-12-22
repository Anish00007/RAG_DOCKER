
from fastapi import FastAPI

# 1. Create FastAPI application
app = FastAPI(
    title="My First FastAPI Application",
    description="A basic REST API built using Python and FastAPI",
    version="1.0.0"
)


# 2. Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to my FastAPI application!",
        "status": "Application is running"
    }


# 3. Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# 4. GET endpoint
@app.get("/users")
def get_users():
    users = [
        {"id": 1, "name": "Anish", "role": "Data Engineer"},
        {"id": 2, "name": "Rahul", "role": "Data Scientist"},
        {"id": 3, "name": "Priya", "role": "AI Developer"}
    ]

    return {
        "total_users": len(users),
        "users": users
    }


# 5. GET endpoint with parameter
@app.get("/users/{user_id}")
def get_user(user_id: int):

    return {
        "user_id": user_id,
        "message": f"Fetching details for user {user_id}"
    }


# 6. POST endpoint
@app.post("/users")
def create_user(user: dict):

    return {
        "message": "User created successfully",
        "user_details": user
    }
