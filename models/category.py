from database.connection import Database


class Category:
    @staticmethod
    def get_all():
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM categories ORDER BY name")
        return cursor.fetchall()

    @staticmethod
    def get_by_id(category_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM categories WHERE id = %s", (category_id,))
        return cursor.fetchone()

    @staticmethod
    def create(name, description=""):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO categories (name, description) VALUES (%s, %s)",
            (name, description)
        )
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(category_id, name, description):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE categories SET name = %s, description = %s WHERE id = %s",
            (name, description, category_id)
        )
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def delete(category_id):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM categories WHERE id = %s", (category_id,))
        conn.commit()
        return cursor.rowcount > 0