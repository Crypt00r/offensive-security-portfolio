# Detection & Defensive Considerations

The following detection mechanisms could mitigate the simulated attack chain:

- Monitor excessive Kerberos TGS requests
- Alert on abnormal SPN enumeration
- Enable advanced LDAP query logging
- Monitor service account logon anomalies
- Detect privilege escalation events in AD logs

Security improvements recommended:

- Enforce least privilege model
- Rotate service account credentials
- Implement tiered administrative model
- Deploy EDR monitoring for lateral movement indicators