# Network engineering — prove each hop, direction and failure domain

[Entry/cost/version](README.md) · [Evidence](SOURCES.md)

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
    R01["0. First principles and returning-reader capsule"]
    R02["Full post-April objective map"]
    R03["S1–S2. Worked fictional fixture — Juniper Research"]
    R04["S3. DNS and load balancers have independent contracts"]
    R05["S4. Changed-condition retry — transitivity and resilience"]
    R06["S5–S6. Cumulative exercise and explained diagnosis"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-first-principles-and-returning-reader-capsule"
    click R02 "#full-post-april-objective-map"
    click R03 "#s1s2-worked-fictional-fixture--juniper-research"
    click R04 "#s3-dns-and-load-balancers-have-independent-contracts"
    click R05 "#s4-changed-condition-retry--transitivity-and-resilience"
    click R06 "#s5s6-cumulative-exercise-and-explained-diagnosis"
```

**Text route and direct section links:**

1. [0. First principles and returning-reader capsule](#0-first-principles-and-returning-reader-capsule)
2. [Full post-April objective map](#full-post-april-objective-map)
3. [S1–S2. Worked fictional fixture — Juniper Research](#s1s2-worked-fictional-fixture--juniper-research)
4. [S3. DNS and load balancers have independent contracts](#s3-dns-and-load-balancers-have-independent-contracts)
5. [S4. Changed-condition retry — transitivity and resilience](#s4-changed-condition-retry--transitivity-and-resilience)
6. [S5–S6. Cumulative exercise and explained diagnosis](#s5s6-cumulative-exercise-and-explained-diagnosis)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First principles and returning-reader capsule

An IP address identifies an interface; a **CIDR** prefix describes a block.
`10.20.0.0/24` contains256addresses, not256usable Google Cloud VM addresses:
service reservations and resource rules matter. A route selects a next hop;
a firewall permits/denies traffic; **DNS** resolves names. A working DNS query
does not prove a route, firewall or application is healthy.

A **VPC** is a virtual network; Google Cloud VPCs are global with regional subnets.
Shared VPC separates centrally managed networking from service projects.
**Peering** exchanges selected routes between pairs; it is **not transitive**.
IAM permissions let principals configure/use resources but do not by themselves
open a packet path. Network tags and secure Tags are different policy mechanisms.

**NAT** translates addresses/ports; it is not a universal inbound proxy.
Cloud VPN encrypts private-network connections using IPsec; HA VPN uses
**BGP** dynamic routing. BGP advertises prefixes; an autonomous system number
(ASN), route preferences and session health affect selection. **BFD** speeds
failure detection where supported. **MTU** is maximum packet size for a link;
encapsulation overhead can make large packets fail while small pings work.

A load balancer distributes traffic; health checks have their own source/path
requirements. An application proxy can inspect HTTP semantics; a passthrough
network balancer has different behavior. **PSC** (Private Service Connect)
and private services access are distinct connection models, not synonyms.
**VPC Service Controls** restrict supported-service data boundaries; they are
not ordinary layer3firewall rules. An SLA applies only to qualifying configurations;
an extra tunnel icon does not establish compliance.

Recovery check: DNS resolves10.20.0.8, but packets are blocked. Expected: inspect
route, egress/ingress policy, return path and service listener separately. If unclear,
draw source IP/port → route → firewall → destination → return path before continuing.

## Full post-April objective map

All8pages of the selected linked guide were read. Every numbered objective and
its subordinate topic families maps below. The approximate weights total100%.

| Official scope | Subordinate considerations → stage/evidence |
|---|---|
| 1. Design/plan VPC ~21% | **S1** requirements and address plan. |
| 1.1 Overall architecture | Premium/Standard tiers; HA/DR/scale; DNS; load balancer; GKE ranges/control plane; IAM/Shared VPC; private services/PSC/serverless access; quotas → topology and permission matrix. |
| 1.2 VPC design | Standalone/Shared VPC/count; peering/NCC mesh/star/PSC; IPAM/IPv6/BYOIP/PUPI/Private NAT/non-RFC1918; global/regional; MTU; appliance insertion/static/policy routes/LB → non-overlapping allocation and route plan. |
| 1.3 Hybrid/multicloud design | Dedicated/Partner/Cross-Cloud Interconnect, VPN/SD-WAN, Direct/Verified Peering, regional/global routing, multiple VPC access, private APIs/Vertex AI, PSC/private services, overlap/Private NAT, hybrid DNS/forwarding/peering, MTU, MACsec/HA VPN over Interconnect → capacity/encryption/failure matrix. |
| 1.4 GKE design | Public/private nodes/control plane, primary/secondary and shared/RFC1918/non-RFC1918/PUPI/PSC ranges, IPv6, LB and node pools → cluster address/capacity plan. |
| 2. Implement VPC ~20% | **S2** explicit routes and policy. |
| 2.1 VPC config | Networks/subnets/firewalls/private services/private pools; peering/Shared VPC/subnet IAM; Private Google Access/public APIs; range expansion; VPC SC → implementation checklist and denied test. |
| 2.2 Routing | Static/dynamic Router, regional/global mode, tags/priority, policy routing, LB next hop, peering/NCC import/export → forward/return route table. |
| 2.3 NCC | VPC/hybrid/producer spokes, star/hub/mesh, Private NAT/PSC propagation, CIDR filters, troubleshooting → topology/transitivity analysis. |
| 2.4 GKE config | VPC-native alias IP/Shared VPC/private clusters/endpoints/authorized networks/DNS endpoint; DataplaneV2, SNAT/masquerade, policies, Pod/service/additional ranges, DNS/cache → cluster networking worksheet. |
| 3. Managed services ~16% | **S3** service access and names. |
| 3.1 Load balancing | Internal/external/regional/global/application/proxy/passthrough; NEGs/MIGs/autoscaling, capacity/affinity/URLmaps/health/global access; GKE Gateway/Ingress/NEGs; split/mirror/rewrite → load-balancer selection and probe path. |
| 3.2 CDN | Supported Google/external origins/internet NEGs/third-party storage and invalidation → cacheability/invalidation contract. |
| 3.3 DNS | Zones/records/migration/routing/geo/failover/DNSSEC, forwarding/server policies, split horizon, cross-project binding/peering and external-DNS for GKE → name-resolution trace. |
| 4. Hybrid implementation ~16% | **S4** connectivity with measured failure behavior. |
| 4.1 Interconnect | Dedicated/Partner/Cross-Cloud VLAN attachments, partner layer2/3, HA VPN overlay,99.9/99.99%eligible topologies → provider/topology checklist. |
| 4.2 Site-to-site VPN | HA VPN to on-prem/VPC, Classic route/policy modes → tunnel/interface/route plan. |
| 4.3 Router | ASN/MED/link-local/auth, BFD, custom advertised/learned routes, legacy/standard best-path mode → BGP expected routes and failover test. |
| 4.4 NCC hybrid | VPN/VLAN spokes, site transfer, router appliances and transitivity → branch reachability matrix. |
| 5. Operations ~14% | **S5** observe before widening access. |
| 5.1 Logs/metrics | VPN/Router/VPCSC/NGFW/firewall/flow/DNS/NAT/NCC logs; Interconnect/VLAN/LB/Armor metrics → telemetry/source-health plan. |
| 5.2 Troubleshoot | Drain/redirect LB, VPN/Interconnect/BGP diagnosis, flow/firewall/Packet Mirroring evidence → layered incident worksheet. |
| 5.3 Network Intelligence Center | Topology, Connectivity Tests, Performance Dashboard, Firewall Insights, Network Analyzer, Flow Analyzer → hypothesis-to-tool matrix. |
| 6. Network security ~13% | **S6** policy with least exposure. |
| 6.1 Armor | Edge/backend policy, WAF, DDoS/Adaptive Protection, rate/bots/threat intelligence → scoped policy test and false-positive rollback. |
| 6.2 NGFW/firewalls | Hierarchical/VPC/third-party strategy/effective policies, GKE/LB, regional/global/hierarchical rules, layer7Enterprise, migration, priority/protocol/direction/source/destination/logging, microsegmentation/tags/accounts and tiers → effective-rule evaluation. |
| 6.3 Egress | Public NAT automatic/manual IPs, static/dynamic port allocation and Secure Web Proxy → source-port/capacity and web-policy plan. |
| 6.4 Appliances/mirroring | Multi-NIC routing/inspection, HA internal-LB next hop/policy routes, out-of-band Network Security Integration, Packet Mirroring collectors → symmetric-path and evidence-copy plan. |

## S1–S2. Worked fictional fixture — Juniper Research

Requirements: production and test are isolated; on-prem analysts may reach a
private application on443only; app may reach database5432only; no public database.
Only networking admins configure networks; application deployers use approved
Shared VPC subnets. Addresses:

```text
onprem 10.10.0.0/24
prod-app 10.20.0.0/24; app=10.20.0.8
prod-db 10.21.0.0/24; db=10.21.0.9
test 10.30.0.0/24
flow F1 10.10.0.5 -> 10.20.0.8 tcp443
flow F2 10.10.0.5 -> 10.21.0.9 tcp5432
flow F3 10.20.0.8 -> 10.21.0.9 tcp5432
flow F4 10.30.0.5 -> 10.21.0.9 tcp5432
```

Walk it: allocate non-overlapping ranges → establish approved hybrid routes to
prod app/return on-prem → allow F1 at app policy → allow F3 by intended workload
identity/source and port → deny F2/F4. Expected reachability: **F1/F3allowed,
F2/F4denied**. A route to the database alone must not grant analysts access.
Shared subnet use needs correct host/service-project IAM; granting a broad role
does not replace this packet policy.

Do not use all of10.0.0.0/8as an “easy” allowlist. Reserve growth and GKE primary/
Pod/service ranges deliberately; a `/24`is not sufficient evidence for a chosen
cluster's future size. Record usable addresses/reservations and per-node Pod
allocation under the actual mode before calculating capacity.

## S3. DNS and load balancers have independent contracts

`app.juniper.example` resolves privately to an internal application frontend.
Give on-prem resolvers a supported forwarding path and correct zone visibility.
Peering alone does not make every private zone visible. DNS peering and route
peering solve different problems.

Synthetic observations: frontend443reachable, backend application healthy on8080,
but health-check path blocked. Expected: repair the specific probe path under
the selected LB architecture, not expose database5432or mark all internet sources
trusted. Choose internal/external and regional/global scope from clients/failures;
do not memorize one LB for every service.

Only public immutable assets belong in a public CDN cache. A tenant-specific
response must not be cached under a shared key. Invalidation removes stale cached
content but does not revoke a leaked public object or replace access control.

## S4. Changed-condition retry — transitivity and resilience

**New topology:** prod peers with hub; test also peers with hub. Security rules
stay unchanged. A request asks for test→prod because “both already connect to hub.”
Expected: ordinary VPC peering is non-transitive; do not claim a path exists.
Even adding supported routing through NCC/another architecture does not authorize
F4. Preserve explicit isolation or obtain a new authorized requirement.

Hybrid design adds HA VPN with two gateway interfaces and appropriately redundant
peer/tunnel/BGP paths. One active interface alone has no availability SLA in the
inspected overview. Select a documented qualifying topology, same intended
prefixes/appropriate priorities, non-overlapping ranges and return paths.
Do not promise99.99%just from the product name. For bandwidth/latency needs beyond
VPN, compare Interconnect options, encryption and provider/failure dependencies.
Dedicated connectivity is not automatically encrypted end-to-end.

Synthetic failover evidence:

```text
before: BGP pathA up, pathB up; F1 passes; F2 denied
stage1 after pathA loss: pathB up; forward route present; return route absent
stage1 observation: F1 request leaves, but no reply returns; round-trip test fails
stage2 after return-route repair: intended forward and return routes verified
stage2 observation: small round-trip probe succeeds;
                    large probe with fragmentation prohibited fails
```

Expected: BGP up is not end-to-end recovery. In stage1, repair and verify the
return advertisement/selection first; no successful round-trip result is claimed
while that return route is absent. Only after stage2 confirms restored routing
does the size-dependent probe result provide a separate MTU/encapsulation
hypothesis to investigate. Neither a small successful probe nor a large failed
probe alone proves the MTU cause. Do not widen firewall ranges to fix a missing
return route. Record each repair and retest time separately rather than infer
measured RTO from design.

## S5–S6. Cumulative exercise and explained diagnosis

After a release, F1fails only in one branch. Inputs:

```text
DNS correct10.20.0.8; application listener up
branchA flow log: allow; replies return; success
branchB flow log: deny tcp443 under hierarchical rule priority100
project rule priority1000 allows tcp443
NAT: unrelated internet workload has port-exhaustion alerts
```

Expected:

1. Evaluate effective hierarchical policy, not only project rules. The lower-scope
   allow does not prove access; inspect actual hierarchy/action semantics before
   modifying the narrowly responsible rule with authorization.
2. Keep branchA and F2/F4denials as regression cases. A global success percentage
   cannot dismiss branchB's failure.
3. Use firewall/flow logs and Connectivity Tests for the configuration hypothesis;
   use packet capture/mirroring only with lawful scope and protected payload handling.
   Configuration analysis is not the same as observing every live packet.
4. Treat NAT port exhaustion as a separate egress issue; review concurrent flows,
   allocation mode, source IP capacity and quotas. NAT is not the inbound F1fix.
5. Add DNS, tunnel/BGP, packet loss/latency, backend health, denied-flow and silent-
   telemetry metrics. A green log pipeline with zero source data can hide an outage.
6. Document Armor WAF/rate policy tests for the applicable frontend, NGFW tier/
   inspection choice, Secure Web Proxy web-egress policy, and appliance symmetry.
   No assumption that every product applies to every load-balancer type.

Questions:

- Does peering copy firewall rules? **No.** Each side retains its policy; route
  exchange and traffic permission differ.
- Is a public NAT IP an inbound forwarding rule? **No.** Translation semantics
  do not create an arbitrary incoming service.
- Can a network tag in one VPC always select peer VM sources? **No.** The inspected
  peering documentation distinguishes network-tag/service-account behavior from
  secure Tags; verify the exact policy model.
- Can DNSSEC encrypt DNS query contents? **No.** It authenticates DNS data; privacy/
  transport protection is a different concern.

Day1: draw F1–F4and return paths. Day7: solve the non-transitive-hub and MTU retry.
Day30: rerun the branch-specific failure with one changed policy observation.
Keep one design, predicted outcome, deny test and rollback per objective. A
10–14weekpaper curriculum is not an implemented network, measured SLA, exam pass
or production qualification. No cloud changes/accounts/paid labs are required here.
