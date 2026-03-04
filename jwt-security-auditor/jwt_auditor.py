import jwt
import sys
import base64
import json
import requests
from datetime import datetime

def decode_token(token):
    try:
        header = jwt.get_unverified_header(token)
        payload = jwt.decode(token, options={"verify_signature": False})
        return header, payload
    except Exception as e:
        print(f"[!] Failed to decode token: {e}")
        sys.exit(1)

def check_alg_none(header):
    if header.get("alg") == "none":
        print("[!] WARNING: Token uses 'none' algorithm (CRITICAL)")
    else:
        print(f"[+] Algorithm: {header.get('alg')}")

def check_exp(payload):
    if "exp" in payload:
        exp_time = datetime.utcfromtimestamp(payload["exp"])
        print(f"[+] Expiration: {exp_time}")
        if exp_time < datetime.utcnow():
            print("[!] Token is expired")
    else:
        print("[!] No expiration claim found")

def try_weak_secret(token, wordlist_path):
    print("[*] Testing weak secrets...")
    try:
        with open(wordlist_path, "r") as f:
            for secret in f:
                secret = secret.strip()
                try:
                    jwt.decode(token, secret, algorithms=["HS256"])
                    print(f"[!!!] Weak secret found: {secret}")
                    return
                except:
                    continue
        print("[+] No weak secret found in wordlist")
    except FileNotFoundError:
        print("[!] Wordlist file not found")

def main():
    if len(sys.argv) < 2:
        print("Usage: python jwt_auditor.py <JWT> [wordlist.txt]")
        sys.exit(1)

    token = sys.argv[1]
    header, payload = decode_token(token)

    print("\n=== HEADER ===")
    print(json.dumps(header, indent=4))

    print("\n=== PAYLOAD ===")
    print(json.dumps(payload, indent=4))

    check_alg_none(header)
    check_exp(payload)

    if len(sys.argv) == 3:
        try_weak_secret(token, sys.argv[2])

if __name__ == "__main__":
    main()