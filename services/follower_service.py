from dao.follower_dao import FollowerDAO
from dto.follower_dto import FollowerDTO

class FollowerService:

    @staticmethod
    def get_followers(user_id):
        return [FollowerDTO(*f).to_dict() for f in FollowerDAO.find_followers(user_id)]

    @staticmethod
    def get_following(user_id):
        return [FollowerDTO(*f).to_dict() for f in FollowerDAO.find_following(user_id)]