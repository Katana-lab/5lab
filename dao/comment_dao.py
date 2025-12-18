from db.mysql import get_connection

class CommentDAO:

    @staticmethod
    def find_all():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Comments")
        res = cur.fetchall()
        conn.close()
        return res

    @staticmethod
    def insert(story_id, user_id, content):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Comments (story_id, user_id, content) VALUES (%s,%s,%s)",
            (story_id, user_id, content)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def delete(comment_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM Comments WHERE comment_id=%s", (comment_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def update(comment_id, content=None):
        conn = get_connection()
        cur = conn.cursor()
        
        if content is not None:
            cur.execute(
                "UPDATE Comments SET content = %s WHERE comment_id = %s",
                (content, comment_id)
            )
            conn.commit()
        
        conn.close()
    
    @staticmethod
    def find_by_story(story_id):
         conn = get_connection()
         cur = conn.cursor()
         cur.execute("SELECT * FROM Comments WHERE story_id = %s", (story_id,))
         res = cur.fetchall()
         conn.close()
         return res
    
    @staticmethod
    def find_by_user(user_id):
         conn = get_connection()
         cur = conn.cursor()
         cur.execute("SELECT * FROM Comments WHERE user_id = %s", (user_id,))
         res = cur.fetchall()
         conn.close()
         return res