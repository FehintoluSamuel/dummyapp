from fastapi import FastAPI, Depends,HTTPException
from database import SessionLocal, engine, Base
from models.users import User
from utils.security import hash_password,verify_password
from sqlalchemy.orm import session
from utils.jwt_handler import create_access_token, verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware

#instantiate fastapi
app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#instantiate HTTPBearer
security=HTTPBearer()

Base.metadata.create_all(bind=engine) #to create tables in the database

@app.get("/")
async def root():
    return {"message": "Hello World"}

"""@app.get("/signup")
async def signup():
    return {"message": "Signup successful"}"""

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/signup")
async def signup(email:str,password:str, username:str):
    db=SessionLocal()
    #to check if user already exists
    if db.query(User).filter(User.email==email).first():
        return {"message": "User already exists"}
    #to create new user
    hashed_password=hash_password(password) #to hash the password
    new_user=User(email=email, password=hashed_password, username=username)
    db.add(new_user)
    db.commit()
    return {'message':'User created successfully'}

@app.post('/login')
async def login(email:str,password:str):
    db=SessionLocal()
    #to check if the email exists
    user=db.query(User).filter(User.email==email).first()
    if not user:
        return {'error':'User not found'}
    if not verify_password(password,user.password):
        return {'error':'Incorrect password'}
    
    #create token
    token=create_access_token({'user_id':user.id})
    return {'access_token':token,'token_type':'bearer'}


def get_current_user(credentials: HTTPAuthorizationCredentials=Depends(security)):
    token=credentials.credentials
    payload=verify_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail='Invalid token')
    return payload

@app.get('/profile')
async def profile(current_user: dict=Depends(get_current_user)):
    return {'message': f'Welcome user {current_user["user_id"]}'}