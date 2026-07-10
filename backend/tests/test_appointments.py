"""Backend tests for Core Sure Business Services - Appointments API"""
import os
import pytest
import requests

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL')
if not BASE_URL:
    # Fallback to frontend .env
    from pathlib import Path
    env_path = Path('/app/frontend/.env')
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            if line.startswith('REACT_APP_BACKEND_URL='):
                BASE_URL = line.split('=', 1)[1].strip()
                break
BASE_URL = BASE_URL.rstrip('/')
API = f"{BASE_URL}/api"


@pytest.fixture
def api_client():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


# --- Health check ---
def test_api_root(api_client):
    r = api_client.get(f"{API}/", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert "message" in data


# --- Appointment creation ---
class TestAppointments:
    def test_create_appointment_success(self, api_client):
        payload = {
            "name": "TEST_Jane Smith",
            "email": "test_jane@example.com",
            "phone": "+15551234567",
            "company": "TEST_Acme Inc",
            "service": "Bookkeeping",
            "preferred_date": "2026-02-15",
            "preferred_time": "10:30",
            "message": "Please contact me about weekly plan.",
        }
        r = api_client.post(f"{API}/appointments", json=payload, timeout=15)
        assert r.status_code == 200, f"Expected 200, got {r.status_code}: {r.text}"
        data = r.json()
        assert "id" in data and isinstance(data["id"], str) and len(data["id"]) > 0
        assert data["name"] == payload["name"]
        assert data["email"] == payload["email"]
        assert data["service"] == payload["service"]
        assert data["preferred_date"] == payload["preferred_date"]
        assert data["preferred_time"] == payload["preferred_time"]
        assert "created_at" in data
        # store id for GET verification
        pytest.created_id = data["id"]
        pytest.created_email = data["email"]

    def test_create_appointment_without_optional_fields(self, api_client):
        payload = {
            "name": "TEST_John Doe",
            "email": "test_john@example.com",
            "phone": "5559998888",
            "service": "Accounts Payable",
            "preferred_date": "2026-03-01",
            "preferred_time": "14:00",
        }
        r = api_client.post(f"{API}/appointments", json=payload, timeout=15)
        assert r.status_code == 200, r.text
        data = r.json()
        assert data["company"] is None
        assert data["message"] is None
        assert "id" in data

    def test_create_appointment_invalid_email_returns_422(self, api_client):
        payload = {
            "name": "TEST_Bad Email",
            "email": "not-an-email",
            "phone": "5551234567",
            "service": "Bookkeeping",
            "preferred_date": "2026-02-15",
            "preferred_time": "10:00",
        }
        r = api_client.post(f"{API}/appointments", json=payload, timeout=15)
        assert r.status_code == 422, f"Expected 422 for invalid email, got {r.status_code}"

    def test_create_appointment_missing_required(self, api_client):
        payload = {"name": "TEST_only", "email": "x@y.com"}
        r = api_client.post(f"{API}/appointments", json=payload, timeout=15)
        assert r.status_code == 422

    def test_get_appointments_list_and_persistence(self, api_client):
        r = api_client.get(f"{API}/appointments", timeout=15)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        # created appointment should exist
        created_id = getattr(pytest, "created_id", None)
        if created_id:
            match = [a for a in data if a.get("id") == created_id]
            assert len(match) == 1, f"Created appointment not found in list"
            assert match[0]["email"] == pytest.created_email
        # ensure no _id leaks
        for item in data:
            assert "_id" not in item
