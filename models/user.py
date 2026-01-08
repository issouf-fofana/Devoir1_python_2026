from database.connection import Database


class User:
    @staticmethod
    def get_by_username(username):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM users WHERE username=%s AND is_active=1",
            (username,)
        )
        return cursor.fetchone()

    @staticmethod
    def get_all():
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, username, role, is_active FROM users ORDER BY username")
        return cursor.fetchall()

    @staticmethod
    def get_by_id(user_id):
        conn = Database.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        return cursor.fetchone()

    @staticmethod
    def create(username, password_hash, role='vendeur'):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
            (username, password_hash, role)
        )
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(user_id, username, role, is_active):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET username = %s, role = %s, is_active = %s WHERE id = %s",
            (username, role, is_active, user_id)
        )
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def update_password(user_id, password_hash):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET password_hash = %s WHERE id = %s",
            (password_hash, user_id)
        )
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def delete(user_id):
        conn = Database.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        conn.commit()
        return cursor.rowcount > 0
