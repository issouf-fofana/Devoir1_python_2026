from models.client import Client
from utils.validators import validate_email, validate_phone


class ClientController:
    @staticmethod
    def get_all_clients():
        return Client.get_all()

    @staticmethod
    def search_clients(query):
        return Client.search(query)

    @staticmethod
    def get_client_by_id(client_id):
        return Client.get_by_id(client_id)

    @staticmethod
    def create_client(first_name, last_name, phone="", email="", address=""):
        if not first_name or not last_name:
            raise ValueError("Le prénom et le nom sont obligatoires")

        if email and not validate_email(email):
            raise ValueError("Email invalide")

        if phone and not validate_phone(phone):
            raise ValueError("Téléphone invalide")

        return Client.create(first_name, last_name, phone, email, address)

    @staticmethod
    def update_client(client_id, first_name, last_name, phone, email, address):
        if not first_name or not last_name:
            raise ValueError("Le prénom et le nom sont obligatoires")

        if email and not validate_email(email):
            raise ValueError("Email invalide")

        if phone and not validate_phone(phone):
            raise ValueError("Téléphone invalide")

        return Client.update(client_id, first_name, last_name, phone, email, address)

    @staticmethod
    def delete_client(client_id):
        return Client.delete(client_id)

    @staticmethod
    def get_client_purchase_history(client_id):
        return Client.get_purchase_history(client_id)