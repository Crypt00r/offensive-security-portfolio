# Full Investigation Report (Redacted)

## Executive Overview

A fraudulent infrastructure leveraging PIX payment redirection was identified targeting Brazilian marketplace users.

The threat actor created recently registered domains impersonating legitimate product sales platforms.

Payment flow redirected to a PIX QR endpoint containing a JWT artifact tied to a merchant account.

Risk Level: HIGH

---

## Infrastructure Mapping

- CDN: Cloudflare
- Registrars: GoDaddy / UOL Host
- Payment Endpoint: pix.adyen.com
- Communication Channel: WhatsApp
- Associated Email: redacted

---

## Technical Pivot – JWT

Decoded claims revealed:

- Merchant identifier
- Payment timestamp
- Transaction revision
- Status flag
- CNPJ field reference

This artifact created traceability leverage.

---

## Risk Assessment

Potential Impacts:

- Financial fraud
- Victim monetary loss
- Payment processor abuse
- Brand impersonation
- Regulatory exposure

---

## Escalation Actions

- IOC compilation
- Preservation documentation
- Structured report generation
- Payment processor notification
- Registrar escalation

---

## Conclusion

The investigation demonstrated the ability to:

- Identify active fraud infrastructure
- Extract meaningful artifacts
- Pivot from payment tokens
- Preserve actionable intelligence