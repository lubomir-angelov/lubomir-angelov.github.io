Title: Building and operating a multi-tenant AI platform
Organization: Schwarz Digits
Category: Platforms
Track: Enterprise
Stage: Production
Status: Platform engineering
Summary: A self-service Azure platform for ML, AI and big-data teams across a retail group, from Hadoop operations to cloud infrastructure and data delivery for more than 300 applications.
Visual: platform

## From cluster operations to a cloud platform
I started on the group's on-premises big-data estate, operating Hadoop services across nine clusters with more than 300 nodes. From 2020 I worked as an AI platform engineer on its successor: a multi-tenant analytics and ML platform on Azure, used by product teams across the group's retail companies. By the group's count it hosts more than 300 ML, AI and big-data applications. I also helped migrate workloads from Hadoop to the cloud.
## What a project team receives
Each product team is onboarded as a project and gets an isolated environment in three stages, development, quality assurance and production, each with its own infrastructure.
- A Databricks workspace per stage with MLflow, Unity Catalog with one catalog per project and stage, and access to a shared feature store.
- A namespace on a shared, private Kubernetes cluster per stage, with GPU node pools, resource quotas and the strictest pod-security level.
- Airflow for orchestration, plus storage, a key vault, PostgreSQL and a log workspace.
- Optional access to the central Snowflake warehouse, event streams and other data sources.
- APIs exposed through an ingress and an OAuth2 proxy that checks the caller's directory groups.
- Reader, contributor, admin and API groups per project and stage, a service principal and managed identity per project, workload identity on Kubernetes and secrets kept only in the key vault.
## Onboarding by template
New projects start from a template repository with working Airflow, Databricks, Kubernetes job and API examples, monitoring workbooks and layered per-stage configuration. Its test pipeline runs unit tests and code-quality and vulnerability scans, deploys everything into a temporary environment, runs integration tests there and tears it down. Promotion to the higher stages requires approvals and branch control.
## My part: infrastructure as code and automated checks
Over about 114 commits to the platform's infrastructure repository, I:
- wrote the first Kubernetes deployment templates: a private cluster with authorised IP ranges, node pools and monitoring;
- unified role-based access control for storage, and set up log workspaces for every subscription with analytics on network flow logs;
- built the per-project Airflow deployment with Helm and namespace quotas;
- split the housekeeping pipelines, moved pipeline tasks from PowerShell to Bash, and onboarded several projects.

I also worked on the platform's housekeeping tool, a containerised Python CLI that runs on the cluster. I moved its user synchronisation to Microsoft Graph, made it run in parallel, and added automated tests for network restrictions and storage access. Further tests ran real Databricks and Airflow jobs after each deployment, because a successful infrastructure deployment can still leave dependencies untested.
## Running it
Monitoring combined Azure log analytics, workbooks and alerts with Splunk, plus automated cost monitoring. Outbound traffic went through a firewall allow-list, and build agents were locked down.
## Data delivery at scale
In a later role I operated approximately 300 existing ETL pipelines and supported access and delivery for five data products. I contributed to the team's shared Python framework for data jobs and implemented an Apigee-to-Databricks ingestion job that colleagues could reuse as a template.
