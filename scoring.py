
# scoring.py

DOMAIN_WEIGHTS = {
    "Film Knowledge": 0.10,
    "Directorial Literacy": 0.10,
    "Cinematography": 0.10,
    "Film Editing": 0.08,
    "Sound & Music": 0.06,
    "Screenwriting": 0.10,
    "Film History": 0.09,
    "World Cinema": 0.10,
    "Film Theory": 0.09,
    "Genres & Forms": 0.06,
    "Production & Industry": 0.06,
    "Cinema Connections": 0.06
}


def calculate_results(assessment, answers):

    total_questions = len(assessment)
    total_correct = 0

    domain_results = {}

    for question in assessment:

        dimension = question["dimension"]
        question_id = question["id"]
        correct_index = question["correct_answer"]

        # Create domain entry if it doesn't exist
        if dimension not in domain_results:
            domain_results[dimension] = {
                "correct": 0,
                "total": 0
            }

        domain_results[dimension]["total"] += 1

        # Check submitted answer
        submitted_answer = answers.get(question_id)

        if submitted_answer == correct_index:
            total_correct += 1
            domain_results[dimension]["correct"] += 1

    # Calculate domain percentages
    for dimension, result in domain_results.items():

        result["percentage"] = round(
            (result["correct"] / result["total"]) * 100,
            2
        )

    # Calculate weighted CKS only when all 12 dimensions
    # are represented in the assessment.
    complete_domains = all(
        dimension in domain_results
        for dimension in DOMAIN_WEIGHTS
    )

    if complete_domains:

        cks = sum(
            DOMAIN_WEIGHTS[dimension]
            * domain_results[dimension]["percentage"]
            for dimension in DOMAIN_WEIGHTS
        )

        cks = round(cks, 2)

    else:
        cks = None

    return {
        "total_correct": total_correct,
        "total_questions": total_questions,
        "overall_percentage": round(
            (total_correct / total_questions) * 100, 2
        ) if total_questions else 0,
        "domain_results": domain_results,
        "cks": cks
    }

