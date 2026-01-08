from models.user import User
from utils.password import verify_password

class AuthController:

    @staticmethod
    def login(username, password):
        user = User.get_by_username(username)
        if not user:
            return None

        if verify_password(password, user["password_hash"]):
            return user

        return None
