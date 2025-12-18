from db.mysql import get_connection

class UserDAO:

    @staticmethod
    def find_all():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT user_id, username, email FROM Users")
        res = cur.fetchall()
        conn.close()
        return res

    @staticmethod
    def insert(username, email, password):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Users (username, email, password_hash) VALUES (%s,%s,%s)",
            (username, email, password)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def delete(user_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM Users WHERE user_id=%s", (user_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def update(user_id, username=None, email=None):
        conn = get_connection()
        cur = conn.cursor()
        
        if username is not None and email is not None:
            cur.execute(
                "UPDATE Users SET username = %s, email = %s WHERE user_id = %s",
                (username, email, user_id)
            )
        elif username is not None:
            cur.execute(
                "UPDATE Users SET username = %s WHERE user_id = %s",
                (username, user_id)
            )
        elif email is not None:
            cur.execute(
                "UPDATE Users SET email = %s WHERE user_id = %s",
                (email, user_id)
            )
        
        conn.commit()
        conn.close()