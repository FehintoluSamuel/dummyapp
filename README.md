# FastAPI Authentication System

## 🚀 Setup Instructions

1. Clone the repo:

```bash
git clone https://github.com/FehintoluSamuel/dummyapp.git
cd dummyapp

 2. Create virtual environment:

python -m venv venv
venv\Scripts\activate   # Windows

 3. Install dependencies:

pip install -r requirements.txt

 4. Run the server:

uvicorn app_main:app --reload

🔐 Authentication Flow

Signup

POST /signup
Body:
 • email
 • password

Login

POST /login
Returns:
 • access_token

Protected Route

GET /profile

Header:
Authorization: Bearer 

📌 Notes
 • Uses JWT authentication
 • Passwords are hashed using bcrypt