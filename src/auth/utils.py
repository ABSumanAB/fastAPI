from passlib.context import CryptContext
from datetime import timedelta,datetime
from src.config import Config
import uuid

from datetime import timedelta,datetime,timezone
import logging
import jwt

password_context =CryptContext(
    schemes=['bcrypt']
)

ACCESS_TOKEN_EXPIRY =36000
REFRESH_TOKEN_EXPIRY=2

def generate_password_hash(password:str) ->str:
    if len(password.encode("utf-8"))>72:
        raise ValueError("password cant be longer than 72 byte")
        
    return password_context.hash(password)



def verify_password(password:str,password_hash:str) -> bool:
    if len(password.encode("utf-8"))>72:
        return False
    return password_context.verify(password,password_hash)


def create_access_token(user_data:dict,expiry:timedelta=None ,refresh: bool= False) -> str:
    payload={
        'user':user_data,
        'exp':datetime.now()+(expiry if expiry is not None else timedelta(minutes=60)),
        'jti':str(uuid.uuid4()),
        'refresh':refresh
    }
    # payload[]=user_data
    # payload[]=datetime.now()+(expiry if expiry is not None else timedelta(seconds=ACCESS_TOKEN_EXPIRY))
    token=jwt.encode(
        payload=payload,
        key=Config.JWT_SECRET,
        algorithm=Config.JWT_ALGORITHM
    )

    return token

def decode_token(token: str) -> dict:
    print("$%$^"*45)
    print("sectekey=",Config.JWT_SECRET)
    print("secrettgtype=",type(Config.JWT_SECRET))
    try:
        token_data=jwt.decode(
            jwt=token,
           Config.JWT_SECRET,
            algorithms=[Config.JWT_ALGORITHM]
        )

        return token_data
    except jwt.PyJWTError as jwte:
        logging.exception(jwte)
        return None
    except Exception as e:
        logging.exception(e)
        return None
    