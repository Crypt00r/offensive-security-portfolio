# Lab Architecture Overview

Environment Type: Controlled Lab

Components:

- 1 Domain Controller (Windows Server)
- 1 Domain-Joined Workstation
- 1 Low-Privilege User Account
- 2 Service Accounts with SPN configured

Network Model:

Workstation → Domain Controller
SMB, LDAP, Kerberos exposed internally

Security Misconfigurations Introduced (Lab Only):

- Weak service account password
- Excessive SPN exposure
- Delegated permissions misconfiguration

Purpose:

To simulate realistic internal attack path scenarios for security posture evaluation.