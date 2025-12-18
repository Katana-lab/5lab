from flask import Blueprint, jsonify, request
from services.user_service import UserService
from services.story_service import StoryService
from services.comment_service import CommentService
from services.follower_service import FollowerService

user_bp = Blueprint("users", __name__)

@user_bp.route("/users", methods=["GET"])
def get_users():
    return jsonify(UserService.get_users())

@user_bp.route("/users", methods=["POST"])
def create_user():
    UserService.create_user(request.json)
    return jsonify({"status": "created"})

@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    UserService.delete_user(user_id)
    return jsonify({"status": "deleted"})

@user_bp.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    UserService.update_user(user_id, request.json)
    return jsonify({"status": "updated"})

@user_bp.route("/users/<int:user_id>/stories", methods=["GET"])
def get_user_stories(user_id):
    return jsonify(StoryService.get_stories_by_user(user_id))

@user_bp.route("/users/<int:user_id>/comments", methods=["GET"])
def get_user_comments(user_id):
    return jsonify(CommentService.get_comments_by_user(user_id))

@user_bp.route("/users/<int:user_id>/followers", methods=["GET"])
def get_user_followers(user_id):
    return jsonify(FollowerService.get_followers(user_id))

@user_bp.route("/users/<int:user_id>/following", methods=["GET"])
def get_user_following(user_id):
    return jsonify(FollowerService.get_following(user_id))