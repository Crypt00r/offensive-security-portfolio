# JWT Security Auditor

CLI tool designed to analyze JSON Web Tokens for common security misconfigurations.

## Features

- Decode header & payload
- Detect 'alg: none'
- Validate expiration claim
- Test weak secrets (HS256)
- Identify basic JWT misconfigurations

## Usage

python jwt_auditor.py <JWT>
python jwt_auditor.py <JWT> wordlist.txt

## Purpose

Built to demonstrate understanding of JWT attack surfaces including:

- Algorithm confusion
- Weak secret exploitation
- Expiration validation
- Signature verification weaknesses