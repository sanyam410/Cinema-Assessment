
from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)

from bson import ObjectId

from database import attempts_collection
from question_loader import load_questions
from assessment_generator import generate_assessment, TEST_BLUEPRINT
from scoring import calculate_results


# Display a cinematic intermission after these many completed questions.
# The values are independent of question IDs and do not affect scoring.
INTERMISSIONS = {
    10: {
        "quote": "I'm gonna make him an offer he can't refuse.",
        "film": "THE GODFATHER",
        "year": "1972",
        "director": "Francis Ford Coppola",
    },
    25: {
        "quote": "You're gonna need a bigger boat.",
        "film": "JAWS",
        "year": "1975",
        "director": "Steven Spielberg",
    },
    40: {
        "quote": "I'm sorry, Dave. I'm afraid I can't do that.",
        "film": "2001: A SPACE ODYSSEY",
        "year": "1968",
        "director": "Stanley Kubrick",
    },
    60: {
        "quote": "Here's looking at you, kid.",
        "film": "CASABLANCA",
        "year": "1942",
        "director": "Michael Curtiz",
    },
    80: {
        "quote": "I'm ready for my close-up.",
        "film": "SUNSET BOULEVARD",
        "year": "1950",
        "director": "Billy Wilder",
    },
    100: {
        "quote": "All those moments will be lost in time, like tears in rain.",
        "film": "BLADE RUNNER",
        "year": "1982",
        "director": "Ridley Scott",
    },
}


app = Flask(__name__)

import os

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "local-development-key"
)



# Retrieve the current assessment attempt from MongoDB
def get_current_attempt():

    attempt_id = session.get("attempt_id")

    if not attempt_id:
        return None

    try:
        return attempts_collection.find_one({
            "_id": ObjectId(attempt_id)
        })
    except Exception:
        return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start")
def start_assessment():

    # Load questions from MongoDB
    questions = load_questions()

    # Generate assessment
    assessment = generate_assessment(
        questions,
        TEST_BLUEPRINT
    )

    # Create a new assessment attempt in MongoDB
    result = attempts_collection.insert_one({
        "assessment": assessment,
        "answers": {}
    })

    # Store only the small attempt ID in Flask session
    session.clear()
    session["attempt_id"] = str(result.inserted_id)

    print("DEBUG: New assessment started")
    print("DEBUG: Questions generated:", len(assessment))
    print("DEBUG: Attempt ID:", result.inserted_id)

    return redirect(url_for("question", number=0))


@app.route("/question/<int:number>", methods=["GET", "POST"])
def question(number):

    attempt = get_current_attempt()

    if not attempt:
        return redirect(url_for("home"))

    assessment = attempt["assessment"]
    answers = attempt["answers"]

    total = len(assessment)

    print("DEBUG: Questions retrieved from MongoDB:", total)

    if number < 0 or number >= total:
        return redirect(url_for("review"))

    current_question = assessment[number]
    question_id = current_question["id"]

    if request.method == "POST":

        selected_answer = request.form.get("answer")
        navigation = request.form.get("navigation", "next")

        # Save answer in MongoDB
        if selected_answer is not None:

            answer_index = int(selected_answer)

            if answer_index not in range(4):
                return redirect(url_for("question", number=number))

            attempts_collection.update_one(
                {"_id": attempt["_id"]},
                {
                    "$set": {
                        f"answers.{question_id}": answer_index
                    }
                }
            )

            answers[question_id] = answer_index

        elif navigation == "next":

            return render_template(
                "question.html",
                question=current_question,
                number=number,
                total=total,
                saved_answer=answers.get(question_id),
                error="Please select an answer before continuing."
            )

        # Move backwards
        if navigation == "previous":
            return redirect(
                url_for("question", number=number - 1)
            )

        # Move forwards. Intermissions sit between questions and are not
        # stored in the assessment, so question numbering and scoring stay intact.
        if number + 1 < total:
            completed = number + 1
            if completed in INTERMISSIONS:
                return redirect(url_for("intermission", after=completed))

            return redirect(
                url_for("question", number=number + 1)
            )

        return redirect(url_for("results"))

    saved_answer = answers.get(question_id)

    return render_template(
        "question.html",
        question=current_question,
        number=number,
        total=total,
        saved_answer=saved_answer,
        error=None
    )


@app.route("/intermission/<int:after>")
def intermission(after):
    attempt = get_current_attempt()

    if not attempt:
        return redirect(url_for("home"))

    if after not in INTERMISSIONS or after > len(attempt["assessment"]):
        return redirect(url_for("question", number=min(max(after, 0), len(attempt["assessment"]) - 1)))

    return render_template(
        "intermission.html",
        intermission=INTERMISSIONS[after],
        after=after,
    )


@app.route("/results")
def results():

    attempt = get_current_attempt()

    if not attempt:
        return redirect(url_for("home"))

    assessment = attempt["assessment"]
    answers = attempt["answers"]

    results_data = calculate_results(
        assessment,
        answers
    )

    return render_template(
        "results.html",
        results=results_data,
        assessment=assessment,
        answers=answers
    )


@app.route("/review")
def review():

    attempt = get_current_attempt()

    if not attempt:
        return redirect(url_for("home"))

    assessment = attempt["assessment"]
    answers = attempt["answers"]

    question_status = []

    for index, question in enumerate(assessment):

        question_status.append({
            "number": index,
            "answered": question["id"] in answers
        })

    unanswered = sum(
        1 for item in question_status
        if not item["answered"]
    )

    return render_template(
        "review.html",
        question_status=question_status,
        unanswered=unanswered,
        total=len(assessment)
    )


@app.route("/submit", methods=["POST"])
def submit_assessment():

    attempt = get_current_attempt()

    if not attempt:
        return redirect(url_for("home"))

    return redirect(url_for("results"))


if __name__ == "__main__":
    app.run(debug=True)
