
from pymongo import UpdateOne

from database import questions_collection
from question_loader import load_json_questions


def seed_database():
    # Load and validate the complete JSON question bank
    questions = load_json_questions()

    if not questions:
        print("No questions found. Import cancelled.")
        return

    # Prepare bulk operations
    operations = [
        UpdateOne(
            {"id": question["id"]},
            {"$set": question},
            upsert=True
        )
        for question in questions
    ]

    # Import everything in one bulk operation
    result = questions_collection.bulk_write(operations)

    print("\nBulk import completed successfully!")
    print(f"Total questions processed: {len(questions)}")
    print(f"New questions inserted: {result.upserted_count}")
    print(f"Existing questions modified: {result.modified_count}")


if __name__ == "__main__":
    seed_database()
