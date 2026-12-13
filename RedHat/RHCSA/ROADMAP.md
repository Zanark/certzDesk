# RHCSA: desired state must survive reboot

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-decode-storage-access-and-policy)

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
    R01["0. First action and returning-reader refresher"]
    R02["1. RHEL 10 blueprint-to-teaching map"]
    R03["2. Worked scenario: model mount missing after reboot"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice"]
    R06["Feedback"]
    R07["5. Revision and handoff"]
    R08["6. Cumulative case: decode storage, access and policy"]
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
    click R01 "#0-first-action-and-returning-reader-refresher"
    click R02 "#1-rhel-10-blueprint-to-teaching-map"
    click R03 "#2-worked-scenario-model-mount-missing-after-reboot"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-revision-and-handoff"
    click R08 "#6-cumulative-case-decode-storage-access-and-policy"
```

**Text route and direct section links:**

1. [0. First action and returning-reader refresher](#0-first-action-and-returning-reader-refresher)
2. [1. RHEL 10 blueprint-to-teaching map](#1-rhel-10-blueprint-to-teaching-map)
3. [2. Worked scenario: model mount missing after reboot](#2-worked-scenario-model-mount-missing-after-reboot)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice](#4-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Revision and handoff](#5-revision-and-handoff)
8. [6. Cumulative case: decode storage, access and policy](#6-cumulative-case-decode-storage-access-and-policy)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and returning-reader refresher

Draw `disk -> partition -> volume -> filesystem -> mount point -> file`.
A **mount point** is a directory where a filesystem becomes accessible.
A **UUID** identifies storage more stably than a device's discovery name.
**root** is a privileged user; **sudo** delegates selected privileged work.
**SELinux** adds mandatory policy checks beyond ordinary owner/group/mode bits.

First paper task: a service runs as `infer`, reads `/srv/model`, and must
not modify it. List the user, group, file access and network boundaries.
Returning readers: explain why “works until reboot” and “works as root”
are insufficient success conditions.

## 1. RHEL 10 blueprint-to-teaching map

All EX200 public objective groups are represented; subskills below are
paraphrased, not a replacement for the official current task list.

| Official group | Local lesson, subskills and output | Primary resource |
|---|---|---|
| Essential tools | Trace shell syntax, redirection/pipes/error stream, grep/regex, SSH, user switching, archives/compression, editing/copy/move/delete, hard/symbolic links, ugo/rwx and man/info/product docs. Produce a read-only investigation plan and predict each command's input/output. | [RHEL documentation](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10) |
| Software management | Compare RPM and Flatpak repositories/packages, installation/removal and provenance. Explain why adding an arbitrary repository changes trust, not just package availability. | Same RHEL documentation: managing software |
| Simple shell scripts | Write inert pseudocode for arguments, conditions/test, loops and captured command output. Define the empty-input/error case before the normal case. | Same: shell/system administration |
| Running systems | Draw normal boot/reboot/shutdown, targets and recovery; diagnose CPU/memory, terminate only intended processes, scheduling/tuning profiles, persistent journals, service state and secure transfer. Recovery boot procedures are for your own isolated lab, never this host. | Same: systemd, performance and logs |
| Local storage | Model GPT partitions, physical volumes, volume groups, logical volumes, swap and boot mounts by UUID/label. Explain non-destructive extension and which layer holds data. | Same: storage administration |
| Filesystems | Compare VFAT/ext4/XFS, mounts, NFS/autofs, extending volumes and permission diagnosis. Record what grows at block layer versus filesystem layer. | Same: filesystems/storage |
| Deployment/maintenance | Schedule at/cron/systemd timers; persist services and targets; time synchronization; packages from CDN/remote/local sources; bootloader configuration. Check desired state after lifecycle transitions. | Same: basic system settings |
| Networking | Explain IPv4/IPv6 addressing, host resolution, boot-persistent networking and firewalld. Separate DNS, route, listener and firewall failures in a decision tree. | Same: networking/firewalls |
| Users/groups | Model account/group creation/change/removal, membership, passwords/aging and privileged access. Test intended identity, not only root. | Same: users and authentication |
| Security | Trace firewall, default permissions, SSH keys, enforcing/permissive modes, SELinux process/file contexts, restore labels, port labels and booleans. Explain why globally disabling policy hides the actual defect. | Same: SELinux and security hardening |

Read only the relevant chapter for each stage, then produce the named
artifact. EX200 provides product documentation but no internet or brought
notes; practice finding shipped help rather than relying on web search.

## 2. Worked scenario: model mount missing after reboot

A fictional server stores model files on a separate filesystem. The
administrator mounted it manually and started the inference service.
After reboot, the service sees an empty directory on the root filesystem.

Reason through the layers: the mount point directory still exists, but
the intended filesystem is absent. A process can therefore write into the
underlying directory and fill the wrong disk. The correction needs a
valid persistent mount definition, correct identifier/filesystem type,
and appropriate service ordering or explicit failure behavior.

```text
boot -> discover storage -> mount model filesystem -> start reader service
                       \-> failure -> stop/alert, not silent empty-directory use
```

Check mount identity, permissions under `infer`, service logs, and a
post-reboot model read. Do not copy destructive disk commands from this
description; the exercise is an unexecuted state trace.

**R-Q1:** If root can read the model, have you verified the service?
[Answer](#feedback).

## 3. Changed-condition retry

The mount is now correct, but the service is denied only while SELinux
enforces policy. Propose a diagnosis that retains enforcement. What if
the model path was a symbolic link into another mounted filesystem?
[Answer](#feedback).

## 4. No-spend practice

Use cards for partitions, logical volumes, mounts, users and services.
Remove the mount card and predict the failure above. Write fictional
journal evidence and an ordered read-only diagnosis.
If an authorized disposable local Linux VM already exists, extend practice
there after a snapshot and restore plan; do not repartition this Windows
host, install software, create subscriptions or touch production.

No-cost documentation is available without buying training. A future lawful
RHEL lab may involve eligibility/account/terms and hardware constraints;
paper practice avoids them but does not demonstrate exam-level execution.

## Feedback

- **R-Q1:** No. Root access does not test discretionary permissions, SELinux
  context or the service's execution identity and environment.
  [Return](#2-worked-scenario-model-mount-missing-after-reboot).
- **Retry:** Inspect denials and expected process/file contexts; correct
  persistent labeling or an appropriate documented boolean/port mapping.
  Follow the symlink to its target because target mount and permissions
  matter too. Do not “fix” the issue by disabling SELinux globally.
  [Return](#3-changed-condition-retry).

## 5. Revision and handoff

Tomorrow redraw the storage stack and reboot dependency. Next week debug
the same service with a DNS fault instead. Retain one independent task,
failure and recovery check for each objective group. Before booking, perform
authorized timed hands-on rehearsals and verify lifecycle persistence; paper
answers alone do not satisfy performance readiness.

Carry the desired-state model to [RHCE in Ansible](../RHCE/README.md),
then [OpenShift administration](../OpenShiftAdministration/README.md).

## 6. Cumulative case: decode storage, access and policy

These are supplied fictional read-only observations, not commands to run
or storage instructions for this machine. This variant serves model files
through an Apache worker running as `apache`, SELinux domain `httpd_t`.

```text
storage inventory:
  disk sdb -> partition sdb1 -> physical volume -> VG models
  VG models -> LV weights -> XFS filesystem UUID MODEL-DEMO
before reboot: /srv/model source=/dev/mapper/models-weights type=xfs
after reboot:  /srv/model source=/dev/mapper/os-root type=xfs
persistent mount records: no entry for MODEL-DEMO
service log: model.bin missing; refusing startup
```

`MODEL-DEMO` is a placeholder, not a usable UUID. The LV is a logical block
device; XFS organizes files on it; mounting exposes those files at a
directory. The after-reboot source is the root filesystem: the directory
exists but the model filesystem is absent. A valid persistent mount
reference and service mount dependency/fail-closed behavior are needed
before application repairs can be evaluated.

After the intended filesystem is mounted, the supplied access fixture is:

```text
directory /srv/model: root:modelread  drwxr-x---  (0750)
file model.bin:       root:modelread  -rw-r-----  (0640)
apache groups: apache
file SELinux type: default_t
policy fixture: httpd_t may read httpd_sys_content_t, not this default_t file
```

Mode digits encode owner/group/other: 7 = read+write+execute, 5 = read+execute,
4 = read only, 0 = none. Directory execute means path traversal, not running
the contained model. Apache currently matches neither owner nor group,
so ordinary access fails before a successful read can be claimed.

**R-M1 — attempt:** state the diagnosis/check order; choose a minimal group
and persistent file-context correction; explain why root read success is
insufficient. Retry fixture: membership is corrected and the restarted
worker can traverse the path, but audit shows `httpd_t` denied reading
`default_t` while enforcing. What changes and what stays unchanged?
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Verify intended mount identity first, then path traversal/file read as
the actual worker, then applicable SELinux policy/logs. Add only approved
`modelread` membership and refresh the worker's group context; modes already
allow group traversal/read without write. In this stated static-content
policy, define the documented persistent mapping to `httpd_sys_content_t`
and restore labels under approval; verify target mounts if symlinks exist.
Do not assume arbitrary labels grant access or use `chmod 777`/disabled
SELinux. Reboot verification must show the correct filesystem, enforcing
policy, successful worker read and denied write. Each check establishes a
different layer. [Return to R-M1](#6-cumulative-case-decode-storage-access-and-policy).
