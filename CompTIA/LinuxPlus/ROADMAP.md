# Linux+: investigate before changing the machine

[Overview](README.md) | [Evidence](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-decode-observations-before-a-repair)

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

Follow the arrows from top to bottom. This is the guide's **reading order**,
not an issuer prerequisite graph or proof of exam readiness. Use the numbered
section links below; some viewers disable diagram clicks. Each box is one
distinct lesson in this credential's guide.
Close the notes after each section, recall one idea, compare and repair.
If the diagram is unavailable, the numbered links below are the same route.

```mermaid
---
config:
  theme: neutral
---
flowchart TD
    accTitle: Roadmap reading order and revision loop
    accDescr: Read consecutive section boxes from top to bottom. After the final section, retry if recall is difficult or choose your next learning gap.
    START(["Start here"])
    R01["0. First action and refresher"]
    R02["1. XK0-006/V8 public objective map"]
    R03["2. Worked example: “the network is down”"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice"]
    R06["Feedback"]
    R07["5. Revision and handoff"]
    R08["6. Cumulative case: decode observations before a repair"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> R07
    R07 --> R08
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-first-action-and-refresher"
    click R02 "#1-xk0-006v8-public-objective-map"
    click R03 "#2-worked-example-the-network-is-down"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-revision-and-handoff"
    click R08 "#6-cumulative-case-decode-observations-before-a-repair"
```

**Text route and direct section links:**

1. [0. First action and refresher](#0-first-action-and-refresher)
2. [1. XK0-006/V8 public objective map](#1-xk0-006v8-public-objective-map)
3. [2. Worked example: “the network is down”](#2-worked-example-the-network-is-down)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice](#4-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Revision and handoff](#5-revision-and-handoff)
8. [6. Cumulative case: decode observations before a repair](#6-cumulative-case-decode-observations-before-a-repair)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and refresher

Draw `caller -> network socket -> process -> filesystem -> storage`.
A **socket** is a communication endpoint. A file's owner/group/mode grants
ordinary access; mandatory policies such as SELinux can still deny it.
A **mount** makes a filesystem accessible at a path. A service being
“active” says less than a correct application response.

First paper action: a fictional service is slow. Write one observation
for CPU, memory, disk I/O, network and application logs before selecting
a remedy. Returning readers: explain why restarting loses some evidence
and why root success does not test the service user's permissions.

## 1. XK0-006/V8 public objective map

| Official area | Teach the visible subskills and produce this artifact | Primary resource |
|---|---|---|
| System management, 23% | Trace boot/kernel/filesystems/architectures, modules/devices, LVM/RAID/partitions/mounts, hosts/DNS/interfaces/tools, shell navigation/editing/redirection/environment, archives/restore and VM/hypervisor/disk images. Produce a layered state diagram and a restore plan. | [Linux+ page](https://www.comptia.org/en/certifications/linux/), [RHEL docs](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10) |
| Services/users, 20% | Explain files/links/special files/permissions, users/groups, process states/priorities/scheduling, package/repository management, services/logs/timers, container runtime/images/networks. Draft a least-privilege service contract. | Linux+ page; [systemd documentation](https://systemd.io/), RHEL docs |
| Security, 18% | Map PAM/LDAP/Kerberos/auditing, iptables/nftables/UFW/zone policy, sudo/remote access/hardening, password/shell/MFA controls, encryption/hash/certificates and integrity/scanning/compliance. Separate identity, transport and authorization failures. | Linux+ page; RHEL security docs |
| Automation/orchestration/scripting, 17% | Compare Ansible/Puppet/CI responsibilities; write shell variables/functions/conditions/loops, describe Python environments/packages/types, Git workflows/tags and responsible AI code/prompt use. Validate script inputs and postconditions. | Linux+ page; [Ansible route](../../RedHat/RHCE/ROADMAP.md), [Copilot route](../../GitHub/Copilot/ROADMAP.md) |
| Troubleshooting, 22% | Correlate health/logs/events with boot/mount/hardware faults, routing/DNS/firewall/connectivity, SELinux/permission/vulnerability issues and CPU/memory/I/O bottlenecks. Write hypotheses with observations that distinguish them. | Linux+ page; [RHCSA route](../../RedHat/RHCSA/ROADMAP.md) |

This maps the inspected official public summary, not every line of an
unretrieved full objective download. Use that full document for a final
exam coverage audit.

## 2. Worked example: “the network is down”

A fictional inference service's clients report timeouts. Its host responds
to a basic network test. The process is listening only on the loopback
address, which is reachable from that host but not remote clients.

Trace the path: name resolution -> route -> permitted transport -> listening
address/port -> application. A successful host reachability test does not
establish a listener on the intended external interface. A firewall change
cannot make a loopback-only socket accept remote traffic.

The desired correction is an explicitly approved bind address/port and
matching access policy, followed by checks from both intended and denied
sources. Exposing every interface without a policy is not a safe default.

**L-Q1:** Why not disable the firewall to “see if that helps” first?
[Answer](#feedback).

## 3. Changed-condition retry

The listener is correct and local requests work. Remote TLS now fails
after a certificate renewal. Separate transport reachability from
certificate identity/trust and application behavior. Which evidence would
you gather before regenerating keys? [Answer](#feedback).

## 4. No-spend practice

Write fake outputs for hostname resolution, listener address, service state,
access denial and disk usage. Label which layer each describes. Build a
read-only investigation decision tree and predict what a changed bind
address would affect.

No Linux installation, WSL enablement, firewall edit or administrator
command is required. If a disposable Linux environment already exists
and is authorized, later rehearse there with a snapshot/restore plan.
Do not apply storage, process or security exercises to this shared host.

## Feedback

- **L-Q1:** It changes a security boundary and can erase the distinction
  between policy and listener faults. First observe the socket and intended
  route; change only the supported cause under approval.
  [Return](#2-worked-example-the-network-is-down).
- **Retry:** Inspect presented certificate names, chain/trust, validity,
  configured file paths, service reload and time synchronization. Do not
  expose private keys. A TCP connection can succeed while TLS identity
  validation fails; new keys do not automatically repair the chain.
  [Return](#3-changed-condition-retry).

## 5. Revision and handoff

Tomorrow redraw the request layers. Next week inject a full disk and a
wrong file context into the same service story. Explain an observation,
controlled change and postcondition for each blueprint row.
Then reconcile against the current full objectives and rehearse practical
tasks independently; paper traces alone do not prove performance.

Handoff to [RHCSA](../../RedHat/RHCSA/README.md) for RHEL-specific practical
depth or [Cloud+](../CloudPlus/README.md) for cross-environment operations.

## 6. Cumulative case: decode observations before a repair

These are supplied fictional outputs, not commands to run on this shared
host. `LISTEN` means a socket accepts connections at its bound address;
`127.0.0.1` is local loopback; `0.0.0.0` means all IPv4 interfaces, not an
authorization rule. Ports must also be permitted by explicit policy.

```text
name lookup: api.example.invalid -> 192.0.2.10
service status: active (running), PID 42
socket: LISTEN 127.0.0.1:8080 users:(("model-api",pid=42))
local HTTP request to 127.0.0.1:8080/health -> 200 ready
remote TCP attempt to 192.0.2.10:8080 -> connection refused
CPU sample: 14% busy
memory: total 8000 MB, available 6200 MB, swap-in 0
root filesystem: 61% used; I/O wait sample 1%
journal: "bound to 127.0.0.1:8080"; no OOM event in supplied interval
```

PID identifies one process. “Available” memory is an estimate usable for
new work, not the same as “completely unused.” A **journal** is an event/log
record; OOM means out of memory. These samples do not prove all historical
resource health, but they do not support “buy RAM” as the first remedy.
The listener is direct evidence of a current remote-access mismatch.

After an approved narrow bind/policy correction, TCP succeeds. Three
separate TLS fixtures all request `api.example.invalid` with valid local time:

| Fixture | Presented certificate/trust | Distinguishing outcome |
|---|---|---|
| T1 | SAN only `old.example.invalid`; issuer root is trusted; validity current | Hostname mismatch |
| T2 | SAN `api.example.invalid`; root absent from approved client trust; validity current | Untrusted chain |
| T3 | SAN and approved chain correct; certificate expired yesterday | Validity failure |

SAN is the certificate's Subject Alternative Name list. Trust asks whether
the chain reaches an approved authority; identity asks whether the requested
name matches. Neither is established by successful TCP.

**L-M1 — attempt:** identify the first cause in the initial fixture, give
one positive and negative post-change check, then match T1–T3 to the
smallest evidence-based repair plan. Retry with `no space left on device`
and 100% filesystem use replacing the current disk/log observations.
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Start with the loopback bind, not firewall disabling or RAM expansion.
Verify approved remote health succeeds and an unauthorized source remains
blocked. T1 requires correct certificate name/routing/configuration; T2
requires the approved chain/trust distribution, not blind import of any
root; T3 requires renewal/deployment and reload verification. Do not copy
private keys or disable certificate checks. In the changed disk fixture,
capture usage/inode/log evidence and investigate capacity/retention under
approval; the earlier diagnosis must yield to changed observations.
[Return to L-M1](#6-cumulative-case-decode-observations-before-a-repair).
