import os, bcrypt, jwt, datetime
from flask import current_app, request, jsonify
from functools import wraps

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def create_jwt(payload: dict, exp_minutes: int = 60) -> str:
    secret = current_app.config.get('SECRET_KEY')
    payload = payload.copy()
    payload.update({'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=exp_minutes)})
    return jwt.encode(payload, secret, algorithm='HS256')

def decode_jwt(token: str):
    secret = current_app.config.get('SECRET_KEY')
    return jwt.decode(token, secret, algorithms=['HS256'])

def jwt_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.headers.get('Authorization', '')
        if not auth.startswith('Bearer '):
            return jsonify({'error':'Authorization header required (Bearer TOKEN)'}), 401
        token = auth.split(' ',1)[1].strip()
        try:
            data = decode_jwt(token)
            request.jwt_payload = data
        except Exception as e:
            return jsonify({'error':'Invalid token', 'msg': str(e)}), 401
        return f(*args, **kwargs)
    return decorated
