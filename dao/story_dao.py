from db.mysql import get_connection

class StoryDAO:

    @staticmethod
    def find_all():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Stories")
        res = cur.fetchall()
        conn.close()
        return res

    @staticmethod
    def insert(user_id, expires_at):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Stories (user_id, expires_at) VALUES (%s,%s)",
            (user_id, expires_at)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def delete(story_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM Stories WHERE story_id=%s", (story_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def update(story_id, expires_at=None):
        conn = get_connection()
        cur = conn.cursor()
        
        if expires_at is not None:
            cur.execute(
                "UPDATE Stories SET expires_at = %s WHERE story_id = %s",
                (expires_at, story_id)
            )
            conn.commit()
        
        conn.close()
    
    @staticmethod
    def find_by_user(user_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Stories WHERE user_id = %s", (user_id,))
        res = cur.fetchall()
        conn.close()
        return res