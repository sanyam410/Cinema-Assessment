
from datetime import datetime

from database import questions_collection
from question_loader import load_json_questions


def seed_database():

    # Load and validate the new JSON question bank
    questions = load_json_questions()

    print(f"\nJSON questions loaded: {len(questions)}")

    # Read existing MongoDB questions
    old_questions = list(questions_collection.find())

    # Back up old questions before replacing them
    if old_questions:

        backup_name = (
            "questions_backup_"
            + datetime.now().strftime("%Y%m%d_%H%M%S")
        )

        backup_collection = (
            questions_collection.database[backup_name]
        )

        backup_collection.insert_many(old_questions)

        print(f"Backup created: {backup_name}")
        print(f"Old questions backed up: {len(old_questions)}")

    # Replace old questions with the new question bank
    questions_collection.delete_many({})

    result = questions_collection.insert_many(questions)

    print("\nNew questions inserted successfully!")
    print(f"Inserted: {len(result.inserted_ids)}")

    # Verify database contents
    total = questions_collection.count_documents({})

    print(f"\nMongoDB question count: {total}")

    print("\nQuestions by dimension:")

    dimensions = questions_collection.aggregate([
        {
            "$group": {
                "_id": "$dimension",
                "count": {"$sum": 1}
            }
        },
        {
            "$sort": {"_id": 1}
        }
    ])

    for dimension in dimensions:
        print(f"{dimension['_id']}: {dimension['count']}")

    if total == len(questions):
        print("\nSUCCESS: MongoDB matches the JSON question bank.")
    else:
        print("\nWARNING: Question count mismatch!")


if __name__ == "__main__":
    seed_database()
