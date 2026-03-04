import argparse
from core.scanner import scan_ports
from core.enumerator import enumerate_subdomains
from core.analyzer import analyze_headers

def main():
    parser = argparse.ArgumentParser(description="Recon Framework - Offensive Security Portfolio")
    parser.add_argument("target", help="Target domain or IP")
    args = parser.parse_args()

    target = args.target

    print(f"\n[+] Scanning ports on {target}")
    ports = scan_ports(target)
    print(f"Open Ports: {ports}")

    print(f"\n[+] Enumerating subdomains")
    subs = enumerate_subdomains(target)
    print(f"Subdomains found: {subs}")

    print(f"\n[+] Analyzing HTTP headers")
    headers = analyze_headers(target)
    for key, value in headers.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()