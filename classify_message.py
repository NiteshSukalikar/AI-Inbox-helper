
import json
import requests

from pydantic import ValidationError
from services.inbox_service import InboxService


def main():

    try:

        inbox_service = InboxService()

        message = input(
            "Enter candidate message: "
        ).strip()

        result = inbox_service.analyze_message(
            message
        )

        print("\nAI Analysis Result:")

        print(
            json.dumps(
                result,
                indent=4,
                ensure_ascii=False
            )
        )

    except ValidationError as error:

        print("\nAI response validation failed:")
        print(error)

    except requests.RequestException as error:

        print("\nAI API request failed:")
        print(error)

    except ValueError as error:

        print("\nApplication error:")
        print(error)

    except OSError as error:

        print("\nFile access error:")
        print(error)


if __name__ == "__main__":
    main()
