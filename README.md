# FUTURE_CS_03: Enterprise API Security Risk Assessment

This repository contains an API security assessment project focused on analyzing a modern SaaS API. The project demonstrates the ability to identify critical API vulnerabilities such as Broken Object Level Authorization (BOLA), Excessive Data Exposure, and Authentication misconfigurations.

## Contents
- **`reports/`**: The final API Security Assessment Report, structured for enterprise consumption.
- **`api_requests/`**: Postman collections detailing the HTTP requests used to discover the vulnerabilities.
- **`analysis/`**: A custom Python script (`jwt_decoder.py`) designed to parse, decode, and security-check JSON Web Tokens.
- **`evidence/`**: Code snippets and response payloads demonstrating the vulnerabilities.
- **`methodology/`**: Explanation of the testing approach and OWASP alignment.
- **`screenshots/`**: Visual evidence of API interactions via Postman/Burp Suite.
- **`references/`**: Links to the OWASP API Security Project.

## Usage
To test a JWT using the custom analyzer:
```bash
python analysis/jwt_decoder.py "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJ1c2VyX2lkIjoxMDAxLCJyb2xlIjoiYWRtaW4ifQ."
```
