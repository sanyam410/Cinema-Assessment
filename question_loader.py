
import json
from pathlib import Path

from database import questions_collection


QUESTION_FILE = (
    Path(__file__).parent
    / "question_bank"
    / "film_knowledge.json"
)


VALID_DIFFICULTIES = {
    "Beginner",
    "Intermediate",
    "Advanced",
    "Expert"
}

VALID_COGNITIVE_LEVELS = {
    "Recognition",
    "Understanding",
    "Application",
    "Analysis",
    "Evaluation"
}


def validate_questions(questions):

    if not isinstance(questions, list) or not questions:
        raise ValueError("Question bank must be a non-empty list.")

    required_fields = [
        "id", "dimension", "subtopic", "film",
        "cognitive_level", "difficulty", "format",
        "question", "options", "correct_answer",
        "explanation", "sources", "verification_status",
        "review_status", "reviewer_notes", "version"
    ]

    question_ids = set()

    for question in questions:

        for field in required_fields:
            if field not in question:
                raise ValueError(
                    f"Missing field '{field}' in question."
                )

        question_id = question["id"]

        if question_id in question_ids:
            raise ValueError(f"Duplicate question ID: {question_id}")

        question_ids.add(question_id)

        if (
            not isinstance(question["question"], str)
            or not question["question"].strip()
        ):
            raise ValueError(f"Invalid question text: {question_id}")

        options = question["options"]

        if not isinstance(options, list) or len(options) != 4:
            raise ValueError(
                f"{question_id} must have exactly four options."
            )

        if not all(
            isinstance(option, str) and option.strip()
            for option in options
        ):
            raise ValueError(f"Invalid options in {question_id}.")

        if len(set(options)) != 4:
            raise ValueError(f"Duplicate options in {question_id}.")

        answer = question["correct_answer"]

        if type(answer) is not int or answer not in range(4):
            raise ValueError(f"Invalid answer index in {question_id}.")

        if question["difficulty"] not in VALID_DIFFICULTIES:
            raise ValueError(f"Invalid difficulty in {question_id}.")

        if question["cognitive_level"] not in VALID_COGNITIVE_LEVELS:
            raise ValueError(
                f"Invalid cognitive level in {question_id}."
            )

        if not isinstance(question["sources"], list):
            raise ValueError(f"Invalid sources in {question_id}.")

        if not isinstance(question["reviewer_notes"], str):
            raise ValueError(
                f"Invalid reviewer notes in {question_id}."
            )

        if (
            not isinstance(question["explanation"], str)
            or not question["explanation"].strip()
        ):
            raise ValueError(f"Invalid explanation in {question_id}.")

        if type(question["version"]) is not int or question["version"] < 1:
            raise ValueError(f"Invalid version in {question_id}.")

    return questions


def load_json_questions():
    """Load and validate questions from the JSON file."""

    with open(QUESTION_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    return validate_questions(questions)


def load_questions():
    """Load and validate questions from MongoDB."""

    questions = list(
        questions_collection.find({}, {"_id": 0})
    )

    if not questions:
        raise ValueError(
            "No questions found in MongoDB. "
            "Run seed_database.py first."
        )

    return validate_questions(questions)


if __name__ == "__main__":

    questions = load_json_questions()

    print("MongoDB question bank validated successfully!")
    print(f"Total questions: {len(questions)}")

    for question in questions:
        print(f"{question['id']} - {question['film']}")
