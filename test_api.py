import requests
import sys

def test_url(url):
    print(f"Testing {url}...")
    try:
        r = requests.get(url)
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
            print(f"Content: {r.text[:100]}...")
        else:
            print("Failed.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_url("http://127.0.0.1:8000/")
    test_url("http://127.0.0.1:8000/api/reports/verified/")
    test_url("http://127.0.0.1:8000/static/js/main.js")
