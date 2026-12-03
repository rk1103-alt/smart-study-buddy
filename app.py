import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database.db"

load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)


def initialize_database():
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS study_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    notes TEXT NOT NULL,
                    questions TEXT NOT NULL
                )
                """
            )

initialize_database()


@app.get("/")
def index():
    return render_template("index.html")


# Retrieve previously saved study sessions
@app.get("/history")
def get_history():
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row

        sessions = connection.execute(
            "SELECT id, notes, questions FROM study_sessions ORDER BY id DESC"
        ).fetchall()

    history = []

    for session in sessions:
        history.append({
            "id": session["id"],
            "notes": session["notes"],
            "questions": json.loads(session["questions"])
        })

    return jsonify(history)


# Delete a saved study session
@app.delete("/history/<int:session_id>")
def delete_session(session_id):
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            cursor = connection.execute(
                "DELETE FROM study_sessions WHERE id = ?",
                (session_id,)
            )

            if cursor.rowcount == 0:
                return jsonify(error="Study session not found."), 404

    return jsonify(message="Study session deleted successfully.")


# Generate practice questions and answers
@app.post("/generate")
def generate():
    payload = request.get_json(silent=True)
    notes = payload.get("notes") if isinstance(payload, dict) else None

    if not isinstance(notes, str) or not notes.strip():
        return jsonify(error="Enter some notes before generating questions."), 400

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        return jsonify(error="OPENROUTER_API_KEY is not configured."), 503

    try:
        print("DEBUG: Connecting to OpenRouter...")

        client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
        )

        print("DEBUG: Sending prompt to AI...")

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {
                    "role": "user",
                    "content": (
                        "Create exactly 3 useful practice questions based on the notes. "
                        "Provide a clear and accurate answer for each question. "
                        'Return only a JSON object with one key, "questions", whose value '
                        "is an array of 3 objects. "
                        'Each object must contain a "question" string and an "answer" string. '
                        "Keep the answers concise and educational.\n\n"
                        f"Notes:\n{notes.strip()}"
                    ),
                }
            ],
            response_format={"type": "json_object"},
        )

        print("DEBUG: Response received!")

        response_text = response.choices[0].message.content
        result = json.loads(response_text)
        questions = result.get("questions")

        # Validate the number of questions
        if not isinstance(questions, list) or len(questions) != 3:
            raise ValueError("The AI did not return exactly 3 questions.")

        # Validate that every question has an answer
        for question in questions:
            if (
                not isinstance(question, dict)
                or not isinstance(question.get("question"), str)
                or not isinstance(question.get("answer"), str)
                or not question["question"].strip()
                or not question["answer"].strip()
            ):
                raise ValueError("The AI returned an invalid question or answer.")

    except Exception as e:
        print("\n\n" + "=" * 50)
        print("!!! ERROR OCCURRED !!!")
        print(str(e))
        print("=" * 50 + "\n\n")
        return jsonify(error=f"AI Error: {str(e)}"), 502

    # Save questions and answers to the database
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            cursor = connection.execute(
                "INSERT INTO study_sessions (notes, questions) VALUES (?, ?)",
                (notes.strip(), json.dumps(questions)),
            )
            session_id = cursor.lastrowid

    return jsonify(id=session_id, questions=questions)


if __name__ == "__main__":
    app.run(debug=True)