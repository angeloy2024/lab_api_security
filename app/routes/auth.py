from flask import Blueprint, request, jsonify
from .. import db, limiter
from ..models import User
from ..utils import hash_password, check_password, create_jwt
from sqlalchemy.exc import IntegrityError

bp = Blueprint('auth', __name__)

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json(force=True, silent=True) or {}
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error':'username and password required'}), 400
    u = User(username=username, password_hash=hash_password(password))
    try:
        db.session.add(u)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error':'username exists'}), 409
    return jsonify({'msg':'user created','user':u.to_dict()}), 201

@bp.route('/login', methods=['POST'])
@limiter.limit('10 per minute')
def login():
    data = request.get_json(force=True, silent=True) or {}
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error':'username and password required'}), 400
    u = User.query.filter_by(username=username).first()
    if not u or not check_password(password, u.password_hash):
        return jsonify({'error':'invalid credentials'}), 401
    token = create_jwt({'sub': str(u.id), 'username': u.username}, exp_minutes=60)
    return jsonify({'access_token': token}), 200
