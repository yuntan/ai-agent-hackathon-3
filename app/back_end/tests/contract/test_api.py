import pytest
from app.back_end.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_analyze_endpoint(client):
    response = client.post('/analyze', json={
        'youtube_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
        'style': 'default'
    })
    assert response.status_code == 200
