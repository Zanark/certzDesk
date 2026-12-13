# AZ-700: explain every hop

[Entry](README.md) · [Sources](SOURCES.md)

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
    R01["Stage 0: rebuilding the packet vocabulary"]
    R02["Stage 1: core infrastructure"]
    R03["Stage 2: connectivity services"]
    R04["Stage 3: application delivery"]
    R05["Stage 4: private access"]
    R06["Stage 5: network security"]
    R07["Blueprint-to-teaching map"]
    R08["Worked example and retry"]
    R09["Revision and readiness"]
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
    R08 --> R09
    R09 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#stage-0-rebuilding-the-packet-vocabulary"
    click R02 "#stage-1-core-infrastructure"
    click R03 "#stage-2-connectivity-services"
    click R04 "#stage-3-application-delivery"
    click R05 "#stage-4-private-access"
    click R06 "#stage-5-network-security"
    click R07 "#blueprint-to-teaching-map"
    click R08 "#worked-example-and-retry"
    click R09 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Stage 0: rebuilding the packet vocabulary](#stage-0-rebuilding-the-packet-vocabulary)
2. [Stage 1: core infrastructure](#stage-1-core-infrastructure)
3. [Stage 2: connectivity services](#stage-2-connectivity-services)
4. [Stage 3: application delivery](#stage-3-application-delivery)
5. [Stage 4: private access](#stage-4-private-access)
6. [Stage 5: network security](#stage-5-network-security)
7. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
8. [Worked example and retry](#worked-example-and-retry)
9. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: rebuilding the packet vocabulary

An **IP address** identifies a network endpoint. A **subnet** groups an address range. In IPv4, `/24` means the first 24 of 32 bits identify the network, leaving 8 bits and 256 total addresses; cloud platforms reserve some addresses, so total is not the usable-host count. Two connected networks need non-overlapping plans. A **route** chooses the next hop; a **port** distinguishes a service on an address; DNS maps a name to records such as an address.

A **VNet** is a private Azure network boundary. A **gateway** connects networks. **Peering** connects VNets but does not automatically make arbitrary transitive paths work. A **firewall** filters traffic; authentication verifies an application user. TLS encrypts an application transport and validates server identity with certificates; an IP route alone does not provide either.

Exercise: both home network and proposed Azure VNet use 10.0.0.0/16. Is a gateway sufficient? **Answer:** overlapping addresses create ambiguous destinations; redesign or a deliberately supported translation architecture is required. Do not treat “add a VPN” as a complete solution.

Returning reader: redraw DNS → route → security checks → service; explain which layer a failure belongs to. If uncertain, redo this stage and the local [AZ104](../AZ104/README.md) networking primer.

Read the [official course outline](https://learn.microsoft.com/en-us/training/courses/az-700t00) and follow the current [study guide's](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700) product-resource links for service-specific configuration and limits.

## Stage 1: core infrastructure

Primary reading: [virtual network traffic routing](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview), especially system/custom routes and route selection. For Stage 4 read [private endpoint overview](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview), especially approval, DNS and limitations; connect those details to the same packet trace.

Start with non-overlapping address spaces, growth headroom and the services that require dedicated or delegated subnets. Delegation authorizes a service to manage aspects of a subnet; it is not blanket application permission. Distinguish shared/dedicated subnets, private/service endpoints, gateway, Firewall, Application Gateway, Bastion and VNet-integrated platform needs. Public IP prefixes allocate public ranges; custom prefixes bring an owned eligible range. Neither is private address planning.

Draw public and private DNS zones separately. Link the private zone to clients' VNets and plan on-premises forwarding using an appropriate resolver design. A private endpoint without a working private DNS path can still leave clients resolving the wrong address. DNS Private Resolver solves resolution/forwarding paths, not general packet routing.

For routing, trace effective system routes, peering, user-defined routes, gateway transit and forced tunneling. Route Server exchanges routing information with supported network appliances; NAT Gateway provides controlled outbound translation, not inbound application publishing. Virtual Network Manager centralizes relevant network connectivity/security management.

For diagnostics, distinguish Network Watcher connectivity/route/flow evidence, Azure Monitor for Networks, DDoS protection signals and Defender for Cloud recommendations/attack-path/Cloud Security Explorer evidence. State the question each diagnostic answers before selecting it. Deliverable: addressing table, DNS path, forward/return routes and a diagnostic decision tree.

## Stage 2: connectivity services

Site-to-site VPN connects networks using encrypted tunnels. Choose route/policy-based compatibility, gateway SKU and high availability from supported requirements; document local network gateway, IPsec/IKE negotiation, peer routes and failover. Azure Extended Network is a distinct option to evaluate for applicable scenarios, not a default fix for overlapping address plans.

Point-to-site connects individual clients. Select a supported tunnel, authentication method, client configuration and gateway combination. Distinguish RADIUS from Entra authentication; diagnose client/tunnel, authentication and route failures separately. Always On VPN and Azure Network Adapter have specific client/platform prerequisites, not universal support.

ExpressRoute uses provider/private connectivity models; private connectivity is not an automatic encryption guarantee. Select SKU/tier, gateway and connectivity model, private versus Microsoft peering, advertisement policy and redundancy. Evaluate Global Reach, FastPath and Direct only against requirements. Include encryption needs, Bidirectional Forwarding Detection and circuit/gateway/provider failure tests.

Virtual WAN uses managed virtual hubs. Choose SKU, gateway types/scale units, routing intent/table behavior and NVA integration deliberately. It reduces some topology management but does not remove address, route, security or failover design.

Paper drill: separate a failed VPN peer negotiation from an established tunnel that cannot reach the application. **Answer:** inspect IKE/IPsec/authentication for the former; routes, security, DNS and application health for the latter.

## Stage 3: application delivery

Use transport-layer Azure Load Balancer for appropriate TCP/UDP scenarios; choose internal/public and regional/cross-region scope, SKU/tier and probes. Inbound NAT maps inbound flows to a target; explicit outbound/SNAT rules address outbound translation. Gateway Load Balancer inserts supported network appliances; it is not a substitute for application routing.

Traffic Manager returns DNS-based endpoint choices. Application Gateway is regional HTTP-aware delivery: backend pools, listeners, HTTP settings, health probes, TLS, rules, rewrite sets and autoscaling must agree. Front Door provides global HTTP delivery: tier, origins, routes, endpoints, caching, acceleration, rules, redirects/rewrites and TLS to clients/origins. Private Link origin support depends on applicable product/tier configuration.

Exercise: a TCP database connection needs HTTP path routing. **Answer:** the requirement is mismatched; HTTP paths exist at the HTTP layer, not arbitrary TCP. Clarify the actual client protocol before selecting a product.

## Stage 4: private access

A **private endpoint** exposes a supported service through a private IP in your network. **Private Link service** can expose an eligible service for private consumers. Record approvals, permitted clients, DNS integration, on-premises resolution and route requirements. A private address is not proof the public endpoint was disabled.

A **service endpoint** extends subnet identity/reachability to supported service public endpoints; it does not create a private IP for the service. Configure endpoint policies and service-side access rules as supported. Choose based on isolation, client locations, name resolution and operational requirements, not the word “private” alone.

Deliverable: compare both patterns with source address, destination address, DNS answer and service authorization. Keep data-plane permission separate from network reachability.

## Stage 5: network security

An **NSG (network security group)** contains rules permitting or denying network flows at a subnet or network-interface boundary. A network interface connects a resource such as a VM to the network. An **ASG (application security group)** groups participating VM network interfaces by application role so that rules can name a role such as `web` or `database` instead of maintaining every IP address manually. An ASG does not itself permit or block anything; an NSG rule can use it.

For example, within one VNet the web tier must contact the database tier on TCP port 1433, but other sources must not. A simplified policy is “allow source ASG `web` → destination ASG `database`, TCP 1433” followed by “deny other traffic to the database tier.” The first rule expresses the necessary dependency; the second prevents a broadly reachable database. Lower-priority-number rules evaluate first: an overly broad earlier allow can defeat a later deny. Real validation must consider effective rules at every applicable subnet/interface boundary and existing connection state. Adding a newly approved web VM in that VNet to the web ASG can make it match the intended rule without adding a fresh IP-specific rule.

Use VNet flow logs and IP flow verification as appropriate evidence; do not casually reproduce retired NSG-flow-log instructions.

Azure Firewall adds managed network/application filtering; select SKU, deployment topology, rules and Firewall Manager policies. A secured Virtual WAN hub integrates centralized inspection. A **WAF (Web Application Firewall)** inspects supported HTTP web requests using managed/custom rules and a configured policy. Here WAF means a filtering control, not the Well-Architected Framework.

**Choose by the question:** an NSG can restrict which sources reach a web server's TCP port 443, but an allowed HTTPS connection can still contain a malicious web request. A properly placed Web Application Firewall on supported HTTP delivery services adds application-request inspection; it does not automatically fix the application's authorization logic. For centralized outbound inspection across multiple networks, consider the routing and policy role of Azure Firewall instead of treating a web-only WAF as a general network firewall. These controls can be layered because they answer different questions.

In WAF **detection mode**, matched requests are logged rather than blocked by the WAF policy; **prevention mode** can block according to applicable rules/actions. A harmless form submission could trigger an overbroad rule. Test synthetic legitimate and invalid requests, inspect the matching rule, and make the narrowest justified adjustment before enforcement; disabling the whole policy discards unrelated protection.

Bastion supports controlled remote administration without requiring a direct public administrative port on each VM. It does not replace strong identity or authorization. Virtual Network Manager security management does not excuse checking effective rules.

## Blueprint-to-teaching map

Version **July 27, 2026**. Rows paraphrase the scope of every subskill group; consult the live bullets for a per-objective evidence ledger.

| Domain / official group | Teaching evidence |
|---|---|
| Core, 25–30%: IP addressing | Stage 1: segmentation, address spaces, VNets, dedicated/shared/delegated service subnets, public/custom prefixes and IP association; addressing sheet |
| Name resolution | Stage 1: VNet DNS settings, public/private zone creation/configuration/linking, Private Resolver; resolution trace |
| Connectivity/routing | Stage 1: chaining/transit, peering, Network Manager, UDR association, tunneling, diagnosis, Route Server, NAT Gateway; both-direction route trace |
| Monitoring | Stage 1: Watcher, Monitor, DDoS, Defender scores/attack paths/resource exploration; diagnostic tree |
| Connectivity, 20–25%: site-to-site | Stage 2: HA/SKU, local/virtual gateways, policy/route VPN, IKE/IPsec, troubleshooting, Extended Network; compatibility sheet |
| Point-to-site | Stage 2: SKU/tunnel/authentication, RADIUS/Entra/client profiles, client diagnosis, Always On/Network Adapter requirements; client path |
| ExpressRoute | Stage 2: models/SKU/tier, HA/DR/cross-region, Global Reach/FastPath/Direct, peerings/gateway/circuit, advertisements, encryption/BFD, diagnosis; failure matrix |
| Virtual WAN | Stage 2: SKU, hub/services, gateway types/scale units, hub routing, NVA integration; hub design |
| Delivery, 15–20%: Load Balancer/Traffic Manager | Stage 3: protocol/scope/SKU, public/internal, regional/global, Gateway LB, rules/NAT/SNAT; comparison |
| Application Gateway | Stage 3: capability, autoscale, backends/probes/listeners, rules/HTTP/TLS/rewrites; HTTP path |
| Front Door | Stage 3: tier/origins/routes/endpoints, TLS, caching/acceleration, redirects/rewrites, private origin; global path |
| Private access, 10–15%: Private Link/endpoints | Stage 4: plans, creation/access, service, DNS and on-premises clients; client resolution matrix |
| Service endpoints | Stage 4: selection, creation, policies and access; endpoint comparison |
| Security, 15–20%: NSG | Stage 5: NSG/ASG creation/association/rules, VNet flow logs, IP verification, Bastion, Network Manager; effective-rule worksheet |
| Firewall/Manager | Stage 5: features/SKU/design/deploy/rules/policies/secure hub; inspection path |
| WAF | Stage 5: placement, modes, Front Door/Application Gateway rule sets and policies; benign false-positive tabletop |

### Individual-objective traceability

The official outline has **136 measured-objective bullets** across the 16 groups above. Count only bullets beneath measured subskill headings, excluding audience, summaries and changes. G01 is the first table group; suffixes follow original source order. Every ordinal in an inclusive range maps to the linked stage/artifact. [N2](SOURCES.md) retains the official wording; the index avoids copying the complete syllabus.

| Group / objective identifiers | Teaching / evidence | Primary continuation |
|---|---|---|
| G01.01–G01.10 | [Stage 1](#stage-1-core-infrastructure): addressing/subnet plan | N2, N3, N5 |
| G02.01–G02.07 | [Stage 1](#stage-1-core-infrastructure): DNS trace | N2, N3, N6 |
| G03.01–G03.10 | [Stage 1](#stage-1-core-infrastructure): forward/return routes | N2, N3, N5 |
| G04.01–G04.07 | [Stage 1](#stage-1-core-infrastructure): diagnostic tree | N2, N3 |
| G05.01–G05.09 | [Stage 2](#stage-2-connectivity-services): site-to-site compatibility | N2, N3 |
| G06.01–G06.09 | [Stage 2](#stage-2-connectivity-services): point-to-site client path | N2, N3 |
| G07.01–G07.13 | [Stage 2](#stage-2-connectivity-services): circuit/failure design | N2, N3, N5 |
| G08.01–G08.07 | [Stage 2](#stage-2-connectivity-services): virtual hub design | N2, N3, N5 |
| G09.01–G09.11 | [Stage 3](#stage-3-application-delivery): transport/DNS balancing | N2, N3 |
| G10.01–G10.10 | [Stage 3](#stage-3-application-delivery): regional HTTP path | N2, N3 |
| G11.01–G11.09 | [Stage 3](#stage-3-application-delivery): global HTTP path | N2, N3, N6 |
| G12.01–G12.06 | [Stage 4](#stage-4-private-access): endpoint/client/DNS matrix | N2, N3, N6 |
| G13.01–G13.04 | [Stage 4](#stage-4-private-access): endpoint/policy comparison | N2, N3 |
| G14.01–G14.10 | [Stage 5](#stage-5-network-security): effective-rule worksheet | N2, N3 |
| G15.01–G15.07 | [Stage 5](#stage-5-network-security): inspection/policy path | N2, N3, N5 |
| G16.01–G16.07 | [Stage 5](#stage-5-network-security): WAF false-positive tabletop | N2, N3 |

The index is not a claim that summarized creation/configuration objectives were executed. Every such objective needs real supported configuration/troubleshooting evidence later.

## Worked example and retry

A branch office accesses a private records service. Its browser resolves the service to a public IP; public network access is disabled.

1. Verify the name and DNS answer first. Do not disable the service firewall to “fix” reachability.
2. Plan private DNS resolution from branch through the approved forwarding/resolver path to the endpoint's private address.
3. Check VPN/ExpressRoute route advertisement, return path and security policy to that address.
4. Verify application authorization separately. Success at the network layer does not grant records access.

**Retry:** DNS now returns the correct private IP, but only one branch fails. Stop changing global DNS. Compare the failing branch's overlapping address space, effective routes, tunnel state and firewall decisions against a working branch. If the branch overlaps the endpoint network, correct addressing or evaluate a deliberately supported translation design.

**Question:** will VNet peering A–B and B–C necessarily allow A–C? **Explained answer:** no. Peering is not automatically transitive; explicitly design and validate transit/forwarding and both return paths.

## Revision and readiness

At session end redraw a successful and failed path. Next session, a week later and a month later, retrieve subnet arithmetic, DNS versus route, service versus private endpoint, and TCP versus HTTP balancing. If wrong, return to that local stage. Read one official group per session or split it; no calendar guarantees competence.

Portfolio: address plan, DNS trace, hybrid compatibility sheet, ingress/egress design, security rules, failure matrix and explained changed-condition retry. Record “paper simulation” separately from “configured and diagnosed.” Official current practice assessment errors should lead to a written causal explanation, not memorized answers.

Safe no-spend option: paper packet traces, synthetic addresses and an existing editor. No deployed gateways, public IPs, DDoS plans, firewalls, circuits, probes or trials are needed. Real configuration is separate authorized work with product limits, permissions and costs reviewed first; budget alerts are not hard spending stops.
