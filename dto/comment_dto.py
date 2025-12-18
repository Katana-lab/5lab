class CommentDTO:
    def __init__(self, comment_id, story_id, user_id, content, created_at):
        self.comment_id = comment_id
        self.story_id = story_id
        self.user_id = user_id
        self.content = content
        self.created_at = str(created_at)

    def to_dict(self):
        return self.__dict__
