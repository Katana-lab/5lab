class StoryDTO:
    def __init__(self, story_id, user_id, created_at, expires_at):
        self.story_id = story_id
        self.user_id = user_id
        self.created_at = str(created_at)
        self.expires_at = str(expires_at)

    def to_dict(self):
        return self.__dict__
