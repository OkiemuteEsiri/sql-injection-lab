# SQL Injection Assessment & Remediation Lab — Assessment Report

**Scope:** Synthetic local evidence only.
**Cases:** 4 | **Control checks:** 20
**Evidence SHA-256:** `6a71ddced6246fa8f2a7f42225608067ccafbebf4a3e7fed8f452d83dc3d231e`

## Status summary

| Status | Checks |
|---|---:|
| PASS | 10 |
| OPEN | 4 |
| REMEDIATED | 5 |
| REGRESSION | 1 |

## Active risk

| Severity | Active findings |
|---|---:|
| High | 4 |
| Medium | 1 |
| Low | 0 |

## Finding register

| ID | Component | Risk | Baseline | Retest | Status |
|---|---|---|---|---|---|
| CASE-001:SQL-01 | customer-search | High | FAIL | PASS | REMEDIATED |
| CASE-001:SQL-02 | customer-search | High | FAIL | PASS | REMEDIATED |
| CASE-001:SQL-03 | customer-search | High | FAIL | PASS | REMEDIATED |
| CASE-001:SQL-04 | customer-search | Medium | PASS | PASS | PASS |
| CASE-001:SQL-05 | customer-search | Medium | PASS | PASS | PASS |
| CASE-002:SQL-01 | report-export | High | FAIL | PASS | REMEDIATED |
| CASE-002:SQL-02 | report-export | High | FAIL | PASS | REMEDIATED |
| CASE-002:SQL-03 | report-export | High | FAIL | FAIL | OPEN |
| CASE-002:SQL-04 | report-export | Medium | PASS | PASS | PASS |
| CASE-002:SQL-05 | report-export | Medium | PASS | PASS | PASS |
| CASE-003:SQL-01 | order-history | High | PASS | PASS | PASS |
| CASE-003:SQL-02 | order-history | High | PASS | PASS | PASS |
| CASE-003:SQL-03 | order-history | High | PASS | PASS | PASS |
| CASE-003:SQL-04 | order-history | Medium | PASS | FAIL | REGRESSION |
| CASE-003:SQL-05 | order-history | Medium | PASS | PASS | PASS |
| CASE-004:SQL-01 | customer-search | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:SQL-02 | customer-search | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:SQL-03 | customer-search | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:SQL-04 | customer-search | Medium | PASS | NOT_PROVIDED | PASS |
| CASE-004:SQL-05 | customer-search | Medium | PASS | NOT_PROVIDED | PASS |

## Remediation and retesting

### CASE-001:SQL-01 — User-controlled value binding
- **Impact:** Unsafe query construction can compromise confidentiality, integrity and authorization.
- **Remediation:** Bind user-controlled values using the database library's parameterization mechanism.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `b87bbdc8fc7e0ffe34e966dbce31653c64a93151a8e93fce41fb0885a682878e`

### CASE-001:SQL-02 — Dynamic identifier controls
- **Impact:** Unrestricted identifiers can invalidate assumptions about approved query structure.
- **Remediation:** Use a fixed server-side mapping of approved identifiers and reject unknown choices.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `b87bbdc8fc7e0ffe34e966dbce31653c64a93151a8e93fce41fb0885a682878e`

### CASE-001:SQL-03 — Database privilege boundary
- **Impact:** Excessive database permissions amplify the impact of an application flaw.
- **Remediation:** Restrict the service identity to required tables and operations.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `b87bbdc8fc7e0ffe34e966dbce31653c64a93151a8e93fce41fb0885a682878e`

### CASE-002:SQL-01 — User-controlled value binding
- **Impact:** Unsafe query construction can compromise confidentiality, integrity and authorization.
- **Remediation:** Bind user-controlled values using the database library's parameterization mechanism.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `236b899193f0dabda0653aa542bd87ebf057a54b5a251ef7f2cc23b12dbca7d1`

### CASE-002:SQL-02 — Dynamic identifier controls
- **Impact:** Unrestricted identifiers can invalidate assumptions about approved query structure.
- **Remediation:** Use a fixed server-side mapping of approved identifiers and reject unknown choices.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `236b899193f0dabda0653aa542bd87ebf057a54b5a251ef7f2cc23b12dbca7d1`

### CASE-002:SQL-03 — Database privilege boundary
- **Impact:** Excessive database permissions amplify the impact of an application flaw.
- **Remediation:** Restrict the service identity to required tables and operations.
- **Status:** OPEN
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `236b899193f0dabda0653aa542bd87ebf057a54b5a251ef7f2cc23b12dbca7d1`

### CASE-003:SQL-04 — Error disclosure
- **Impact:** Detailed database errors may expose internal implementation information.
- **Remediation:** Return generic application errors and keep technical details in restricted logs.
- **Status:** REGRESSION
- **Baseline evidence digest:** `b87bbdc8fc7e0ffe34e966dbce31653c64a93151a8e93fce41fb0885a682878e`
- **Retest evidence digest:** `fe68abd2cd8618d4d56bed83c976bcdf9f8d3619e7024646910762b73182734e`

### CASE-004:SQL-01 — User-controlled value binding
- **Impact:** Unsafe query construction can compromise confidentiality, integrity and authorization.
- **Remediation:** Bind user-controlled values using the database library's parameterization mechanism.
- **Status:** OPEN
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `not supplied`

### CASE-004:SQL-02 — Dynamic identifier controls
- **Impact:** Unrestricted identifiers can invalidate assumptions about approved query structure.
- **Remediation:** Use a fixed server-side mapping of approved identifiers and reject unknown choices.
- **Status:** OPEN
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `not supplied`

### CASE-004:SQL-03 — Database privilege boundary
- **Impact:** Excessive database permissions amplify the impact of an application flaw.
- **Remediation:** Restrict the service identity to required tables and operations.
- **Status:** OPEN
- **Baseline evidence digest:** `5abb4854830337dfac501a9867257cfa2fe20a51dd9e0d47027150169f20673d`
- **Retest evidence digest:** `not supplied`

## Limitations

This is a deterministic assessment of provided synthetic observations, not proof of vulnerability in a real system. Severity labels are qualitative. A passing retest verifies the supplied evidence only.
