from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY='mysecretkey'
ALGORITHM='HS256'
ACCESS_TOKEN_EXPIRE_MINUTES=30

#to create a jwt token
def create_access_token(data: dict):
    to_encode=data.copy() #copy the data
    
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) #date and time of expiry
    to_encode.update({'exp':expire}) #update the copied data with the expiry info
    
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithms=ALGORITHM) #encode the expiry info with the key and algorithm
    return encoded_jwt

#to create a function that verifies token
def verify_token(token: str):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.JWTError:
        return None


