from flask import Blueprint, jsonify, request
from services.comment_service import CommentService

comment_bp = Blueprint("comments", __name__)

@comment_bp.route("/comments", methods=["GET"])
def get_comments():
    return jsonify(CommentService.get_comments())

@comment_bp.route("/comments", methods=["POST"])
def create_comment():
    CommentService.create_comment(request.json)
    return jsonify({"status": "created"})

@comment_bp.route("/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    CommentService.delete_comment(comment_id)
    return jsonify({"status": "deleted"})

@comment_bp.route("/comments/<int:comment_id>", methods=["PUT"])
def update_comment(comment_id):
    CommentService.update_comment(comment_id, request.json)
    return jsonify({"status": "updated"})