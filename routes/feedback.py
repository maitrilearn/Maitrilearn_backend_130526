from flask import Blueprint
from flask import request

from services.telegram_service import send_feedback

feedback_bp = Blueprint(
    "feedback",
    __name__
)


@feedback_bp.route(
    "/feedback",
    methods=["POST"]
)
def feedback():

    data = request.json

    send_feedback(
        data["feedback"]
    )

    return {
        "success": True
    }
