from database.connection import Database


class Client:
    @staticmethod
    def get_all():
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM clients ORDER BY last_name, first_name")
        return cursor.fetchall()

    @staticmethod
    def get_by_id(client_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM clients WHERE id = %s", (client_id,))
        return cursor.fetchone()

    @staticmethod
    def search(query):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM clients WHERE first_name LIKE %s OR last_name LIKE %s OR phone LIKE %s OR email LIKE %s"
        search_term = f"%{query}%"
        cursor.execute(sql, (search_term, search_term, search_term, search_term))
        return cursor.fetchall()

    @staticmethod
    def create(first_name, last_name, phone="", email="", address=""):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO clients (first_name, last_name, phone, email, address) VALUES (%s, %s, %s, %s, %s)",
            (first_name, last_name, phone, email, address)
        )
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(client_id, first_name, last_name, phone, email, address):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE clients SET first_name = %s, last_name = %s, phone = %s, email = %s, address = %s WHERE id = %s",
            (first_name, last_name, phone, email, address, client_id)
        )
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def delete(client_id):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM clients WHERE id = %s", (client_id,))
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def get_purchase_history(client_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT s.id, s.date, s.total, s.status,
                   GROUP_CONCAT(p.name SEPARATOR ', ') as products
            FROM sales s
            LEFT JOIN sale_items si ON s.id = si.sale_id
            LEFT JOIN products p ON si.product_id = p.id
            WHERE s.client_id = %s
            GROUP BY s.id
            ORDER BY s.date DESC
        """, (client_id,))
        return cursor.fetchall()