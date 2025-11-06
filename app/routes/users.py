from flask import Blueprint, jsonify
from ..models import User
from ..utils import jwt_required

bp = Blueprint('users', __name__)

@bp.route('/users', methods=['GET'])
@jwt_required
def list_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])

@bp.route('/public', methods=['GET'])
def public_data():
    return jsonify({'msg':'Public data - no auth required', 'time': str(__import__('datetime').datetime.utcnow())})
