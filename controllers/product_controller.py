from models.product import Product
from models.category import Category


class ProductController:
    @staticmethod
    def get_all_products():
        return Product.get_all()

    @staticmethod
    def get_product_by_id(product_id):
        return Product.get_by_id(product_id)

    @staticmethod
    def get_low_stock_products():
        return Product.get_low_stock()

    @staticmethod
    def create_product(name, category_id, purchase_price, sale_price, min_stock=0, current_stock=0):
        if not name:
            raise ValueError("Le nom du produit est obligatoire")

        if purchase_price < 0 or sale_price < 0:
            raise ValueError("Les prix doivent être positifs")

        if sale_price < purchase_price:
            raise ValueError("Le prix de vente doit être supérieur au prix d'achat")

        if min_stock < 0 or current_stock < 0:
            raise ValueError("Les stocks doivent être positifs")

        return Product.create(name, category_id, purchase_price, sale_price, min_stock, current_stock)

    @staticmethod
    def update_product(product_id, name, category_id, purchase_price, sale_price, min_stock, current_stock):
        if not name:
            raise ValueError("Le nom du produit est obligatoire")

        if purchase_price < 0 or sale_price < 0:
            raise ValueError("Les prix doivent être positifs")

        if sale_price < purchase_price:
            raise ValueError("Le prix de vente doit être supérieur au prix d'achat")

        if min_stock < 0 or current_stock < 0:
            raise ValueError("Les stocks doivent être positifs")

        return Product.update(product_id, name, category_id, purchase_price, sale_price, min_stock, current_stock)

    @staticmethod
    def update_stock(product_id, quantity_change):
        return Product.update_stock(product_id, quantity_change)

    @staticmethod
    def delete_product(product_id):
        return Product.delete(product_id)

    @staticmethod
    def get_all_categories():
        return Category.get_all()

    @staticmethod
    def create_category(name, description=""):
        if not name:
            raise ValueError("Le nom de la catégorie est obligatoire")

        return Category.create(name, description)

    @staticmethod
    def update_category(category_id, name, description):
        if not name:
            raise ValueError("Le nom de la catégorie est obligatoire")

        return Category.update(category_id, name, description)

    @staticmethod
    def delete_category(category_id):
        return Category.delete(category_id)