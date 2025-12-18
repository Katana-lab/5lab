from db.mysql import get_connection

class TagDAO:

    @staticmethod
    def find_tags_by_story(story_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT t.tag_id, t.tag_name 
            FROM Tags t
            JOIN Story_Tags st ON t.tag_id = st.tag_id
            WHERE st.story_id = %s
        """, (story_id,))
        res = cur.fetchall()
        conn.close()
        return res

    @staticmethod
    def find_stories_by_tag(tag_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT s.story_id, s.user_id, s.created_at, s.expires_at 
            FROM Stories s
            JOIN Story_Tags st ON s.story_id = st.story_id
            WHERE st.tag_id = %s
        """, (tag_id,))
        res = cur.fetchall()
        conn.close()
        return res