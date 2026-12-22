import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    r = client.get('/api/health')
    assert r.status_code == 200
    assert r.json()['ok'] is True

def test_frontend_is_served():
    r = client.get('/')
    assert r.status_code == 200
    assert 'Test an inspection through FastAPI' in r.text

def test_sample_requires_evidence_acknowledgment():
    payload = client.get('/api/sample').json()
    r = client.post('/api/validate-inspection', json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data['can_finish'] is False
    assert data['recorded_conditions'] == 2
    assert len(data['missing_evidence']) == 1
    assert data['saved_to_server'] is False

def test_acknowledged_inspection_can_finish():
    payload = client.get('/api/sample').json()
    payload['items'][1]['missing_evidence_acknowledged'] = True
    d = client.post('/api/validate-inspection', json=payload).json()
    assert d['can_finish'] is True
    assert d['missing_evidence'] == []

def test_missing_condition_is_reported():
    payload = client.get('/api/sample').json()
    payload['items'][0]['condition'] = None
    d = client.post('/api/validate-inspection', json=payload).json()
    assert d['can_finish'] is False
    assert d['missing_conditions'][0]['room'] == 'Living Room'

def test_bad_input_returns_422():
    payload = client.get('/api/sample').json()
    payload['items'][0]['condition'] = 'Broken'
    assert client.post('/api/validate-inspection', json=payload).status_code == 422
    payload['items'] = []
    assert client.post('/api/validate-inspection', json=payload).status_code == 422
