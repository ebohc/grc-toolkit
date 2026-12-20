> Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit), a broader collection of GRC artifacts.

# Security Policy Library: Framework Mapping and Adoption Guide

A 28-document policy set, organized by domain and mapped to six frameworks. Use the mapping to see which policy answers which requirement before an auditor asks.

## Where these documents come from

The policy text is based on the free templates published by the Center for Internet Security (CIS) and the Multi-State Information Sharing and Analysis Center (MS-ISAC) in their [NIST Cybersecurity Framework Policy Template Guide](https://www.cisecurity.org/wp-content/uploads/2019/08/NIST-CSF-Policy-Template-Guide.pdf). Credit for the template text belongs to its authors, and their terms apply to it.

My work in this folder is the selection, the domain structure, the framework mapping, and the adoption guide below.

## Start here

- [Mapping matrix](./mappings/policy-framework-mapping.md)
- [Mapping matrix (Excel)](./mappings/policy-framework-mapping.xlsx)

Frameworks: NIST SP 800-53 Rev. 5, NIST CSF 2.0, ISO/IEC 27001:2022, CIS Controls v8, PCI DSS v4.0.1, and HIPAA.

## How to adopt a template set without failing the audit

Auditors test whether you follow your policy. A template that promises more than your team does will create findings you did not have before.

1. Pick the policies your scope needs. A 40-person SaaS company pursuing SOC 2 does not need all 28 on day one.
2. Replace every bracketed field. A leftover `[entity]` in an approved policy tells the auditor nobody read it.
3. Delete any commitment you do not meet today, or log it as a gap with an owner and a date.
4. Name one accountable owner per policy. Use a role, not a team.
5. Get approval from someone with authority over the people the policy binds, and keep the record.
6. Set the review date when you approve, and put it on the same calendar as your evidence collection.

## What is in each folder

| Folder | Documents |
|---|---|
| [core](./core) | Information Security Policy, Risk Assessment Policy, Information Security Risk Management Standard |
| [access-control](./access-control) | Access Control, Identification and Authentication, Account Management, Personnel Security |
| [incident-response](./incident-response) | Incident Response Policy, Cyber Incident Response Standard, Computer Security Threat Response |
| [endpoint-security](./endpoint-security) | Mobile Device Security, Media Protection, Remote Access, Sanitization and Secure Disposal |
| [operations](./operations) | Patch Management, Maintenance, Configuration Management, Secure SDLC, Planning |
| [training](./training) | Security Awareness and Training |
| [procurement](./procurement) | System and Services Acquisition, Physical and Environmental Protection |
| [encryption](./encryption) | Encryption Standard |
| [logging-monitoring](./logging-monitoring) | Security Logging Standard, System and Information Integrity |
| [auditing-compliance](./auditing-compliance) | Auditing and Accountability |
| [contingency-planning](./contingency-planning) | Contingency Planning |
| [acceptable-use](./acceptable-use) | Acceptable Use of IT Resources |

Two gaps to fill if you adopt this set: it has no information classification standard and no secure configuration standard. ISO 27001 A.5.12 and PCI DSS Req. 2.2 will both lead an auditor to ask for them.

---

Victor Eboh, Security Compliance Manager (GRC) | [LinkedIn](https://www.linkedin.com/in/evictorc/)
