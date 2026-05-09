from flask import Blueprint
from flask import request

import requests
import os


tutor_bp = Blueprint(
    "tutor",
    __name__
)


GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY"
)


@tutor_bp.route(
    "/tutor",
    methods=["POST"]
)
def tutor():

    data = request.json

    topic = data["topic"]

    prompt = f"""
Teach this topic simply:

{topic}

Include:
- explanation
- examples
- key points
"""

    response = requests.post(

        "https://api.groq.com/openai/v1/chat/completions",

        headers={

            "Authorization":
                f"Bearer {GROQ_API_KEY}",

            "Content-Type":
                "application/json"
        },

        json={

            "model":
                "llama-3.1-8b-instant",

            "messages": [

                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    result = response.json()

    print(result)

    answer = result["choices"][0]["message"]["content"]

    return {
        "answer": answer
    }
