from models.user import User
from utils.password import hash_password


class UserController:
    @staticmethod
    def get_all_users():
        return User.get_all()

    @staticmethod
    def get_user_by_id(user_id):
        return User.get_by_id(user_id)

    @staticmethod
    def create_user(username, password, role='vendeur'):
        if not username or not password:
            raise ValueError("Le nom d'utilisateur et le mot de passe sont obligatoires")

        if len(password) < 6:
            raise ValueError("Le mot de passe doit contenir au moins 6 caractères")

        valid_roles = ['admin', 'manager', 'vendeur']
        if role not in valid_roles:
            raise ValueError("Rôle invalide")

        # Check if username exists
        existing = User.get_by_username(username)
        if existing:
            raise ValueError("Ce nom d'utilisateur existe déjà")

        password_hash = hash_password(password)
        return User.create(username, password_hash, role)

    @staticmethod
    def update_user(user_id, username, role, is_active):
        if not username:
            raise ValueError("Le nom d'utilisateur est obligatoire")

        valid_roles = ['admin', 'manager', 'vendeur']
        if role not in valid_roles:
            raise ValueError("Rôle invalide")

        return User.update(user_id, username, role, is_active)

    @staticmethod
    def change_password(user_id, new_password):
        if len(new_password) < 6:
            raise ValueError("Le mot de passe doit contenir au moins 6 caractères")

        password_hash = hash_password(new_password)
        return User.update_password(user_id, password_hash)

    @staticmethod
    def delete_user(user_id):
        return User.delete(user_id)