<p align="center">
  <a href="https://github.com/Host455/it-infrastructure-labs/tree/main/ipv4-route-selection">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/failover/failover-still.png">
      <img src="profile-assets/failover/Host455-IPv4-Failover.gif" width="100%" alt="Jils Roy · Host455 · Infrastructure and security. Open the IPv4 lab to see how traffic to 198.51.100.200 switches from edge A to edge B.">
    </picture>
  </a>
</p>

<p align="center">
  <a href="#featured-projects">Projects</a> ·
  <a href="#what-happens-when-a-link-fails">Failover demo</a> ·
  <a href="#technical-focus">Technical focus</a> ·
  <a href="#github-activity">GitHub activity</a> ·
  <a href="https://www.linkedin.com/in/jilsroy">LinkedIn</a>
</p>

I'm Jils, a **Cyber Forensics Science graduate** in Kerala. During a three-month internship at SMEClabs in Kochi, I practised Windows Server and Active Directory administration. My labs explore how to diagnose network outages, Linux resource limits and unusual sign-ins. I'm open to junior systems, IT support, NOC and SOC L1 roles.

## Featured projects

<p align="center">
  <a href="https://github.com/Host455/it-infrastructure-labs/blob/main/docs/windows-ad-lab.md"><picture><source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/failover/windows.png"><img src="profile-assets/failover/windows.gif" width="385" alt="Windows and Active Directory. Check DNS, domain joins and Group Policy."></picture></a>
  <a href="https://github.com/Host455/linux-health-audit#20-minute-inode-pressure-lab"><picture><source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/failover/linux.png"><img src="profile-assets/failover/linux.gif" width="385" alt="Linux Health Audit. Compare disk and inode usage."></picture></a>
  <a href="https://github.com/Host455/it-infrastructure-labs/tree/main/ipv4-route-selection"><picture><source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/failover/route.png"><img src="profile-assets/failover/route.gif" width="385" alt="IPv4 route failover. Compare the primary and backup paths."></picture></a>
  <a href="https://github.com/Host455/auth-log-triage"><picture><source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/failover/soc.png"><img src="profile-assets/failover/soc.gif" width="385" alt="Auth Log Triage. Review Windows and SSH sign-ins."></picture></a>
</p>

| Lab | Question to investigate |
| --- | --- |
| [Active Directory](https://github.com/Host455/it-infrastructure-labs/blob/main/docs/windows-ad-lab.md) | Why can a client reach the network but fail to find its domain controller? |
| [Linux storage](https://github.com/Host455/linux-health-audit#20-minute-inode-pressure-lab) | How can a filesystem using 12% of its bytes run short of inodes? |
| [IPv4 failover](https://github.com/Host455/it-infrastructure-labs/tree/main/ipv4-route-selection) | Which destinations still have a route when the primary interface goes down? |
| [Authentication logs](https://github.com/Host455/auth-log-triage/blob/main/example_report.json) | Which successful sign-in deserves a closer look after repeated failures? |

[Browse the complete IT Infrastructure & Security Operations Labs collection](https://github.com/Host455/it-infrastructure-labs#start-here) for DHCP, VLAN drift, TLS, SMB access, SQLite recovery, service desk triage and Splunk case studies.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/portfolio/divider-still.png">
    <img src="profile-assets/portfolio/divider.gif" width="100%" alt="">
  </picture>
</p>

## What happens when a link fails?

The banner follows one destination in a simulated network. The [sample routing table](https://github.com/Host455/it-infrastructure-labs/blob/main/ipv4-route-selection/sample_routes.json) has two equal-length routes to `198.51.100.200` and a single default route. **If edge A goes offline, can all three destinations still be reached through edge B?**

<details>
<summary>Reveal the three route decisions</summary>

| Destination | Both interfaces up | Edge A offline |
| --- | --- | --- |
| `198.51.100.200` | A · /25 · metric 100 | B · /25 · metric 200 |
| `198.51.100.40` | B · /24 · metric 10 | B · /24 · metric 10 |
| `203.0.113.200` | A · default | No matching route |

Only the first destination changes paths. The lab prefers the most specific available prefix, then compares metrics for equal prefixes. The third destination loses its only default route. A backup for one subnet does not cover every destination.

[Run the offline exercise](https://github.com/Host455/it-infrastructure-labs/tree/main/ipv4-route-selection#quick-start) · [Inspect the example report](https://github.com/Host455/it-infrastructure-labs/blob/main/ipv4-route-selection/example_failover.json)

</details>

## Technical focus

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/portfolio/terminal-still.png">
    <img src="profile-assets/portfolio/terminal.gif" width="100%" alt="Lab terminal. Cyber Forensics graduate. Focus on Windows Server, Linux and networking. Labs in infrastructure, NOC and SOC.">
  </picture>
</p>

<p align="center">
  <img src="profile-assets/portfolio/skills.png" width="100%" alt="Lab skills include Windows Server, Active Directory, DNS/DHCP, Linux/Bash, VMware/Docker, Python/SQL, TCP/IP/VLANs, Wireshark and Splunk/SIEM.">
</p>

- **Systems:** AD DS, users and groups, Group Policy, DNS, Linux permissions, services and logs.
- **Networking:** TCP/IP, subnetting, DHCP, VLANs, routing, switching and Wireshark.
- **Operations:** VMware Workstation, Docker, Splunk, log analysis, Python, Bash and SQL fundamentals.

## GitHub activity

<p align="center">
  <img src="profile-assets/portfolio/activity-stats.png" width="100%" alt="Public calendar snapshot. 83 contributions, 18 active days, an 11-day streak at capture and a longest streak of 11 days.">
</p>

The visualizations use the **14 Dec 2025–15 Dec 2026** public calendar captured on 15 Dec 2026. Streaks count consecutive active UTC dates within that window. [View the current contribution calendar](https://github.com/Host455#js-contribution-activity-description).

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/portfolio/activity-snake-still.png">
    <img src="profile-assets/portfolio/activity-snake.gif" width="100%" alt="A contribution snake traverses the recorded public calendar. The tiles underneath it remain fixed.">
  </picture>
</p>

<p align="center">
  <img src="profile-assets/portfolio/activity-terrain.png" width="100%" alt="3D contribution terrain for the same calendar. Taller bars indicate more contributions on that UTC date.">
</p>

[Banner and card source](https://github.com/Host455/Host455/tree/main/profile-assets/failover) · [Previous artwork and activity data](profile-assets/portfolio/README.md) · [First profile design](profile-assets/README.md)

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="profile-assets/portfolio/divider-still.png">
    <img src="profile-assets/portfolio/divider.gif" width="100%" alt="">
  </picture>
</p>

## Training and earlier work

- **B.Sc. Cyber Forensics Science**, Mahatma Gandhi University (2022–2025).
- **Cybersecurity & System Administration internship**, SMEClabs, Kochi (three months).
- **SMEClabs course completion** in RHCSA, AZ-800/AZ-801, CCNA, CCNP, CompTIA A+, Network+ and Cyber Security Analyst.
- **[CTF Challenge Generator](https://github.com/Host455/CTF-generator)**. Educational fork with development-container setup. [Upstream project and original authorship](https://github.com/chithrasagadevan2008-lgtm/CTF-generator).
- **Learning archive.** [Kali, Git and Python setup](https://github.com/Host455/phase1-month1) · [Linux files and permissions](https://github.com/Host455/day-2lab).

The public artwork and lab tooling were prepared with AI assistance. Individual lab guides document synthetic examples, test results and independently recorded observations.

[LinkedIn](https://www.linkedin.com/in/jilsroy) · [Public repositories](https://github.com/Host455?tab=repositories)
