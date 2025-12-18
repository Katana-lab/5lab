from db.mysql import get_connection

class FollowerDAO:

    @staticmethod
    def find_followers(user_id):
        """Хто слідкує за цим користувачем"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT u.user_id, u.username, u.email 
            FROM Users u
            JOIN Followers f ON u.user_id = f.follower_id
            WHERE f.following_id = %s
        """, (user_id,))
        res = cur.fetchall()
        conn.close()
        return res

    @staticmethod
    def find_following(user_id):
        """За ким слідкує цей користувач"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT u.user_id, u.username, u.email 
            FROM Users u
            JOIN Followers f ON u.user_id = f.following_id
            WHERE f.follower_id = %s
        """, (user_id,))
        res = cur.fetchall()
        conn.close()
        return res