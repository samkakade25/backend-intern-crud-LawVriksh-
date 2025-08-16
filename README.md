# Backend Intern CRUD Assignment – Blog Management API

## 📌 Project Overview
This project is a **Blog Management System** built with **FastAPI** and **MongoDB**.  
It provides CRUD functionality for blog posts along with **likes** and **comments**, and uses **JWT authentication** to protect write operations.

---

## ⚙️ Tech Stack
- FastAPI (Python 3.12)
- MongoDB (Atlas or local instance)
- Motor (async MongoDB driver)
- JWT (python-jose)
- Passlib (bcrypt hashing)

---

## 🚀 Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/samkakade25/backend-intern-crud-LawVriksh-.git
cd backend-intern-crud/src
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
MONGO_URI=mongodb://localhost:27017
DB_NAME=blogdb
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Run the Server
```bash
uvicorn app.main:app --reload
```

# Server will be availabe at
 http://127.0.0.1:8000

## Postman Collection
 https://www.postman.com/spaceflight-geologist-44542914/public-workplace/collection/xuzk2o3/backend-intern-crud-lawvriksh?action=share&creator=32467370
 

## API Endpoints

### Auth
POST /api/users/register → Register new user

POST /api/users/login → Login & get JWT

### Posts (CRUD)
POST /api/posts → Create post (JWT required)

GET /api/posts → Get all posts

GET /api/posts/{id} → Get single post

PUT /api/posts/{id} → Update post (JWT required, only owner)

DELETE /api/posts/{id} → Delete post (JWT required, only owner)

### Likes
POST /api/posts/{id}/like → Like post (JWT required, one like per user)

### Comments
POST /api/posts/{id}/comment → Add comment (JWT required)

GET /api/posts/{id}/comments → Get comments for post