from config import BASE_URL
import requests
import pytest
@pytest.mark.parametrize("post_id", [1, 2])
def test_status(post_id):
    r = requests.get(f"{BASE_URL}/posts/{post_id}",timeout=10)
    assert r.status_code == 200
def test_has_id():
    r = requests.get(f"{BASE_URL}/posts/1",timeout=10)
    assert "id" in r.json()
def test_has_userid():
    r = requests.get(f"{BASE_URL}/posts/1",timeout=10)
    assert "userId" in r.json()
def test_not_found():
    r = requests.get(f"{BASE_URL}/posts/9999",timeout=10)
    assert r.status_code == 404