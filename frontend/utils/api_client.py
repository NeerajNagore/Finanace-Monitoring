import requests

BASE_URL = "http://127.0.0.1:8000/api"

def get(endpoint):
    try:
        res = requests.get(f"{BASE_URL}/{endpoint}", timeout=5)
        res.raise_for_status()
        return res.json()
    except Exception as e:
        return {"error": str(e)}

def post(endpoint, data):
    try:
        res = requests.post(f"{BASE_URL}/{endpoint}", json=data, timeout=5)
        res.raise_for_status()
        return res.json()
    except Exception as e:
        return {"error": str(e)}