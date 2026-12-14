# Evidence — Microsoft Certified: Azure for SAP Workloads Specialty

Research cutoff: **2026-12-13**. Public first-party pages fetched; no personal credential or live lab was inspected.

## Source register

- [Official credential](https://learn.microsoft.com/en-us/credentials/certifications/azure-for-sap-workloads-specialty/): identity, overview, requirements and assessment presentation.
- [Official study/assessment guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120): measured domains and task-level objectives.
- [Azure browse](https://learn.microsoft.com/en-us/credentials/browse/?products=azure): discovery only; presence does not prove active status.
- [Local browse evidence](../official-inventory.json): exact filter, count, source dates and objective evidence.

## Mapping contract

The roadmap teaching order is credential-specific. Every weighted domain and its child objectives below must be reviewed; passing one synthetic scenario does not cover all bullets. Use the official guide links/resources under each domain for deeper study. The map records the fetched version, including future-effective headings where disclosed.

Local competency sequence: Understand the SAP workload before Azure sizing → Assess and sequence the migration → Design supported SAP infrastructure → Separate high availability from disaster recovery → Operate and recover the complete SAP service.

| Official weighted domain | Local competency numbers |
|---|---|
| Migrate SAP workloads to Azure (25-30%) | 2 |
| Design and implement an infrastructure to support SAP workloads on Azure (25-30%) | 1, 3 |
| Design and implement high availability and disaster recovery (HADR) (20-25%) | 4 |
| Maintain SAP workloads on Azure (20-25%) | 5 |

Fetched blueprint heading: **Skills measured as of January 12, 2027**.

## Official objective map

### Audience profile

As a candidate for this exam, you’re an architect or engineer who designs and manages the SAP landscape on Azure. Your responsibilities include:

- Implementing industry-specific standards for migrations and integrations.
- Ensuring the sustained operation of an SAP solution within the Azure environment.

You recommend services and adjust resources as appropriate for optimal:

- Resiliency
- Performance
- Scale
- Provisioning
- Size
- Monitoring

You partner with cloud administrators, cloud database administrators, and clients to implement solutions, including RISE with SAP. You manage SAP infrastructure by using:

- The Azure portal
- Microsoft Marketplace
- Azure Resource Manager and Bicep templates

You should have extensive experience and knowledge of the SAP applications and databases including:

- SAP High-performance Analytic Appliance (HANA)
- SAP Business Suite
- SAP NetWeaver

You should also have experience with virtualization, cloud infrastructure, storage structures, high availability, backup, disaster recovery, data protection, and networking.

**For this exam, we strongly recommend that candidates have an Azure Administrator Associate certification.**

### Skills at a glance

- Migrate SAP workloads to Azure (25-30%)
- Design and implement an infrastructure to support SAP workloads on Azure (25-30%)
- Design and implement high availability and disaster recovery (HADR) (20-25%)
- Maintain SAP workloads on Azure (20-25%)

### Migrate SAP workloads to Azure (25-30%)

#### Identify requirements for target infrastructure

- Estimate target sizing for SAP workloads
- Identify supported scenarios for SAP deployments on Azure
- Identify compute, storage, and network requirements for SAP workloads
- Assess constraints imposed by subscription models and quota limits
- Identify software licensing requirements for target workloads
- Identify cost implications for target workloads
- Specify an Azure support plan for the target infrastructure
- Choose between lift and shift, lift-shift-migrate, and lift-shift-migrate to HANA
- Choose an appropriate SAP workload migration strategy and tools

#### Design and implement an Azure environment to support SAP workloads

- Design and implement authorization and access control for SAP workloads
- Design and implement governance and compliance by using Azure Policy
- Design and implement authentication for SAP workloads
- Design and implement authentication for SAP software as a service (SaaS) applications
- Design and implement a management hierarchy, including management groups, subscriptions, and resource groups
- Design Azure landing zones for SAP

#### Design and implement integration with RISE with SAP

- Design networking for RISE with SAP
- Implement networking for RISE with SAP
- Design and implement Azure compute, network, and storage services with RISE with SAP
- Design and implement integration of data management services such as data archiving
- Design and implement integration of identity and security services with RISE with SAP

### Design and implement an infrastructure to support SAP workloads on Azure (25-30%)

#### Design and implement a compute solution for SAP workloads

- Choose an SAP-certified Azure virtual machine for a given SAP workload
- Configure the Azure VM extension for SAP solutions
- Deploy an operating system by using a Microsoft Marketplace image
- Create a custom image and deploy it to an Azure virtual machine
- Automate a deployment of Azure virtual machines by using IaC, including Bicep and Azure Resource Manager (ARM) templates
- Automate a deployment by using the SAP Deployment Automation Framework
- Automate a deployment by using Azure Center for SAP solutions

#### Design and implement networking for SAP on Azure virtual machines

- Design and implement virtual networks and subnets
- Implement Accelerated Networking for Azure virtual machines
- Design and configure proximity placement groups
- Design networking to meet SAP workload latency requirements
- Design and implement network flow control
- Design and implement network security
- Design and implement service endpoints and private endpoints for Azure Storage
- Design name resolution for integration with Azure DNS
- Design and configure ExpressRoute for hybrid connectivity

#### Design and implement a storage solution for SAP on Azure virtual machines

- Choose a storage type
- Specify when to use disk striping and simple volumes
- Design for storage security considerations
- Design and implement data protection
- Design and implement caching for disks
- Configure Write Accelerator
- Configure encryption for storage, disks, and data
- Design and implement volumes by using Azure NetApp Files
- Design and implement volumes by using Azure Files

### Design and implement high availability and disaster recovery (HADR) (20-25%)

#### Design and implement a high availability solution for SAP on Azure virtual machines

- Design for service-level agreement (SLA) considerations
- Design and deploy SAP workloads into availability sets and availability zones
- Design and implement load balancing for high availability
- Configure clustering for HANA and SAP Central Services (SCS)
- Configure clustering for SQL
- Configure Pacemaker and STONITH
- Configure an Azure fence agent or STONITH Block Device (SBD)
- Design and configure storage-level replication for SAP workloads
- Configure restart of SAP systems, instances, and HANA databases

#### Design and implement a disaster recovery solution for SAP on Azure virtual machines

- Design and implement an Azure Site Recovery strategy for an SAP infrastructure
- Design a disaster recovery solution with regional considerations
- Specify network configurations for disaster recovery
- Design a backup strategy to meet SLA requirements
- Implement policies for backups and snapshots
- Configure and validate snapshots and backups for SAP workloads
- Perform backup and restore
- Test disaster recovery

### Maintain SAP workloads on Azure (20-25%)

#### Optimize performance and costs

- Optimize performance and costs for an SAP workload by using Azure Advisor recommendations
- Analyze and optimize network performance
- Optimize costs by using Azure Savings Plans or Reserved Instances for SAP virtual machines
- Optimize performance and costs by resizing Azure virtual machines
- Optimize storage costs
- Optimize data performance by using archiving
- Optimize performance and costs of SAP application servers and databases

#### Monitor and maintain SAP on Azure

- Monitor Azure virtual machines by using Azure Monitor
- Monitor high availability by using Azure Monitor
- Monitor storage by using Azure Monitor
- Monitor networking by using Azure Monitor and Azure Network Watcher
- Configure Azure Monitor for SAP solutions
- Manage backups by using Azure Backup
- Start and stop SAP systems by using Azure Center for SAP solutions
- Manage virtual instances by using Azure Center for SAP solutions
- Implement the SAP Landscape Management (LaMa) connector for Azure

## Evidence limits

No fees, taxes, waivers, checkout, regional appointments, lab launch, model entitlement or booking readiness researched. Dynamic page text such as 'Congratulations' is a generic signed-out UI placeholder, not evidence that this learner earned the credential. References and synthetic checks do not establish hands-on proficiency. Recheck the issuer before an assessment.
