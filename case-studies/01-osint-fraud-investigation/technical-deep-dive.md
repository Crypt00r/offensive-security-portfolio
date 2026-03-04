# Technical Deep Dive

## 1. Domain Analysis

Primary fraudulent domain utilized Cloudflare nameservers, preventing direct origin IP visibility.

Actions performed:

- WHOIS analysis
- RDAP query
- DNS resolution
- Historical DNS pivot (where available)

Observed Pattern:
- Recently registered domains
- Use of CDN masking
- Payment redirection logic

---

## 2. Payment Flow & JWT Analysis

During payment simulation, a PIX QR resource endpoint returned a JWT token.

### Decoded Fields (Redacted)

- Calendar timestamps
- Merchant identifier (CNPJ field)
- Transaction ID
- Payment status
- Revision flag

This allowed:

- Traceability pivot to payment processor
- Log correlation potential
- Account identification possibility

---

## 3. Risk Interpretation

Scenario A – Legitimate payment provider usage:
- Traceable merchant account
- IP creation logs
- Transaction logs

Scenario B – Simulated/forged flow:
- Traceable hosting infrastructure
- TLS certificate pivot
- Header fingerprinting

Both scenarios presented investigative leverage.

---

## 4. Evidence Handling

- HTML mirroring
- SHA256 hashing
- Secure storage
- Documentation of collection timeline
- Preservation strategy

Chain-of-custody principles applied.