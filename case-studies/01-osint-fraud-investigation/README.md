# OSINT Fraud Infrastructure Investigation  
**Engagement Type:** Real-World OSINT & Fraud Analysis (Redacted)

## Executive Summary

This engagement involved a real-world OSINT-driven fraud investigation targeting a network of fraudulent marketplace domains designed to capture PIX payments from victims.

The investigation successfully:

- Identified active malicious domains
- Mapped infrastructure and DNS configuration
- Analyzed payment flow artifacts (JWT-based PIX resource)
- Preserved forensic evidence
- Generated actionable Indicators of Compromise (IOCs)
- Supported coordinated infrastructure takedown with appropriate authorities

All sensitive details have been redacted.

Overall Risk Rating: **HIGH**

---

## Scope

- Passive OSINT collection
- WHOIS / RDAP analysis
- DNS resolution and nameserver inspection
- HTTP flow inspection
- JWT token extraction and decoding
- Evidence preservation
- Infrastructure risk assessment

No intrusive actions or unauthorized access were performed.

---

## Key Technical Artifact

A JWT token was extracted from a PIX payment flow endpoint:

`pix.adyen.com/pixqrcodelocation/...`

Decoded payload contained:

- Transaction metadata
- Merchant identifiers
- Timestamp data
- Payment status
- CNPJ field reference

This artifact became the primary investigative pivot point.

---

## Infrastructure Observed

- Cloudflare reverse proxy masking origin
- Recently registered domains
- Registrar diversity (GoDaddy / UOL Host)
- Active WhatsApp contact channel
- Associated email address
- Payment endpoint redirection

---

## Outcome

- IOC compilation
- Escalation to payment provider
- Registrar preservation request
- Coordinated takedown

---

## Professional Skills Demonstrated

- Advanced OSINT methodology
- JWT forensic analysis
- Payment flow intelligence pivoting
- Infrastructure fingerprinting
- Chain-of-custody awareness
- Risk classification
- Technical reporting for escalation

---

⚠ This document is a redacted representation of a real investigation.