from flask import Blueprint, jsonify
from services.tag_service import TagService

tag_bp = Blueprint("tags", __name__)

@tag_bp.route("/tags/<int:tag_id>/stories", methods=["GET"])
def get_tag_stories(tag_id):
    return jsonify(TagService.get_stories_by_tag(tag_id))