
import pandas as pd
import requests

from services.inbox_service import InboxService


class BatchService:

    REQUIRED_COLUMNS = {"id", "name", "message"}
    MAX_RECORDS = 20

    def __init__(self, inbox_service=None):

        self.inbox_service = (
            inbox_service
            if inbox_service is not None
            else InboxService()
        )

    def read_csv(self, file):

        data = pd.read_csv(
            file,
            dtype=str,
            keep_default_na=False
        )

        # Validate required columns
        missing_columns = (
            self.REQUIRED_COLUMNS - set(data.columns)
        )

        if missing_columns:
            raise ValueError(
                f"Missing columns: {missing_columns}"
            )

        if data.empty:
            raise ValueError("CSV file is empty.")

        if len(data) > self.MAX_RECORDS:
            raise ValueError(
                f"Maximum {self.MAX_RECORDS} records allowed."
            )

        data = data[["id", "name", "message"]].copy()

        # Remove unnecessary spaces
        for column in self.REQUIRED_COLUMNS:
            data[column] = data[column].str.strip()

        # Validate candidate IDs
        if data["id"].eq("").any():
            raise ValueError("Candidate ID cannot be empty.")

        if data["id"].duplicated().any():
            raise ValueError("Duplicate candidate IDs found.")

        return data

    def process_messages(self, data):

        results = []
        stop_reason = None

        for row in data.to_dict("records"):

            candidate = {
                "id": row["id"],
                "name": row["name"],
                "message": row["message"]
            }

            if stop_reason:
                results.append({
                    **candidate,
                    "status": "not_processed",
                    "error": stop_reason
                })
                continue

            try:

                result = self.inbox_service.analyze_message(
                    row["message"]
                )

                results.append({
                    **candidate,
                    **result
                })

            except requests.RequestException as error:

                status_code = (
                    error.response.status_code
                    if error.response is not None
                    else None
                )

                error_message = (
                    f"API request failed ({status_code})"
                    if status_code is not None
                    else "Network or timeout error"
                )

                results.append({
                    **candidate,
                    "status": "failed",
                    "error": error_message
                })

                if status_code in (401, 402, 403, 429):
                    stop_reason = error_message

            except ValueError as error:

                results.append({
                    **candidate,
                    "status": "failed",
                    "error": str(error)
                })

        return results

    def group_by_intent(self, results):

        data = pd.DataFrame(results)

        if data.empty:
            return {}

        successful = data[
            data["status"] == "pending_review"
        ]

        if successful.empty:
            return {}

        return (
            successful
            .groupby("intent")
            .size()
            .to_dict()
        )
