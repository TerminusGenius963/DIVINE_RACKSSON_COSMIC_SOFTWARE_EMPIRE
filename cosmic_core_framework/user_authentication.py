# user_authentication.py - authentication & simple licensing
from jose import jwt
import time

SECRET = 'divine-secret-placeholder'

def create_token(user_id: str, exp: int = 3600):
    payload = {'sub': user_id, 'exp': int(time.time()) + exp}
    return jwt.encode(payload, SECRET, algorithm='HS256')

def verify_token(token: str):
    try:
        data = jwt.decode(token, SECRET, algorithms=['HS256'])
        return data.get('sub')
    except Exception:
        return None
