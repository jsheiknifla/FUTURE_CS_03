# Methodology: API Security Assessment

This assessment focused on identifying vulnerabilities within the business logic and authorization layers of the API, aligned with the OWASP API Security Top 10 framework.

## Approach
1. **Reconnaissance & Mapping:** Used Postman to interact with the API endpoints, map the request/response structures, and understand the schema.
2. **Authentication Analysis:** Captured JSON Web Tokens (JWT) using Burp Suite. Used a custom Python decoder (`analysis/jwt_decoder.py`) to analyze the tokens for weak algorithms or sensitive exposed claims.
3. **Authorization Testing (BOLA/BFLA):** Tested endpoints by manipulating Object IDs (e.g., `/users/{id}`) using different authenticated sessions to check for Broken Object Level Authorization (BOLA). Attempted to access administrative endpoints using standard user tokens.
4. **Data Exposure:** Analyzed API responses to ensure only the necessary data points were returned to the client, identifying instances of Excessive Data Exposure.

*All testing was performed using a local mock testing environment and did not impact any production systems.*
