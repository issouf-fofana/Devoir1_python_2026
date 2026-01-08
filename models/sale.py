from database.connection import Database
from .product import Product


class Sale:
    @staticmethod
    def get_all():
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT s.*, c.first_name, c.last_name, u.username
            FROM sales s
            LEFT JOIN clients c ON s.client_id = c.id
            LEFT JOIN users u ON s.user_id = u.id
            ORDER BY s.date DESC
        """)
        return cursor.fetchall()

    @staticmethod
    def get_by_id(sale_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT s.*, c.first_name, c.last_name, u.username
            FROM sales s
            LEFT JOIN clients c ON s.client_id = c.id
            LEFT JOIN users u ON s.user_id = u.id
            WHERE s.id = %s
        """, (sale_id,))
        return cursor.fetchone()

    @staticmethod
    def create(client_id, user_id, items):
        conn = Database.get_connection()
        cursor = conn.cursor()

        # Calculate total
        total = 0
        for item in items:
            product = Product.get_by_id(item['product_id'])
            total += product['sale_price'] * item['quantity']

        # Create sale
        cursor.execute(
            "INSERT INTO sales (client_id, user_id, total) VALUES (%s, %s, %s)",
            (client_id, user_id, total)
        )
        sale_id = cursor.lastrowid

        # Add items
        for item in items:
            product = Product.get_by_id(item['product_id'])
            cursor.execute(
                "INSERT INTO sale_items (sale_id, product_id, quantity, unit_price) VALUES (%s, %s, %s, %s)",
                (sale_id, item['product_id'], item['quantity'], product['sale_price'])
            )
            # Update stock
            Product.update_stock(item['product_id'], -item['quantity'])

        conn.commit()
        return sale_id

    @staticmethod
    def update_status(sale_id, status):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE sales SET status = %s WHERE id = %s", (status, sale_id))
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def get_items(sale_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT si.*, p.name as product_name
            FROM sale_items si
            JOIN products p ON si.product_id = p.id
            WHERE si.sale_id = %s
        """, (sale_id,))
        return cursor.fetchall()

    @staticmethod
    def get_sales_by_period(start_date, end_date):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT s.*, c.first_name, c.last_name
            FROM sales s
            LEFT JOIN clients c ON s.client_id = c.id
            WHERE s.date BETWEEN %s AND %s
            ORDER BY s.date DESC
        """, (start_date, end_date))
        return cursor.fetchall()