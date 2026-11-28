
import pytest

from io import StringIO
from services.batch_service import BatchService


class FakeInboxService:

    def analyze_message(self, message):

        if not message.strip():
            raise ValueError("Message cannot be empty.")

        return {
            "message": message,
            "intent": "application_status",
            "reply": "Thank you for following up.",
            "status": "pending_review",
            "model": "fake-test-model",
            "provider": "local-test",
            "usage": {"cost": 0}
        }


def test_read_valid_csv():

    service = BatchService(FakeInboxService())

    csv = StringIO(
        "id,name,message\n"
        "1,John,Any update?\n"
    )

    data = service.read_csv(csv)

    assert len(data) == 1


def test_missing_columns():

    service = BatchService(FakeInboxService())

    csv = StringIO(
        "id,name\n"
        "1,John\n"
    )

    with pytest.raises(ValueError):

        service.read_csv(csv)


def test_duplicate_candidate_ids():

    service = BatchService(FakeInboxService())

    csv = StringIO(
        "id,name,message\n"
        "1,John,Any update?\n"
        "1,Sarah,Can we reschedule?\n"
    )

    with pytest.raises(ValueError):

        service.read_csv(csv)


def test_batch_processing():

    service = BatchService(FakeInboxService())

    csv = StringIO(
        "id,name,message\n"
        "1,John,Any update?\n"
        "2,Sarah,Any news?\n"
    )

    data = service.read_csv(csv)
    results = service.process_messages(data)

    assert len(results) == 2

    assert results[0]["status"] == "pending_review"
    assert results[1]["status"] == "pending_review"


def test_failure_isolation():

    service = BatchService(FakeInboxService())

    csv = StringIO(
        "id,name,message\n"
        "1,John,Any update?\n"
        "2,Sarah,\n"
        "3,David,Any news?\n"
    )

    data = service.read_csv(csv)
    results = service.process_messages(data)

    assert results[0]["status"] == "pending_review"
    assert results[1]["status"] == "failed"
    assert results[2]["status"] == "pending_review"


def test_group_by_intent():

    service = BatchService(FakeInboxService())

    results = [
        {
            "intent": "application_status",
            "status": "pending_review"
        },
        {
            "intent": "application_status",
            "status": "pending_review"
        },
        {
            "intent": "salary_enquiry",
            "status": "pending_review"
        },
        {
            "status": "failed"
        }
    ]

    grouped = service.group_by_intent(results)

    assert grouped["application_status"] == 2
    assert grouped["salary_enquiry"] == 1
