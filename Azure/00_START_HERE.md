# Start from zero: your first Azure learning session

[Azure catalogue](README.md) | [Revision system](REVISION_SYSTEM.md)

The [dated complete inventory](INVENTORY.md) separates certifications from
Applied Skills and historical material. Start with this foundation rather than
treating every row as a compulsory exam. Current developer and AI-app routes
are [AI-200](AI200/README.md) and [AI-103](AI103/README.md), each in its own folder.

You need only a browser and somewhere to write. Do not create a paid account or
book an exam yet. This chapter gives you the words and first exercise needed to
start [AZ-900](AZ900/README.md), even if "cloud" currently means nothing to you.

## Your first action

Write this question at the top of a page:

> A small bookshop wants a website. What must exist for a customer to open that
> website, and who will look after it?

Spend two minutes making your best guess. Being unable to answer is the
starting point, not a failure. Read sections 1-4 below, draw the picture in
section 5, and try the question again before opening another roadmap.

## 1. The computer behind a website

A **program** is a set of instructions a computer follows. An **application**
is software made to do a job, such as a shopping website. Its **code** is the
written instructions developers change.

A **server** is a computer, or a running program on one, that answers requests
from other computers. Your browser is a **client**: it asks the bookshop server
for a page. A **request** is that message; a **response** is the reply. A server
does not have to be a particular shape of physical computer.

The application needs **compute**, meaning processing capacity to run its
instructions, and **storage**, meaning somewhere to retain information. A
**database** is an organised store designed to query and update data, such as
book titles and stock counts. **Networking** connects computers so messages can
travel between them.

The shop must also control **identity**, meaning who a person or program is,
and **permissions**, meaning what that identity may do. A customer who may read
a book listing must not automatically be allowed to change every price.
A **scope** is the set of things a permission or setting applies to: one
resource, for example, rather than everything in a subscription.

## 2. What changes when you use a cloud?

Without a cloud provider, the shop might buy computers and arrange their power,
cooling, networking, and maintenance. With **cloud computing**, it uses computing
services supplied by another organisation over a network. Microsoft Azure is
one such platform. [SH-01](SOURCES.md#sh-01)

Renting an apartment is a helpful starting analogy: you use space without
building the whole building. It stops matching when you consider software
security, data access, or billing rules. A cloud service does not automatically
protect every application setting or make every outage someone else's problem.

A **resource** is an instance of an Azure service you manage, such as one
storage account. A **service** is the capability offered; a resource is a
particular configured instance of it. Learning what a resource is does not
require creating one.

Cloud pricing is often based on usage. Different products can charge for
different things: running time, capacity kept, data transferred, requests, or
licences. "I am not using it right now" is not a reliable way to know that a
resource costs nothing. [SH-03](SOURCES.md#sh-03)

## 3. Who looks after what?

Responsibility changes with the kind of service you choose:

| Model | Plain meaning | Example responsibility you keep |
|---|---|---|
| Infrastructure as a Service, or IaaS | Rent computing building blocks, such as a virtual machine | For a typical virtual machine, maintain the guest operating system and your application |
| Platform as a Service, or PaaS | Use a managed platform to run your application | Maintain your code, access decisions, data, and service configuration |
| Software as a Service, or SaaS | Use a ready-made application | Manage your account access and permitted use of your data |

A **virtual machine**, often shortened to VM, is a software-defined computer
running on a physical host. An **operating system** is the basic software that
manages a computer, such as Windows or Linux.

**Managed** does not mean "no responsibility." It means the provider handles
specified layers of a service. Read the service's own shared-responsibility
boundary rather than assuming this simple comparison covers every product.
The [official introductory module](https://learn.microsoft.com/training/modules/describe-cloud-compute/)
explains the models in more detail. [SH-01](SOURCES.md#sh-01)

Pause: if the shop moves its application to a managed platform, can it stop
checking whether customers can edit other people's orders? Try answering before
reading [answer START-A1](#start-a1).

## 4. Where things belong in Azure

A **region** is a geographic area containing Azure datacentres. A **datacentre**
is a facility containing computing equipment. An **availability zone** is a
physically separate grouping of one or more datacentres within a region that
supports zones. Availability and service features differ by region.

A **subscription** is an Azure management and billing boundary for resources.
A **resource group** is a management container for related resources, commonly
chosen to share a lifecycle. It is not a physical room or the same thing as a
region. A resource group has a location for its metadata; resources inside it
can have different supported locations. [SH-02](SOURCES.md#sh-02)

**Microsoft Entra ID** manages identities and access capabilities. A **tenant**
is an organisation's instance of that directory service, not another name for
a subscription. **Authentication** asks "who are you?"; **authorisation** asks
"are you allowed to do this?" The **Azure portal** is a browser interface for
managing Azure; it is not Azure itself.

For now, remember this picture. The administration roadmap explains the
details and exceptions when you need them.

```mermaid
flowchart TD
    T["Microsoft Entra tenant: directory of identities"]
    S["Azure subscription: management and billing boundary"]
    R["Resource group: related resources managed together"]
    C["Application compute resource"]
    D["Data storage resource"]
    T -->|"subscription trusts this directory"| S
    S -->|"contains"| R
    R -->|"contains"| C
    R -->|"contains"| D
```

*Figure START-01: separate the directory that identifies people from the
subscription and resource containers. This is a learning model, not an
instruction to create resources or a complete Azure hierarchy.*

Text alternative: a subscription trusts a directory for identities and
contains resource groups; those groups contain resources. A directory can be
associated with multiple subscriptions. Where the application runs is a
different question from which identity may manage it.

## 5. Work the bookshop example

Assume the shop only needs an information page and a catalogue, not payments.
Keep all customer information fictional.

1. Draw a customer browser sending a request to an application.
2. Draw the application reading book data from storage.
3. Label the compute, storage, and network connection.
4. Add an administrator who can change the application's configuration. Draw
   that access separately from the customer's page request.
5. Say who must prevent an ordinary customer from changing the catalogue.

**Expected result:** two different flows: using the application, and managing
it. The application still needs appropriate data-access rules even if Microsoft
manages the physical machines. You have not yet selected a specific service or
proved that a deployed application is secure.

**Changed-condition retry:** the shop now handles card payments. Does your
diagram alone show that it meets payment-security obligations? No. You must
identify the data, applicable obligations, access boundaries, and a suitable
payment-provider design. Do not handle real card data in a learning lab.

**Common wrong turn:** "Azure takes care of security, so customers need no
access checks." That confuses physical/platform responsibility with application
authorisation. Another wrong turn is assuming the subscription owner is
automatically an ordinary customer's application account.

## 6. Choose the safe practice lane

**Default: reading and paper exercises.** You can begin without any Azure
account. Module completion, sign-in requirements, and optional exercises vary;
a Learn page is not a promise of a free, currently available hosted sandbox.

**Optional: your own authorised training subscription.** Before creating
anything, identify its owner, billing offer, spending authority, and allowed
services. Do not use an employer's production subscription for practice.
Never paste passwords, access keys, tokens, real customer data, or connection
strings into notes, public repositories, or AI prompts.

Before any optional paid lab:

1. Read the lab's prerequisites, service pricing, regional availability, and
   cleanup instructions. Work out what is chargeable before choosing Create.
2. Use a uniquely named, disposable lab resource group containing only lab
   resources. Record every extra resource created outside it.
3. If permitted, configure a budget and alerts at the correct scope. **A budget
   is an alarm, not a spending cap.** It does not stop consumption; cost data
   and notifications are delayed. [SH-04](SOURCES.md#sh-04)
4. Define the expected observation and a stop condition. If permissions,
   quotas (limits on how much of a service you may use), or availability block
   the lab, use its paper alternative rather
   than buying an upgrade or weakening security just to finish a step.
5. Inspect and delete only your disposable lab resources when finished. Before
   deleting a resource group, confirm its exact name and contents: deletion
   can destroy everything in that group. Review related external resources
   and later cost records. Deletion does not erase charges already incurred.

An eligible free-account offer has specific credit, time, and service-quantity
limits. Eligibility is not guaranteed. Upgrading can permit pay-as-you-go
charges. Do not assume a stopped VM, a free tier, a small budget, or exhausted
credit in a different subscription is a universal no-charge safeguard.
[SH-03](SOURCES.md#sh-03)

These are instructions for a reader who chooses to practise. No Azure resource
has been created or validated as part of writing this guide.

## 7. Check before moving on

Close the page. Answer these without copying:

<a id="start-q1"></a>
**START-Q1.** What are the three capabilities the bookshop uses to run its
website and retain its data? [Check](#start-a2).

<a id="start-q2"></a>
**START-Q2.** Can a person be signed in but still be refused permission to
delete a resource? Explain the two questions Azure is answering.
[Check](#start-a3).

<a id="start-q3"></a>
**START-Q3.** Would a budget of ten units of your billing currency make it
impossible to spend eleven? [Check](#start-a4).

<a id="start-q4"></a>
**START-Q4.** A resource group's metadata is in one region. Must every resource
in the group run in that region? [Check](#start-a5).

If you cannot explain an answer, revisit just the matching section and try a
new version of the question. Start [AZ-900](AZ900/README.md) when you can
explain these ideas, not when you have memorised the wording.

## Answers: attempt first

<a id="start-a1"></a>
**START-A1.** No. A managed platform can handle more infrastructure work, but
the shop still has to design and configure appropriate application access.
Return to [the pause in section 3](#3-who-looks-after-what).

<a id="start-a2"></a>
**START-A2.** Compute runs the instructions, storage retains information, and
networking carries messages. A database is one way to organise stored data,
not a replacement for compute and networking. [Return to START-Q1](#start-q1).

<a id="start-a3"></a>
**START-A3.** Yes. Authentication establishes identity; authorisation checks
whether that identity has the required permission in the relevant scope.
Signing in is not permission to do everything. [Return to START-Q2](#start-q2).

<a id="start-a4"></a>
**START-A4.** No. The budget can trigger notifications; it does not stop
resources, and its cost information is delayed. Use the reading-only lane if
you cannot accept any spending risk. [Return to START-Q3](#start-q3).

<a id="start-a5"></a>
**START-A5.** No. Resource-group membership and resource location are distinct.
The specific service and region must support the configuration.
[Return to START-Q4](#start-q4).

## Next session, including after a long break

Before reading new material, redraw the bookshop's two flows and answer
START-Q2 and START-Q3 without notes. If that is difficult, reread the short
definitions above instead of restarting the whole course. Then use
[AZ-900's first stage](AZ900/ROADMAP.md) and the
[revision system](REVISION_SYSTEM.md).
