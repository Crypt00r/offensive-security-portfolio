 # IDOR Hunter

Lightweight automation tool designed to assist in identifying potential IDOR (Insecure Direct Object Reference) vulnerabilities.

## Features

- Iterative ID fuzzing
- Response length comparison
- Basic anomaly detection

## Usage

python idor_hunter.py https://target/api/user/FUZZ 1 50

## Purpose

Built to simulate realistic manual testing methodology used during authorization assessments.

This tool does not exploit systems — it assists in identifying inconsistencies in access control logic.