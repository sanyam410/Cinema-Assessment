
import random
import copy

from question_loader import load_questions


# Temporary blueprint for testing.
# We'll replace this with the full 120-question
# blueprint when our question bank is ready.

TEST_BLUEPRINT = {
     "Film Knowledge": 10,
    "Directorial Literacy": 10,
    "Cinematography": 10,
    "Film Editing": 10,
    "Sound & Music": 10,
    "Screenwriting": 10,
    "Film History": 10,
    "World Cinema": 10,
    "Film Theory": 10,
    "Genres & Forms": 10,
    "Production & Industry": 10,
    "Cinema Connections": 10
}


def generate_assessment(questions, blueprint):

    selected_questions = []

    for dimension, required_count in blueprint.items():

        # Find questions belonging to this dimension
        available_questions = [
            question for question in questions
            if question["dimension"] == dimension
        ]

        # Check whether enough questions exist
        if len(available_questions) < required_count:
            raise ValueError(
                f"Not enough questions in {dimension}. "
                f"Required: {required_count}, "
                f"Available: {len(available_questions)}"
            )

        # Randomly select questions
        selected = random.sample(
            available_questions,
            required_count
        )

        selected_questions.extend(selected)

    # Copy questions so the original bank remains unchanged
    selected_questions = copy.deepcopy(selected_questions)

    # Randomise question order
    random.shuffle(selected_questions)

    # Randomise answer options while preserving correct answers
    for question in selected_questions:

        options = question["options"]
        correct_index = question["correct_answer"]

        correct_option = options[correct_index]

        random.shuffle(options)

        question["correct_answer"] = options.index(correct_option)

    return selected_questions


if __name__ == "__main__":

    questions = load_questions()

    assessment = generate_assessment(
        questions,
        TEST_BLUEPRINT
    )

    print("\nAssessment generated successfully!")
    print(f"Total questions: {len(assessment)}")

    for number, question in enumerate(assessment, start=1):

        print(f"\nQuestion {number}: {question['question']}")

        for index, option in enumerate(question["options"]):
            print(f"  {index + 1}. {option}")

