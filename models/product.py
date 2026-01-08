from database.connection import Database


class Product:
    @staticmethod
    def get_all():
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.*, c.name as category_name
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            ORDER BY p.name
        """)
        return cursor.fetchall()

    @staticmethod
    def get_by_id(product_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.*, c.name as category_name
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            WHERE p.id = %s
        """, (product_id,))
        return cursor.fetchone()

    @staticmethod
    def get_low_stock():
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.*, c.name as category_name
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            WHERE p.current_stock <= p.min_stock
            ORDER BY p.current_stock ASC
        """)
        return cursor.fetchall()

    @staticmethod
    def create(name, category_id, purchase_price, sale_price, min_stock=0, current_stock=0):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, category_id, purchase_price, sale_price, min_stock, current_stock) VALUES (%s, %s, %s, %s, %s, %s)",
            (name, category_id, purchase_price, sale_price, min_stock, current_stock)
        )
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(product_id, name, category_id, purchase_price, sale_price, min_stock, current_stock):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET name = %s, category_id = %s, purchase_price = %s, sale_price = %s, min_stock = %s, current_stock = %s WHERE id = %s",
            (name, category_id, purchase_price, sale_price, min_stock, current_stock, product_id)
        )
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def update_stock(product_id, quantity_change):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET current_stock = current_stock + %s WHERE id = %s",
            (quantity_change, product_id)
        )
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def delete(product_id):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
        conn.commit()
        return cursor.rowcount > 0