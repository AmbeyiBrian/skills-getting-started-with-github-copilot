from fastapi.testclient import TestClient
from src.app import app, activities

client = TestClient(app)


def test_signup_flow():
    # Ensure clean state
    activities["Chess Club"]["participants"] = []

    # Successful signup
    r = client.post('/activities/Chess Club/signup', params={'email': 'Student@mergington.edu'})
    assert r.status_code == 200
    assert 'signed up student@mergington.edu' in r.json()['message'].lower()

    # Duplicate signup
    r2 = client.post('/activities/Chess Club/signup', params={'email': 'student@mergington.edu'})
    assert r2.status_code == 400
    assert 'already signed up' in r2.json()['detail'].lower()

    # Invalid email
    r3 = client.post('/activities/Chess Club/signup', params={'email': '   '})
    assert r3.status_code == 400
    assert 'invalid email' in r3.json()['detail'].lower()
