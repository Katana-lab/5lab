from dao.comment_dao import CommentDAO
from dto.comment_dto import CommentDTO

class CommentService:

    @staticmethod
    def get_comments():
        return [CommentDTO(*c).to_dict() for c in CommentDAO.find_all()]

    @staticmethod
    def create_comment(data):
        CommentDAO.insert(data["story_id"], data["user_id"], data["content"])

    @staticmethod
    def delete_comment(comment_id):
        CommentDAO.delete(comment_id)

    @staticmethod
    def update_comment(comment_id, data):
        content = data.get("content")
        CommentDAO.update(comment_id, content)
    
    @staticmethod
    def get_comments_by_story(story_id):
         return [CommentDTO(*c).to_dict() for c in CommentDAO.find_by_story(story_id)]
    
    @staticmethod
    def get_comments_by_user(user_id):
         return [CommentDTO(*c).to_dict() for c in CommentDAO.find_by_user(user_id)]