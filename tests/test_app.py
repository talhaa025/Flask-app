import pytest
import app as portal

@pytest.fixture
def client(tmp_path):
    portal.app.config["DATA_FILE"] = str(tmp_path / "submissions.json")
    portal.app.config["TESTING"] = True
    return portal.app.test_client()

VALID = {
    "student_name": "Ali Khan",
    "registration_number": "SP23-BCS-020",
    "assignment_title": "Assignment 3",
    "submission_url": "https://github.com/ali/assignment3",
}

def test_valid_submission_saved(client):
    r = client.post("/submit", data=VALID)
    assert r.status_code == 201
    assert len(portal.load_submissions()) == 1

def test_missing_registration_number_rejected(client):
    data = dict(VALID, registration_number="")
    r = client.post("/submit", data=data)
    assert r.status_code == 400
    assert portal.load_submissions() == []

def test_invalid_url_rejected_and_not_saved(client):
    data = dict(VALID, submission_url="not-a-url")
    r = client.post("/submit", data=data)
    assert r.status_code == 400
    assert portal.load_submissions() == []
