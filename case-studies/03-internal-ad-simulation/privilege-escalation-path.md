# Privilege Escalation Path

User → Service Account → Delegated Rights → Domain Admin

Misconfigurations:

- Excessive SPN exposure
- Weak service account password
- Delegated control abuse

Risk: High

Mitigation:

- Enforce strong password policy
- Remove unnecessary SPNs
- Monitor Kerberos ticket anomalies