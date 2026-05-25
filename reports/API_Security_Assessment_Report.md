# Enterprise API Security Risk Assessment Report

## 1. Executive Summary
An API security risk assessment was conducted against the target environment (SaaS Demo API) to identify misconfigurations and authorization flaws. The goal was to validate the security posture against the OWASP API Security Top 10 framework.

The assessment uncovered **3 primary vulnerabilities**, including Broken Object Level Authorization (BOLA/IDOR) and Excessive Data Exposure. These flaws could allow authenticated users to access data belonging to other tenants within the SaaS environment.

## 2. API Architecture Overview
*   **Target:** `api.saas-demo.local/v1/`
*   **Authentication Mechanism:** JSON Web Tokens (JWT) via `Bearer` header.
*   **Data Format:** JSON
*   **Testing Scope:** Authenticated endpoints handling user profiles and billing data.

## 3. Endpoint Findings & Risk Severity

| Endpoint | Method | Finding | Severity | OWASP Mapping |
|---|---|---|---|---|
| `/users/{id}` | GET | Broken Object Level Authorization (BOLA) | High | API1:2023 |
| `/billing/invoices`| GET | Excessive Data Exposure | Medium | API3:2023 |
| `/admin/metrics` | GET | Broken Function Level Authorization | High | API5:2023 |

---

## 4. Detailed Findings

### FINDING 1: Broken Object Level Authorization (BOLA)
**Endpoint:** `GET /v1/users/{id}`
**Risk:** High
**OWASP API Mapping:** API1:2023 - Broken Object Level Authorization

**Description:**
The endpoint retrieves user profile information based on the `{id}` parameter in the URL. While the API requires a valid JWT for authentication, it fails to validate if the authenticated user has permission to access the specific `{id}` requested. 

**Impact:**
Any authenticated user can enumerate user IDs and read the profiles (including PII) of any other user in the database.

**Evidence:**
```http
GET /v1/users/10042 HTTP/1.1
Host: api.saas-demo.local
Authorization: Bearer [User_1001_JWT]

HTTP/1.1 200 OK
{
  "user_id": 10042,
  "name": "Jane Doe",
  "email": "jane.doe@othercompany.com",
  "role": "admin"
}
```

**Remediation:**
Implement robust authorization checks at the code level. Ensure that the `{id}` requested matches the identity encoded in the JWT, or that the requesting user has an "admin" role that permits cross-user data access.

---

### FINDING 2: Excessive Data Exposure
**Endpoint:** `GET /v1/billing/invoices`
**Risk:** Medium
**OWASP API Mapping:** API3:2023 - Broken Object Property Level Authorization

**Description:**
When a user requests their invoices, the API returns the complete database object for the invoice, including internal metadata and properties that the client UI filters out.

**Impact:**
Attackers observing the raw API response can view sensitive internal fields, such as `internal_margin_percentage` and `backend_processing_node`. 

**Evidence:**
```json
{
  "invoice_id": "INV-883",
  "amount": 500.00,
  "status": "Paid",
  "internal_margin_percentage": 25.5,
  "backend_processing_node": "node-billing-04"
}
```

**Remediation:**
Avoid relying on the client-side UI to filter sensitive data. Implement Data Transfer Objects (DTOs) or use specific serialization views to ensure the API only returns the exact properties necessary for the client.

## 5. Remediation Guidance
- **Zero Trust:** Never trust client-provided IDs for data retrieval without an accompanying server-side authorization check.
- **JWT Validation:** Ensure tokens cannot be bypassed and are cryptographically verified using strong algorithms.
- **Data Minimization:** Only send data to the client that is absolutely required for the current view.
