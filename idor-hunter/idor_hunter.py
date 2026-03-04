import requests
import sys

def test_idor(url_template, start_id, end_id, headers=None):
    print("[*] Starting IDOR test...")

    baseline_url = url_template.replace("FUZZ", str(start_id))
    baseline_response = requests.get(baseline_url, headers=headers)
    baseline_length = len(baseline_response.text)

    print(f"[+] Baseline length: {baseline_length}")

    for i in range(start_id + 1, end_id + 1):
        url = url_template.replace("FUZZ", str(i))
        response = requests.get(url, headers=headers)
        length = len(response.text)

        if length != baseline_length and response.status_code == 200:
            print(f"[!] Possible IDOR detected at ID {i}")
            print(f"    Length difference: {length}")

def main():
    if len(sys.argv) < 4:
        print("Usage: python idor_hunter.py <URL_with_FUZZ> <start_id> <end_id>")
        print("Example: python idor_hunter.py https://target/api/user/FUZZ 1 20")
        sys.exit(1)

    url_template = sys.argv[1]
    start_id = int(sys.argv[2])
    end_id = int(sys.argv[3])

    test_idor(url_template, start_id, end_id)

if __name__ == "__main__":
    main()