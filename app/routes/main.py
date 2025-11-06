from flask import Blueprint, jsonify

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return jsonify({'mensaje': '¡Bienvenido a la API de seguridad!'})
