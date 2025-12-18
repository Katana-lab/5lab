from dao.story_dao import StoryDAO
from dto.story_dto import StoryDTO

class StoryService:

    @staticmethod
    def get_stories():
        return [StoryDTO(*s).to_dict() for s in StoryDAO.find_all()]

    @staticmethod
    def create_story(data):
        StoryDAO.insert(data["user_id"], data["expires_at"])

    @staticmethod
    def delete_story(story_id):
        StoryDAO.delete(story_id)

    @staticmethod
    def update_story(story_id, data):
        expires_at = data.get("expires_at")
        StoryDAO.update(story_id, expires_at)

    @staticmethod
    def get_stories_by_user(user_id):
        return [StoryDTO(*s).to_dict() for s in StoryDAO.find_by_user(user_id)]