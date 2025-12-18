from dao.tag_dao import TagDAO
from dto.tag_dto import TagDTO
from dto.story_dto import StoryDTO

class TagService:

    @staticmethod
    def get_tags_by_story(story_id):
        return [TagDTO(*t).to_dict() for t in TagDAO.find_tags_by_story(story_id)]

    @staticmethod
    def get_stories_by_tag(tag_id):
        return [StoryDTO(*s).to_dict() for s in TagDAO.find_stories_by_tag(tag_id)]