import socket
import ssl
import sys
import requests
import whois
from datetime import datetime

def resolve_dns(domain):
    try:
        ip = socket.gethostbyname(domain)
        print(f"[+] Resolved IP: {ip}")
        return ip
    except:
        print("[!] DNS resolution failed")
        return None

def detect_cdn(ip):
    cdn_indicators = ["cloudflare", "akamai", "fastly"]
    try:
        response = requests.get(f"https://{domain}", timeout=5)
        server = response.headers.get("Server", "").lower()
        for cdn in cdn_indicators:
            if cdn in server:
                print(f"[!] Possible CDN detected: {cdn}")
                return
        print("[+] No obvious CDN detected")
    except:
        print("[!] Failed to detect CDN")

def check_tls(domain):
    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
            s.connect((domain, 443))
            cert = s.getpeercert()
            print(f"[+] TLS Issuer: {cert['issuer']}")
            print(f"[+] TLS Valid Until: {cert['notAfter']}")
    except:
        print("[!] TLS inspection failed")

def whois_lookup(domain):
    try:
        w = whois.whois(domain)
        print(f"[+] Registrar: {w.registrar}")
        print(f"[+] Creation Date: {w.creation_date}")
        print(f"[+] Expiration Date: {w.expiration_date}")
    except:
        print("[!] WHOIS lookup failed")

def main():
    if len(sys.argv) != 2:
        print("Usage: python infra_analyzer.py <domain>")
        sys.exit(1)

    global domain
    domain = sys.argv[1]

    print(f"\n=== Infrastructure Analysis for {domain} ===\n")

    ip = resolve_dns(domain)
    whois_lookup(domain)
    check_tls(domain)
    detect_cdn(ip)

if __name__ == "__main__":
    main()