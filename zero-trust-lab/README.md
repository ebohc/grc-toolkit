# Case Study: A Zero Trust Lab on a Live Domain

**Author:** Victor Eboh, Team Lead, Security Analyst (GRC)

This is real work on a live account, not a fictional company. On 20 December 2026 I built a small private app at **lab.eboh.ca**, put it behind a login that checks who you are on every visit, and set up DNS filtering that blocks malware and phishing domains. Everything runs on Cloudflare's free Zero Trust plan. The screenshots below come from the live setup.

Companies buy Zero Trust tools to replace the VPN. The idea: no app trusts a request because it came from the right network. Every request has to prove who sent it. This lab tests that idea end to end on something I own, so I can talk about it from evidence instead of a vendor slide.

## What I built

| Part | What it does |
|---|---|
| Private app | A Cloudflare Worker at lab.eboh.ca that shows who is signed in |
| Cloudflare Access | Stands in front of the app. Nobody reaches it without passing a login |
| Login method | One-time code sent by email. No passwords to steal or reuse |
| Access policy | Allows only named owners on the eboh.ca domain. Everyone else is blocked |
| DNS filtering | Cloudflare Gateway blocks every security risk category, such as malware, phishing, command and control, and cryptomining |

## Part 1: Protect a private app

### Close the back door first

A Worker gets a public `workers.dev` address by default. If that address stays on, anyone can skip the login by going straight to it. I switched off both the production and preview addresses before adding the login. The app is reachable only through lab.eboh.ca.

![Public workers.dev and preview URLs switched off](screenshots/01-worker-public-urls-off.png)

### Make the app refuse requests that skipped the login

The app checks for the header Cloudflare Access adds after a successful login (`Cf-Access-Authenticated-User-Email`). With no header, it answers `403 Blocked`. This is a second layer: if the login were ever removed by mistake, the app would fail closed instead of showing its content to everyone.

### The policy

One rule set: allow listed owners and addresses ending in @eboh.ca. Any other identity is denied by default. The login lasts 6 hours, then you sign in again.

![Access policy allowing named owners only](screenshots/02-access-policy.png)

![Access application protecting lab.eboh.ca](screenshots/03-access-application.png)

### One login method only

The only login method allowed is a one-time code sent by email. I turned on instant authentication so users skip a provider picker they don't need. Fewer options means fewer ways in.

![One-time PIN as the only login method](screenshots/04-login-method-one-time-pin.png)

### The result

Visiting lab.eboh.ca shows the Cloudflare Access login. After the emailed code, the app confirms who is signed in.

![Cloudflare Access login page](screenshots/05-login-page-email-code.png)

![Access granted to victor@eboh.ca](screenshots/06-access-granted.png)

### The log tells the real story

My first two logins were **blocked**, even though my address was in the policy. I added a rule allowing addresses ending in @eboh.ca, and the third login was allowed. I did not prove the root cause. The likely reasons are a delay before the new policy reached every Cloudflare location, or a mismatch in how the exact-address rule compared my email. I am recording it as unexplained rather than guessing.

The lesson for a company rollout: a "deny by default" control fails closed, which is what you want for security, but it locks real users out when a rule is slightly wrong. Test every new access policy with a real account before you announce it, and keep the access log open while you do.

![Access log: two blocked, then allowed](screenshots/07-access-log-blocked-then-allowed.png)

## Part 2: Block dangerous domains at DNS

Most malware and phishing needs a DNS lookup before it does anything. Blocking the lookup stops the connection before it starts, on every device that uses the resolver, with no software to install.

### The policy

One DNS policy: if the domain falls in any Cloudflare security risk category, block it.

![DNS policy blocking all security risks](screenshots/08-dns-policy-block-security-risks.png)

### The test

Cloudflare publishes test domains that are always classed as malware, phishing, and cryptomining. I asked my filtering resolver and a normal public resolver for the same names. The filtering resolver answered 0.0.0.0, which goes nowhere. The normal resolver returned real addresses. My own domain resolved the same on both, so the filter doesn't break normal traffic.

![DNS test: blocked on the filtering resolver, resolved on the baseline](screenshots/09-dns-filter-test-blocked-vs-baseline.png)

The raw output is in [dns-filter-test.txt](dns-filter-test.txt).

Gateway's log recorded each lookup with the policy that blocked it:

![Gateway DNS log: three test domains blocked by policy, eboh.ca allowed](screenshots/10-gateway-dns-log-blocks.png)

## What a reviewer would flag

I found these myself. They are written down so they are not forgotten.

1. **The app trusts a header.** The header check only works because Access sits in front of the app and the workers.dev address is off. A stronger app would validate the signed token Access sends (`Cf-Access-Jwt-Assertion`) against Cloudflare's public keys. For a production app holding real data, I would require that.
2. **Two denied logins with no confirmed cause.** Covered above. In a company, this becomes a support ticket and a change review, not a shrug.
3. **The DNS resolver is open to anyone with the address.** The secure DNS address is unique to my account but not tied to a user or device. Anyone who learns it gets my filtering and fills my logs. A company would add the Cloudflare One client on managed devices so every query is tied to a person.
4. **No device uses the filter yet.** The test proves the policy works. Coverage is zero until a router or device points at the resolver. A control that works but protects nothing is a finding in an audit.
5. **Logs lag, and the summary lags more.** The DNS blocks were missing from the Gateway log for several minutes after the test, even with logging on. When they arrived, the log table showed all seven lookups while the summary counters above it still read zero. During an incident, a responder who trusts the counters would think nothing was blocked. Know your log delay before you need it, and read the rows, not the totals.
6. **Login page shows an old name.** The Access login page still showed an earlier team name after I renamed the team. Cosmetic, but users trained to check the address bar would notice and might report it as phishing.

## Framework mapping

| Control | ISO 27001:2022 | NIST CSF 2.0 | NIST SP 800-207 | CIS Controls v8.1 | SOC 2 |
|---|---|---|---|---|---|
| Login required for every request | 8.5 Secure authentication | PR.AA-03 | Tenet 6: authentication enforced before access | 6.7 Centralize access control | CC6.1 |
| Allow named users, deny the rest | 5.15 Access control, 8.3 Information access restriction | PR.AA-05 | Tenet 4: access set by policy | 6.8 Role-based access control | CC6.1, CC6.3 |
| workers.dev address switched off | 8.20 Networks security | PR.PS-01 | Tenet 2: all communication secured | 4.1 Secure configuration process | CC6.6 |
| 6-hour session | 8.5 Secure authentication | PR.AA-03 | Tenet 3: access granted per session | No direct safeguard | CC6.1 |
| Access log of every decision | 8.15 Logging | DE.CM-03 | Tenet 7: collect data on access | 8.2 Collect audit logs | CC7.2 |
| DNS filtering of security risks | 8.23 Web filtering | PR.IR-01, DE.CM-01 | Tenet 5: monitor asset security | 9.2 Use DNS filtering services | CC6.8 |

## Results

| Measure | Result |
|---|---|
| Ways to reach the app without logging in | 0 (workers.dev off, app returns 403 without the Access header) |
| Login methods allowed | 1 (email code, no passwords) |
| Test domains blocked | 3 of 3 (malware, phishing, cryptomining), each logged with the blocking policy |
| Normal domains broken by the filter | 0 of 1 tested |
| Cost | $0 on the Cloudflare Zero Trust free plan |
| Time to build | One evening |

## Check it yourself

```bash
# The app sends you to a login instead of showing its content
curl -sI https://lab.eboh.ca | head -5

# Cloudflare's test domains resolve normally on a public resolver
curl -s -H 'accept: application/dns-json' \
  'https://cloudflare-dns.com/dns-query?name=malware.testcategory.com&type=A'
```

The filtering resolver address is withheld on purpose (see finding 3).
