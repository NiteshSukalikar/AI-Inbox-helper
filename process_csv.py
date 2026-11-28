
import json

from pathlib import Path

from services.batch_service import BatchService


BASE_DIR = Path(__file__).resolve().parent


def main():

    try:

        batch_service = BatchService()

        file_path = (
            BASE_DIR
            / "data"
            / "sample_candidates.csv"
        )

        # Read candidate CSV
        data = batch_service.read_csv(file_path)

        print(f"\nTotal candidates: {len(data)}")
        print("\nProcessing candidate messages...")

        # Process messages through AI
        results = batch_service.process_messages(data)

        # Group results
        grouped = batch_service.group_by_intent(results)

        # Display each candidate result
        print("\nCandidate Results:")

        print(json.dumps(
            results,
            indent=4,
            ensure_ascii=False
        ))

        print("\nGrouped by Intent:")

        print(json.dumps(
            grouped,
            indent=4
        ))

        # Calculate summary
        successful = sum(
            item["status"] == "pending_review"
            for item in results
        )

        failed = sum(
            item["status"] == "failed"
            for item in results
        )

        not_processed = sum(
            item["status"] == "not_processed"
            for item in results
        )

        print("\nProcessing Summary:")
        print("Total:", len(results))
        print("Pending review:", successful)
        print("Failed:", failed)
        print("Not processed:", not_processed)

    except (ValueError, OSError) as error:

        print("Processing failed:", error)


if __name__ == "__main__":

    main()
