import requests
def test_status():
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1",timeout=10)
    assert r.status_code == 200
def test_has_id():
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1",timeout=10)
    assert "id" in r.json()
def test_has_userid():
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1",timeout=10)
    assert "userId" in r.json()