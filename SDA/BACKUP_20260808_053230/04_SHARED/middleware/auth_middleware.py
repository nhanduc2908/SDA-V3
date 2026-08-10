\"\"\"
AUTH MIDDLEWARE - Authentication Middleware
\"\"\"

from flask import request, g, jsonify
import jwt
from ..constants.status_codes import StatusCodes

class AuthMiddleware:
    @staticmethod
    def authenticate():
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'success': False, 'message': 'Authorization token required'}), StatusCodes.UNAUTHORIZED
        try:
            payload = jwt.decode(token, 'secret_key', algorithms=['HS256'])
            g.user = payload
            return None
        except jwt.ExpiredSignatureError:
            return jsonify({'success': False, 'message': 'Token expired'}), StatusCodes.UNAUTHORIZED
        except jwt.InvalidTokenError:
            return jsonify({'success': False, 'message': 'Invalid token'}), StatusCodes.UNAUTHORIZED
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), StatusCodes.UNAUTHORIZED
    
    @staticmethod
    def get_current_user():
        return getattr(g, 'user', None)
    
    @staticmethod
    def is_authenticated():
        return getattr(g, 'user', None) is not None
