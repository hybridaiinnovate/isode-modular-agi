import os
import pytest
from fastapi.testclient import TestClient
from control_api import _app

@pytest.fixture(autouse=True)
def set_token_env(monkeypatch):
    monkeypatch.setenv('CONTROL_API_TOKEN', 'test-token')
    monkeypatch.setenv('KILL_SWITCH_FILE', 'test-killfile')
    yield

client = TestClient(_app)

def test_status():
    r = client.get('/status')
    assert r.status_code == 200
    assert 'status' in r.json()

def test_shutdown_auth():
    r = client.post('/shutdown')
    assert r.status_code in (401, 500)

def test_shutdown_with_token():
    r = client.post('/shutdown', headers={'Authorization': 'Bearer test-token'})
    assert r.status_code == 200
    # confirm kill file created
    assert os.path.exists('test-killfile')
    os.remove('test-killfile')
