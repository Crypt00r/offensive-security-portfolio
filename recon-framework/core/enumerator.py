import dns.resolver

def enumerate_subdomains(domain, wordlist=None):
    found = []

    if not wordlist:
        wordlist = ["www", "mail", "dev", "test", "api"]

    for sub in wordlist:
        try:
            full_domain = f"{sub}.{domain}"
            dns.resolver.resolve(full_domain, 'A')
            found.append(full_domain)
        except:
            pass

    return found