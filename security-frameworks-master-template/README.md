# Security Frameworks Master Template

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

A single reference workbook mapping 9 major security frameworks 
side by side, from two perspectives: the analyst who implements 
controls and the auditor who certifies them.

---

## Download

**[Security Frameworks Master Template (Excel)](./Security_Frameworks_Master_Template.xlsx)**

---

## Frameworks covered

| Framework | What it covers |
|-----------|---------------|
| SOC 2 Type II | Trust Service Criteria: Security, Availability, Confidentiality |
| ISO 27001:2022 | International ISMS standard and its Annex A controls |
| NIST CSF 2.0 | Govern, Identify, Protect, Detect, Respond, Recover |
| NIST SP 800-53 Rev 5 | Security and privacy controls for federal systems |
| NIST RMF | Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor |
| PCI DSS v4.0.1 | Payment card data security across 12 requirements |
| HIPAA Security Rule | Administrative, physical, and technical safeguards for ePHI. HHS has pushed its proposed overhaul to July 2027 at the earliest, so the current rule applies |
| CIS Controls v8.1 | 18 prioritised security controls across IG1/IG2/IG3 |
| ITGC | Access, change management, operations, and system development |

---

## What's in each framework tab

Every framework tab contains:

- **Requirement ID**: the official control reference
- **Control domain**: the area of security being addressed
- **Requirement**: plain-English description of what is required
- **Analyst: What to implement**: what to build, configure, and deploy
- **Analyst: Evidence to maintain**: what documentation to keep
- **Auditor: Evidence requested**: what an auditor will ask for
- **Auditor: What a PASS looks like**: the exact standard required to pass
- **Auditor: Common failures**: the most frequent reasons controls fail
- **Review frequency**: how often the control must be reviewed
- **RAG status**: Green / Amber / Red dropdown with conditional formatting

---

## Additional tabs

**Framework Map**: 30 control domains mapped across all 9 frameworks 
simultaneously. Shows where frameworks overlap so you can satisfy 
multiple requirements with a single control.

**Glossary**: 51 terms defined in plain English. Every acronym used 
in the workbook is explained here.

---

## Who this is for

- **GRC analysts** building or maturing a compliance program
- **Security analysts** implementing controls for the first time
- **Auditors** preparing testing procedures and evidence requests
- **Interns and junior staff** learning how frameworks relate to each other
- **Security managers** preparing for an upcoming audit

---

---

## Judgment calls

**Two views of every control.** The analyst needs to know what to build. The auditor needs to know what to ask for and what failure looks like. The same control fails for different reasons from each side, so the workbook shows both on one row.

**Build a control once, then map it.** The Framework Map shows 30 control domains across all nine frameworks. A single access review process can satisfy SOC 2, ISO 27001, PCI DSS, and HIPAA at once. Building it four times is the most common waste in a new compliance program.

**ITGC sits beside the frameworks.** It is not a standard you certify against, but every SOX audit tests it, and it overlaps heavily with SOC 2 access and change controls. Leaving it out would hide that overlap.

## What a reviewer would flag

1. **Crosswalks overstate equivalence.** Two frameworks can name the same domain and still ask for different things. PCI DSS sets exact frequencies, such as quarterly external scans by an approved vendor. SOC 2 lets you choose your own frequency. A mapped control can pass one and fail the other.
2. **HIPAA's required and addressable specifications are not split out.** Addressable does not mean optional. It means you document why an alternative is reasonable. The tab should mark which is which.
3. **Breadth over depth.** Nine frameworks in one workbook means a summary of each. Use it to plan and to find overlap, then work from the official text for the framework you are certifying against.

## Related resources

**[SOC 2 Audit Prep Toolkit](../soc2-audit-prep/)**  
Evidence tracker, gap assessment, control testing log, and audit checklist.

**[Vulnerability Management Program](../vulnerability-management-program/)**  
Register, SLAs, and a remediation decision tree.

**[AWS SOC 2 Evidence Collection](../aws-soc2-evidence-collection/)**  
How to use CloudTrail and Config to automatically collect audit evidence.

---

## Disclaimer

This template is built from real GRC practice and adapted for 
educational and portfolio use. Review and tailor to your 
organization's specific scope before operational use.


---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
