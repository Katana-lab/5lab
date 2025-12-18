from flask import Blueprint, jsonify, request
from services.story_service import StoryService
from services.comment_service import CommentService
from services.tag_service import TagService

story_bp = Blueprint("stories", __name__)

@story_bp.route("/stories", methods=["GET"])
def get_stories():
    return jsonify(StoryService.get_stories())

@story_bp.route("/stories", methods=["POST"])
def create_story():
    StoryService.create_story(request.json)
    return jsonify({"status": "created"})

@story_bp.route("/stories/<int:story_id>", methods=["DELETE"])
def delete_story(story_id):
    StoryService.delete_story(story_id)
    return jsonify({"status": "deleted"})

@story_bp.route("/stories/<int:story_id>", methods=["PUT"])
def update_story(story_id):
    StoryService.update_story(story_id, request.json)
    return jsonify({"status": "updated"})

@story_bp.route("/stories/<int:story_id>/comments", methods=["GET"])
def get_story_comments(story_id):
    return jsonify(CommentService.get_comments_by_story(story_id))

@story_bp.route("/stories/<int:story_id>/tags", methods=["GET"])
def get_story_tags(story_id):
    return jsonify(TagService.get_tags_by_story(story_id))