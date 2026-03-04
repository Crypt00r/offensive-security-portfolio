import requests

def analyze_headers(target):
    try:
        response = requests.get(f"http://{target}", timeout=3)
        headers = response.headers
        return dict(headers)
    except:
        return {}