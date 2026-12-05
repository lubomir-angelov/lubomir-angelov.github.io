Title: Hard Rock’s unified data platform
Organization: Hard Rock International
Category: Platforms
Track: Enterprise
Stage: Production
Status: Platform engineering
Summary: A private-by-default Azure analytics and ML platform connecting Snowflake and Databricks across five stages. I led the architecture and built the private Databricks environment in-house, in place of a $200k, six-month external consultancy engagement.
Visual: platform

## The scope
Hard Rock’s data and AI teams needed one platform for analytics, machine learning and AI agents across gaming, hotels and retail. Snowflake held the warehouse; Databricks would carry distributed training, ML operations and model serving. I drove the design of the Databricks analytics environment on Azure and led its DevOps build, working with information security, networking and operations on how the platform would be deployed and run.
## Architecture
- Five stages, sandbox, development, integration, user acceptance and production, each in its own subscription with its own Terraform workspace and long-lived branch.
- Premium Databricks injected into a private virtual network, with no public IPs and no public access, governed by Unity Catalog.
- ADLS Gen2 storage reachable only with directory identities, key vaults, managed identities, custom RBAC roles and just-in-time privileged access.
- Data Factory with self-hosted integration runtimes on VMs, built from versioned machine images.
- Private connectivity to Snowflake, including a customer-managed-key workflow, and private log analytics.
## Private by default
The platform’s network is a spoke peered into a centrally managed hub. Every service is reached through a private endpoint and private DNS, rules deny by default, and a network security perimeter surrounds the data services. CI pipelines read their secrets from HashiCorp Vault and authenticate to Snowflake with GitHub OIDC rather than stored keys.
## A decision that started in the sandbox
I pushed for the sandbox to use the same virtual-network connectivity pattern as the other environments. Otherwise, a successful sandbox test could tell us very little about whether the same job would reach its data after promotion. We adopted the pattern starting in the sandbox, and feature branches can deploy their own isolated stack there.
## Built in-house
An external consultancy had been engaged to build the private Databricks environment, at about $200k for six months. I built it in-house instead, and the work is visible in the platform's repositories.
## What I built
- The Databricks workspace module and the stage-parameterised Terraform configuration around it, nine local modules that wrap Azure Verified Modules where they exist.
- The machine-image pipeline for the integration-runtime VMs.
- The feature-branch deployment workflow and the separately managed long-lived workspace.
- The monorepo structure, CI/CD and shared Python package for the ML code.
- The CI/CD for the team’s Snowflake-hosted analytics agent, using workload identity, with its role and test changes.
## What the platform enabled
Recommendation and offer models, identity resolution and an analytics agent all run on the same foundation for storage, networking, identity and deployment, so a model moves from sandbox to production along one tested path.
