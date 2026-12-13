<p align="center">
  <img src="profile-assets/banner.gif" width="100%" alt="Jils Roy — systems, networks and security. Cyber Forensics graduate. Original animated server and network illustration." />
</p>
<p align="center">
  <img src="profile-assets/typing.gif" width="100%" alt="Learning Windows Server and Active Directory, building Linux and network support labs, and exploring SOC and defensive AI automation." />
</p>
<p align="center">
  <a href="#featured-projects">Projects</a> ·
  <a href="#technical-focus">Technology stack</a> ·
  <a href="#github-activity">GitHub activity</a> ·
  <a href="https://www.linkedin.com/in/jilsroy">LinkedIn</a>
</p>

## About me — operations terminal

```text
jils@lab:~$ whoami
  Cyber Forensics graduate • SMEClabs technical intern (3 months)

jils@lab:~$ focus
  Windows Server / Active Directory / Linux / Networking / SOC

jils@lab:~$ mission
  Learn by building, troubleshoot with evidence, automate responsibly.

jils@lab:~$ availability
  Open to entry-level IT infrastructure & security roles in Kerala.
```

I am building my career in IT infrastructure and security, with a **B.Sc. in Cyber Forensics Science** and three months of technical internship experience at SMEClabs, Kochi. I enjoy troubleshooting servers, networks and security events in hands-on lab environments.

<p align="center"><img src="profile-assets/divider.gif" width="100%" alt="" /></p>

## Featured projects

<p align="center">
  <a href="https://github.com/Host455/it-infrastructure-labs"><img src="profile-assets/project-infrastructure.png" width="380" alt="IT Infrastructure Labs: Windows, AD, Linux and networking; 29 tests passed." /></a>
  <a href="https://github.com/Host455/linux-health-audit"><img src="profile-assets/project-linux-health.png" width="380" alt="Linux Health Audit: resource monitoring; 12 tests passed." /></a>
</p>
<p align="center">
  <a href="https://github.com/Host455/auth-log-triage"><img src="profile-assets/project-auth-triage.png" width="380" alt="Authentication Log Triage: SOC and log analysis; 16 tests passed." /></a>
  <a href="https://github.com/Host455/CTF-generator"><img src="profile-assets/project-ctf.png" width="380" alt="CTF Generator educational fork, with upstream attribution; 3 tests passed." /></a>
</p>

### [IT Infrastructure & Security Operations Labs](https://github.com/Host455/it-infrastructure-labs)

My public lab portfolio organizes training and academic work into reproducible case studies with safe sample data and tested defensive Python utilities.

| Case study | Skills demonstrated |
| --- | --- |
| [Windows Server & Active Directory](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/windows-ad-lab.md) | AD DS, users/groups, GPO, DNS, domain join troubleshooting |
| [AD account lifecycle review](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/ad-account-audit.md) | Account activity and expiration review, normalized synthetic data, read-only Python reporting |
| [Linux journal integrity investigation](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/linux-journal-triage.md) | Recorded lab observation, log triage, evidence handling, Python reporting |
| [Network support runbook](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/network-support.md) | TCP/IP, DNS, DHCP, Wireshark, connectivity troubleshooting |
| [DHCP scope and lease health check](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/dhcp-scope-audit.md) | IPv4 pool capacity, lease expiry, address conflict review, reservations and exclusions |
| [Switch port and VLAN drift audit](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/switch-port-audit.md) | Access/trunk configuration and VLAN baseline comparison |
| [HTTP liveness and readiness troubleshooting](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/service-health-lab.md) | Local HTTP service probes, simulated dependency recovery, exit codes and Docker healthcheck concepts |
| [Service desk incident triage & first-response SLA](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/service-desk-triage.md) | Impact and urgency, response deadlines, ticket lifecycle and escalation reasoning |
| [TLS certificate trust, identity & renewal triage](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/tls-certificate-audit.md) | OpenSSL path and server-purpose verification, SAN/DNS mismatch, renewal and expiry |
| [SQLite backup and restore validation](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/sqlite-restore-drill.md) | WAL-aware snapshots, isolated restores, database integrity and recovery checkpoint checks |
| [SMB share and NTFS access review](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/smb-access-review.md) | Effective read/write decisions, group grants and least-privilege troubleshooting |
| [Splunk SIEM & HIDS](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/soc-hids-lab.md) | SPL, suspicious login triage, SHA-256 file integrity verification |

**Validation:** All 29 companion-utility tests passed on 6 December 2026 (13 earlier tests + 16 AD-review tests). On 7 December 2026, all 49 tests passed, including 20 new DHCP scope and lease tests on fictional data. On 8 December 2026, all 74 tests passed, including 25 switch-port and VLAN review tests. On 9 December 2026, all 95 tests passed (21 new service-health tests); live loopback HTTP demonstrated readiness recovery without a server restart. The optional Docker exercise was documented but not run in that validation environment. On 10 December 2026, all 119 tests passed (24 new service-desk triage tests); the offline response-queue simulator was validated with fictional tickets and is not a claim of commercial ITSM experience. On 11 December 2026, all 150 tests passed (31 new TLS certificate tests); seven offline OpenSSL scenarios were verified with fictional public certificates at fixed times. No keys or live endpoint data were used in the published lab. The infrastructure project card records the 6 December validation snapshot. The runbooks distinguish recorded observations from reference procedures and synthetic examples. Documentation and demo code were prepared with AI assistance; the original academic application stays private.

### [Linux Health Audit](https://github.com/Host455/linux-health-audit)

Read-only Linux resource health checks and configurable thresholds for normalized load, memory availability and filesystem utilization. The tool supports synthetic JSON snapshots and local Linux collection and produces structured remediation-oriented reports.

**Validation:** 12 automated tests passed on 5 December 2026; the [example report](https://github.com/Host455/linux-health-audit/blob/main/example_report.json) was generated from synthetic metrics. Live collection was smoke-tested in a separate validation environment. AI-assisted learning project, not a production monitoring deployment.

### [Authentication Log Triage](https://github.com/Host455/auth-log-triage)

Offline SOC learning tool for normalized Windows authentication and Linux SSH events. Sliding-window rules identify repeated failures, success following failures and multi-account failure patterns, with timezone and account-namespace validation.

**Validation:** 16 automated tests passed on 5 December 2026. The [example report](https://github.com/Host455/auth-log-triage/blob/main/example_report.json) identifies three review-worthy patterns in 12 synthetic events. AI-assisted learning project; findings require analyst review and do not establish compromise.

### [CTF Challenge Generator — fork](https://github.com/Host455/CTF-generator)

Educational Streamlit CTF app forked from its [upstream project](https://github.com/chithrasagadevan2008-lgtm/CTF-generator). My verified contribution includes its development-container setup; the fork now has corrected setup documentation, safer defaults, dynamic challenge-count handling, and three challenge-data tests. Original authorship remains credited upstream.

### Learning archive

[Day 1 — Kali, Git and Python setup](https://github.com/Host455/phase1-month1) · [Day 2 — Linux files and permissions reference exercise](https://github.com/Host455/day-2lab)

<p align="center"><img src="profile-assets/divider.gif" width="100%" alt="" /></p>

## Technical focus

<p align="center">
  <img src="profile-assets/skills.png" width="100%" alt="Skill badges for Windows Server, Active Directory, Group Policy, DNS/DHCP, Linux, Bash, VMware, Docker, TCP/IP, VLAN, Wireshark, Splunk, Nmap, Python, SQL fundamentals and defensive automation learning." />
</p>

| Area | Skills & tools |
| --- | --- |
| Windows infrastructure | Windows Server, Active Directory (AD DS), user/group management, GPO, DNS, DHCP |
| Linux administration | Linux CLI, permissions, services, logs, SSH, troubleshooting |
| Networking | TCP/IP, subnetting, VLANs, routing and switching, Wireshark |
| Virtualization & containers | VMware Workstation, Docker |
| Security operations | Splunk, SIEM fundamentals, log analysis, Nmap, vulnerability assessment |
| Scripting | Python, Bash, SQL fundamentals |

<p align="center"><img src="profile-assets/divider.gif" width="100%" alt="" /></p>

## GitHub activity

<p align="center">
  <img src="profile-assets/stats.png" width="100%" alt="Public activity snapshot taken 6 Dec 2026 before this redesign: 7 public repositories, 57 contributions, 2-day current streak, 2-day longest streak in the displayed calendar." />
</p>

### Animated contribution snake

<p align="center">
  <img src="profile-assets/snake.gif" width="100%" alt="An animated packet snake travels through Host455's recorded public contribution calendar: 7 December 2025 to 6 December 2026." />
</p>

### 3D contribution terrain

<p align="center">
  <img src="profile-assets/contributions-3d.png" width="100%" alt="Isometric 3D contribution tiles for the same 365-day calendar; raised tiles are active days and their heights are proportional to contribution counts." />
</p>

These are **dated visualizations of my public GitHub activity**, captured on 6 December 2026 before this redesign's commits: 57 contributions on 9 active days, a 2-day current streak and a 2-day longest streak in the displayed 365-day calendar. The animation is decorative and does not create contributions. Private contributions are excluded. Statistics are not live counters; see the [actual GitHub profile calendar](https://github.com/Host455#js-contribution-activity-description) for current activity, and [asset notes and source](profile-assets/README.md) for reproducibility.

<p align="center"><img src="profile-assets/divider.gif" width="100%" alt="" /></p>

## Education & professional training

- **B.Sc. Cyber Forensics Science** — Mahatma Gandhi University (2022–2025)
- **Cybersecurity & System Administration internship** — SMEClabs, Kochi (3 months)
- **SMEClabs technical training:** RHCSA, AZ-800/AZ-801, CCNA, CCNP, CompTIA A+ and Network+, and CompTIA Cyber Security Analyst.

*Training credentials are institute-issued course-completion certificates; official vendor-exam certifications are not claimed.*

## Career interests

Open to junior System Administrator, Linux Administrator, IT Infrastructure Support, IT Support, NOC and SOC L1 opportunities in Kerala, India.

<p align="center">
  <strong>Build reliable systems. Investigate with evidence. Keep learning.</strong>
  <br /><br />
  <a href="https://www.linkedin.com/in/jilsroy">Connect with me on LinkedIn</a> ·
  <a href="https://github.com/Host455?tab=repositories">Explore my public repositories</a>
</p>

All security learning and examples are limited to authorized lab environments. The visual assets and portfolio improvements are AI-assisted; the project's individual notes explain what was tested and distinguish personal lab evidence from synthetic/reference material.
