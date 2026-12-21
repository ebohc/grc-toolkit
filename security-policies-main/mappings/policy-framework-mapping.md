# Policy Framework Mapping Matrix

Maps every policy in this library to the framework requirements it supports.
Use this as a quick reference during audits, gap assessments, or control mapping exercises.

**Frameworks covered:**
- NIST SP 800-53 Rev 5
- NIST Cybersecurity Framework (CSF) 2.0
- ISO/IEC 27001:2022
- CIS Controls v8.1
- PCI DSS v4.0.1
- HIPAA (where applicable)

> For the full mapping with all control references, download the
> [Excel version](./policy-framework-mapping.xlsx).

---

## Governance and core security

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Information Security Policy | PL-1, PL-2, PM-1 | GV.PO, GV.RR | Cl. 5.1, 5.2, 5.3, A.5.1 | n/a | 12.1 | 164.308(a)(1) |
| Risk Assessment Policy | RA-1, RA-2, RA-3, RA-5 | GV.RM, ID.RA | Cl. 6.1.2, 8.2 | n/a | 12.3.1 | 164.308(a)(1)(ii)(A) |
| Information Security Risk Management Standard | RA-1, RA-3, PM-9, PM-28 | GV.RM, ID.RA, ID.IM | Cl. 6.1, 8.2, 8.3 | n/a | 12.3 | 164.308(a)(1) |

---

## Identity and access management

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Access Control Policy | AC-1, AC-2, AC-3, AC-6, AC-17 | PR.AA | A.5.15, A.5.18, A.8.2, A.8.3 | CIS 5, 6 | 7.1, 7.2, 8.2, 8.3 | 164.308(a)(4), 164.312(a)(1) |
| Identification and Authentication Policy | IA-1, IA-2, IA-3, IA-5, IA-8 | PR.AA | A.5.16, A.5.17, A.8.5 | CIS 5, 6 | 8.2, 8.3, 8.4, 8.5 | 164.312(d) |
| Account Management Access Control Standard | AC-2, AC-3, AC-5, AC-6, IA-4 | PR.AA | A.5.16, A.5.18, A.8.2 | CIS 5, 6 | 7.2, 8.2, 8.6 | 164.308(a)(4) |
| Personnel Security Policy | PS-1, PS-2, PS-3, PS-4, PS-5 | GV.RR | A.6.1, A.6.2, A.6.4, A.6.5 | CIS 6 | 12.7.1 | 164.308(a)(3) |

---

## Incident response and threat handling

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Incident Response Policy | IR-1, IR-2, IR-4, IR-5, IR-6 | RS.MA, RS.AN, RC.RP | A.5.24, A.5.25, A.5.26 | CIS 17 | 12.10, 12.10.1 | 164.308(a)(6) |
| Cyber Incident Response Standard | IR-4, IR-5, IR-6, IR-7, IR-8 | RS.MA, RS.AN, RS.CO, RC.RP | A.5.24, A.5.25, A.5.26, A.5.27, A.5.28 | CIS 17 | 12.10.2, 12.10.3, 12.10.6 | 164.308(a)(6)(ii) |
| Computer Security Threat Response Policy | IR-4, IR-6, SI-3, SI-4 | DE.CM, RS.MA | A.5.25, A.5.26, A.6.8 | CIS 13, 17 | 12.10.5 | 164.308(a)(6) |

---

## Endpoint and device security

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Mobile Device Security | AC-17, AC-19, AC-20, MP-5, SC-28 | PR.AA, PR.DS | A.6.7, A.7.9, A.8.1 | CIS 4, 13 | 1.5.1 | 164.310(d) |
| Media Protection Policy | MP-1, MP-2, MP-3, MP-4, MP-6, MP-7 | PR.DS | A.7.10, A.7.14 | CIS 3 | 9.4 | 164.310(d)(1) |
| Remote Access Standard | AC-17, IA-2, IA-3, SC-8 | PR.AA | A.6.7, A.8.5, A.8.20 | CIS 4, 12 | 8.2.7, 8.4.3 | 164.312(a)(2)(ii) |
| Sanitization and Secure Disposal Standard | MP-6, SI-12 | PR.DS | A.7.14, A.8.10 | CIS 3 | 9.4.6, 9.4.7 | 164.310(d)(2)(i) |

---

## Operations and hardening

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Patch Management Standard | SI-2, SI-3, CM-7 | PR.PS, ID.RA | A.8.8 | CIS 7 | 6.3.3 | 164.308(a)(5)(ii)(B) |
| Maintenance Policy | MA-1, MA-2, MA-3, MA-4, MA-5 | PR.PS | A.7.13 | CIS 4 | n/a | 164.310(a)(2)(iv) |
| Configuration Management Policy | CM-1, CM-2, CM-3, CM-6, CM-7 | PR.PS, ID.AM | A.8.9, A.8.32 | CIS 4 | 2.2, 6.5.1 | 164.312(a)(2)(ii) |
| Secure SDLC Standard | SA-3, SA-8, SA-11, SA-15, SA-17 | PR.PS | A.8.25, A.8.26, A.8.27, A.8.28, A.8.29 | CIS 16 | 6.2, 6.3, 6.4, 6.5 | 164.308(a)(1) |
| Planning Policy | PL-1, PL-2, PL-4, PL-8 | GV.OC, GV.RM | Cl. 6.1, 6.2 | n/a | 12.1 | 164.308(a)(1) |

---

## Awareness and training

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Security Awareness and Training Policy | AT-1, AT-2, AT-3, AT-4 | PR.AT | Cl. 7.2, 7.3, A.6.3 | CIS 14 | 12.6, 12.6.1, 12.6.2 | 164.308(a)(5) |

---

## Procurement and physical controls

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| System and Services Acquisition Policy | SA-1, SA-2, SA-3, SA-4, SA-9 | GV.SC | A.5.19, A.5.20, A.5.21, A.8.30 | CIS 15 | 6.2, 12.8 | 164.308(b) |
| Physical and Environmental Protection Policy | PE-1, PE-2, PE-3, PE-6, PE-12, PE-13 | PR.AA, PR.IR | A.7.1, A.7.2, A.7.3, A.7.4, A.7.5 | n/a | 9.1, 9.2, 9.3 | 164.310(a)(1) |

---

## Data protection

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Encryption Standard | SC-8, SC-12, SC-13, SC-28 | PR.DS | A.8.24 | CIS 3 | 3.5, 3.6, 3.7, 4.2.1 | 164.312(a)(2)(iv), 164.312(e)(2)(ii) |

---

## Monitoring and integrity

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Security Logging Standard | AU-1, AU-2, AU-3, AU-6, AU-9, AU-12 | DE.CM, DE.AE | A.8.15, A.8.16, A.8.17 | CIS 8 | 10.2, 10.3, 10.5, 10.7 | 164.312(b) |
| System and Information Integrity Policy | SI-1, SI-2, SI-3, SI-4, SI-7, SI-10 | DE.CM, PR.DS | A.8.7, A.8.8, A.8.16 | CIS 7, 10 | 6.3.3, 11.5 | 164.312(c)(1) |

---

## Auditing and oversight

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Auditing and Accountability Policy | AU-1, AU-2, AU-6, AU-11, AU-12 | DE.AE, PR.PS | A.5.28, A.8.15, A.8.34 | CIS 8 | 10.1, 10.2, 10.4, 10.5 | 164.308(a)(1)(ii)(D), 164.312(b) |

---

## Resilience and recovery

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Contingency Planning Policy | CP-1, CP-2, CP-3, CP-4, CP-6, CP-9, CP-10 | RC.RP, RC.CO | A.5.29, A.5.30, A.8.13, A.8.14 | CIS 11 | 12.10.1 | 164.308(a)(7) |

---

## Acceptable use

| Policy / Standard | NIST 800-53 | NIST CSF | ISO 27001 | CIS v8.1 | PCI DSS | HIPAA |
|---|---|---|---|---|---|---|
| Acceptable Use of IT Resources Policy | PL-4, AC-8, PS-6 | GV.PO, PR.AT | A.5.10 | CIS 14 | 12.2.1 | 164.308(a)(3)(ii)(A) |

---

## Framework reference key

| Framework | Description |
|---|---|
| NIST SP 800-53 Rev 5 | Security and privacy controls for federal information systems. Control families: AC, AT, AU, CA, CM, CP, IA, IR, MA, MP, PE, PL, PM, PS, PT, RA, SA, SC, SI, SR |
| NIST CSF 2.0 | Six functions: GV=Govern, ID=Identify, PR=Protect, DE=Detect, RS=Respond, RC=Recover |
| ISO/IEC 27001:2022 | International ISMS standard. "Cl." marks a management clause, "A." marks an Annex A control |
| CIS Controls v8.1 | 18 prioritised security controls across three implementation groups (IG1, IG2, IG3) |
| PCI DSS v4.0.1 | Payment Card Industry standard. Applies to any system that stores, processes, or transmits cardholder data |
| HIPAA | Health Insurance Portability and Accountability Act. 164.3xx references the Security Rule safeguards |

---

*Last updated: December 2026. ISO references use the 2022 Annex A numbering.*
*For the full control-level mapping download the [Excel version](./policy-framework-mapping.xlsx).*
