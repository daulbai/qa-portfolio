"""API test examples against a public demo API (jsonplaceholder)."""
import urllib.request
import json

BASE = "https://jsonplaceholder.typicode.com"

def get(path):
    with urllib.request.urlopen(BASE + path, timeout=10) as r:
        return r.status, json.loads(r.read())

def test_post_exists():
    status, data = get("/posts/1")
    assert status == 200
    assert data["id"] == 1

def test_user_has_email():
    status, data = get("/users/1")
    assert status == 200
    assert "@" in data["email"]
