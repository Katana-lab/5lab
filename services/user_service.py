from dao.user_dao import UserDAO
from dto.user_dto import UserDTO

class UserService:

    @staticmethod
    def get_users():
        return [UserDTO(*u).to_dict() for u in UserDAO.find_all()]

    @staticmethod
    def create_user(data):
        UserDAO.insert(data["username"], data["email"], data["password"])

    @staticmethod
    def delete_user(user_id):
        UserDAO.delete(user_id)

    @staticmethod
    def update_user(user_id, data):
        username = data.get("username")
        email = data.get("email")
        UserDAO.update(user_id, username, email)