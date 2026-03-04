import json
import sys

def analyze_bloodhound(json_file):
    try:
        with open(json_file, "r") as f:
            data = json.load(f)
    except:
        print("[!] Failed to load JSON file")
        sys.exit(1)

    print("[*] Analyzing BloodHound export...\n")

    nodes = data.get("nodes", [])
    edges = data.get("edges", [])

    domain_admins = []
    high_value_accounts = []

    for node in nodes:
        if "Domain Admins" in node.get("name", ""):
            domain_admins.append(node.get("name"))
        if node.get("type") == "User":
            if "admin" in node.get("name", "").lower():
                high_value_accounts.append(node.get("name"))

    print(f"[+] Domain Admin Groups Found: {len(domain_admins)}")
    for da in domain_admins:
        print(f"    - {da}")

    print(f"\n[+] High Value Accounts Identified: {len(high_value_accounts)}")
    for acc in high_value_accounts:
        print(f"    - {acc}")

    print("\n[*] Analysis complete.")

def main():
    if len(sys.argv) != 2:
        print("Usage: python ad_mapper.py bloodhound_export.json")
        sys.exit(1)

    analyze_bloodhound(sys.argv[1])

if __name__ == "__main__":
    main()