# Simulated Attack Chain

Initial Access:
Compromised low-privilege domain credentials (lab scenario).

Phase 1 – Enumeration
- LDAP queries
- BloodHound collection
- Domain trust mapping

Phase 2 – Kerberoasting
- Identified service accounts with SPN
- Extracted TGS hash (lab)
- Offline cracking simulation

Phase 3 – Privilege Escalation
- Service account had delegated rights
- Escalation path to Domain Admin group

Phase 4 – Lateral Movement
- SMB enumeration
- Admin session discovery
- Privileged path mapping

Final Impact:
Domain dominance achievable under misconfiguration scenario.