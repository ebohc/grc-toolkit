# Case Study: Securing a Domain, Website, and Email in One Day

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

This is real work on a live domain, not a fictional company. On 20 December 2026 I registered **eboh.ca** and put my portfolio site and email on it. Every control below is running now, and you can check each one yourself with the commands at the end.

## The setup

| Part | Service |
|---|---|
| Domain and DNS | Cloudflare (registrar and DNS host) |
| Website | GitHub Pages, static HTML |
| Email | iCloud Mail on a custom domain |
| Analytics | Cloudflare Web Analytics, no cookies |

Small setup, same risks as a company domain: someone sends email as you, someone takes over the site, or someone gets a certificate for your name.

## The records

The full DNS zone. Every record has a job, and nothing is left over from testing. The warning icon on the CAA row is covered under findings.

![Cloudflare DNS records for eboh.ca](screenshots/01-cloudflare-dns-records.png)

## Threats and the control for each

| Threat | Control | Status |
|---|---|---|
| Someone sends email pretending to be victor@eboh.ca | SPF limited to iCloud, DKIM signing, DMARC set to reject | Live |
| Someone points eboh.ca at their own GitHub site if my repository is ever removed | Domain verified on my GitHub account | Live |
| A certificate authority issues a certificate for eboh.ca to someone else | CAA record naming the allowed authorities | Live, with a caveat below |
| Someone forges DNS answers for eboh.ca | DNSSEC signing | Live. DS record published at the .ca registry, answers validate |
| A third-party script on the site is compromised or a page is injected with content | Content Security Policy allowing only the site, Google Fonts, and Cloudflare analytics | Live |
| Traffic is read or changed in transit | HTTPS with a Let's Encrypt certificate, plain HTTP redirected | Live |
| I lose access to GitHub if the domain or iCloud fails | A second verified email on a different provider as backup | Live |
| The domain expires and someone else registers it | Auto-renew at the registrar | Owner action |

## Proof from outside

The dashboard shows what I configured. This shows what the internet sees. Every answer below came from a public resolver and passed DNSSEC validation.

![Live DNS checks with DNSSEC validation](screenshots/02-live-dns-checks.png)

GitHub confirms the domain and forces HTTPS:

![GitHub Pages DNS check successful and Enforce HTTPS on](screenshots/03-github-pages-dns-check-and-https.png)

## Judgment calls worth explaining

**Block all email before any email exists.** The first SPF record said no server may send as eboh.ca (`v=spf1 -all`), with DMARC on reject. A domain with no mail is a common target for spoofing because nothing defends it. When iCloud was added, the SPF record changed to allow only iCloud. DMARC stayed on reject from day one. Many companies start at `p=none` and stay there for years. Starting at reject was safe here because there was no existing mail to break.

**Relaxed alignment, strict policy.** DMARC alignment is set to relaxed (`adkim=r; aspf=r`). iCloud signs mail with eboh.ca, so aligned DKIM passes. Relaxed alignment avoids failing real mail over how the provider builds its sending address. The protection that matters, rejecting mail that fails, is unchanged. A test message sent out from victor@eboh.ca landed in the inbox, not spam.

**Turn down access you don't need.** Google Search Console offered to verify the domain by connecting to my Cloudflare account. That grants Google ongoing access to change DNS. I added one TXT record by hand instead. Same result, no standing access.

**Order the changes so the site never breaks.** The domain took a few hours to appear at the .ca registry. Pointing GitHub at eboh.ca before then would have redirected visitors to an address that didn't exist. The website was switched only after public DNS returned the right addresses. The cost of getting this wrong showed up anyway: my own Mac had cached the earlier "does not exist" answer and couldn't open the site for an hour. Recruiters never saw that, because they had never looked the domain up early.

**Cloudflare proxy off, on purpose.** Turning on Cloudflare's proxy adds caching and attack protection, but it blocks GitHub from issuing the site's certificate. For a static page with no login and no data, a working certificate from the host matters more than the proxy.

**Read sensitive values back from the source.** Apple's verification code contained letters that look like digits (O and 0, I and l). I zoomed into the screenshot, entered my best reading, then checked it against the text copied straight from iCloud. One wrong character fails verification silently.

## What a reviewer would flag

I found these myself. They are written down so they are not forgotten.

1. **CAA is wider than intended.** I set CAA to allow only Let's Encrypt. Cloudflare then added its own certificate partners (Google Trust Services, DigiCert, Sectigo, SSL.com) because its automatic certificates are switched on. The record still blocks every other authority, but it is not "Let's Encrypt only". To tighten it, switch off Cloudflare's automatic certificates, which are unused while the proxy is off.
2. **No DMARC reports yet.** The policy rejects spoofed mail, but nobody receives reports on what was rejected. Adding a report address (`rua=`) shows who is trying to send as the domain.
3. **No HTTP security headers.** GitHub Pages does not allow custom headers. The Content Security Policy is set inside the page instead, which works for scripts and styles but cannot block the site being framed by another site. Moving hosting behind Cloudflare would fix this.
4. **Two controls took most of a day to finish.** The .ca registry published the DNSSEC DS record and GitHub's DNS check passed several hours after setup. Until then, DNS answers were signed but not validated, and the site served HTTPS without forcing it. Both are now live. In a company change plan, list items that depend on a third party's timing separately so nobody marks the change complete early.

## Framework mapping

| Control | ISO 27001:2022 | NIST CSF 2.0 | CIS Controls v8.1 | SOC 2 |
|---|---|---|---|---|
| SPF, DKIM, DMARC on reject | 5.14 Information transfer | PR.DS-02 | 9.5 Implement DMARC | CC6.7 |
| HTTPS and DNSSEC | 8.24 Use of cryptography | PR.DS-02 | 3.10 Encrypt sensitive data in transit | CC6.7 |
| Verified domain, CAA | 8.20 Networks security, 8.21 Security of network services | PR.IR-01 | 4.1 Secure configuration process | CC6.6 |
| Content Security Policy | 8.26 Application security requirements | PR.PS-01 | 16.1 Secure application development process | CC8.1 |
| Least access for Google, backup email, auto-renew | 5.23 Information security for use of cloud services | GV.SC-07 | 15.1 Inventory of service providers | CC9.2 |

Mapping is my judgment of the closest control, not an official crosswalk.

## Check it yourself

```bash
dig +short eboh.ca A                          # four GitHub Pages addresses
dig +short eboh.ca MX                         # mx01 and mx02.mail.icloud.com
dig +short eboh.ca TXT                        # SPF: v=spf1 include:icloud.com ~all
dig +short _dmarc.eboh.ca TXT                 # v=DMARC1; p=reject; sp=reject; ...
dig +short sig1._domainkey.eboh.ca CNAME      # iCloud DKIM key
dig +short eboh.ca CAA                        # allowed certificate authorities
dig +short eboh.ca DNSKEY                     # DNSSEC signing keys
dig +short eboh.ca DS                         # DS record at the .ca registry
dig eboh.ca A | grep flags                    # look for 'ad': the answer validated
curl -sI http://eboh.ca | grep -i location    # redirects to https://eboh.ca/
curl -s https://eboh.ca | grep -o 'Content-Security-Policy'
```

No terminal? Use dns.google and type the same names.

## Results

| Measure | Result |
|---|---|
| Time from domain purchase to working site and email | Same day |
| Spoofed email policy | Reject, from the first hour |
| Test email from the new address | Delivered to inbox |
| DNS answers validated by DNSSEC | 6 of 6 record types checked |
| Plain HTTP requests | Redirected to HTTPS (301) |
| Third-party scripts on the site | One (privacy-first analytics), allowed by name |
| Cost | Domain registration only. Every other service used here is free or already paid for |

## Related

- [Data Classification and Loss Prevention](../data-classification-dlp): email as a data channel
- [AWS Continuous Compliance case study](../aws-continuous-compliance/case-study.md): the other live case study in this toolkit

---

*Part of the [GRC Toolkit](https://github.com/ebohc/grc-toolkit).*

Victor Eboh, Team Lead, Security Analyst (GRC) | [eboh.ca](https://eboh.ca)
