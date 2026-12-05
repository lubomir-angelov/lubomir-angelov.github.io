Title: CI/CD as the product: lessons from platforms, vision and ML
Organization: Engineering note
Category: Platforms
Status: Deep dive
Summary: Across a multi-tenant AI platform, edge computer vision, a private data platform and my own research code, the release path decided how fast and how safely anything reached production. This is what I learned building it.
Visual: platform

## Why I treat the pipeline as the product
In most of my roles, CI/CD was the part of the system I owned most directly. On a multi-tenant AI platform it was how every project team got a working environment. In edge computer vision it was how a model improvement reached about 100 devices. On a private data platform it was how infrastructure moved through five stages without anyone clicking in a portal. In my research code it is how a benchmark number stays the same number a month later. The pattern is the same everywhere: the speed and safety of a team are bounded by its release path, not by how fast people write code. That matters even more now, when AI tools produce code faster than any team can review it by eye.
## The principles I keep returning to
- Test the thing you will run, where you will run it. A successful deployment is not a successful system.
- Make every environment the same shape. Differences between stages should be parameters, not designs.
- Promote artifacts, do not rebuild them. What passed the tests is what reaches production.
- Keep credentials out of pipelines. Use workload identity and federation wherever the platform allows it.
- Make the right path the easy path. A template, a shared library and a standard pipeline beat a page of guidelines.
- Treat evaluation as a release gate. For models and research results, the test set and the metric are part of the pipeline.
- Record enough to reproduce. Versions, hashes and configs belong next to every result.
## 1. A multi-tenant AI platform: CI/CD as onboarding
At Schwarz Digits I worked as a platform engineer on a multi-tenant analytics and ML platform on Azure that, by the group's count, hosts more than 300 applications. Each project team received an isolated environment in three stages, development, quality assurance and production, each with Databricks, a Kubernetes namespace, Airflow, storage and a key vault.
The platform's answer to "how do I deploy?" was a template repository with working Airflow, Databricks, Kubernetes job and API examples, and three pipelines: test, deploy and undeploy. The test pipeline is the part I would copy to any platform:
- unit tests, code-quality and vulnerability scans;
- deploy everything into a temporary, isolated environment;
- run integration tests against real services there;
- tear the environment down.

Promotion to quality assurance and production required approvals and branch control. Because every project started from the same template, a platform change could be rolled out once and tested against the same shape everywhere.
On the infrastructure side I wrote much of the infrastructure as code: the first Kubernetes deployment templates, per-project Airflow with Helm and quotas, unified storage access control and log workspaces for every subscription. The lesson that stayed with me came from the post-deployment tests. An infrastructure deployment can succeed and still leave a project unable to reach its storage, its warehouse or its scheduler. So after each deployment we ran real Databricks and Airflow jobs, and automated checks of network restrictions and storage access. A green template deployment is a statement about the infrastructure code; a green job run is a statement about the platform.
The platform's housekeeping tool, a containerised Python CLI for user synchronisation, network checks, secret rotation and cost monitoring, followed the same rule: it had unit, integration and end-to-end tests, and it ran on the platform it maintained.
## 2. Edge computer vision: one shared library, many services, two architectures
In the computer vision team I was mainly responsible for the CI/CD of all the team's microservices and of the shared library they were built on. The starting point was a distributed monolith: tightly coupled services that had to change and ship together, built separately for each hardware platform. A feature took two to three days to reach production, and a container build for an inference app took two to three hours.
What changed:
- The services were split so that each could be built, tested and deployed independently, with the common code in one versioned shared library that has its own release pipeline.
- Container builds for inference apps were unified across hardware platforms, including ARM and x86, with ONNX Runtime for inference.
- Privileged pod access was removed on the shared K3s clusters and on the edge devices, so the release path no longer depended on elevated rights.
- Preprocessing and training jobs were deployed automatically; the preprocessing itself moved from the Spark driver to the workers and went from ten hours to about one.
| Measure | Before | After |
| --- | --- | --- |
| Container build for inference apps | 2–3 hours | 30–40 minutes |
| Feature lead time to production | 2–3 days | a few hours |
| Training-data preprocessing | 10 hours | about 1 hour |
The factory quality-control pipeline, which checks the printed best-before date on each package and was the main quality gate for all three of the team's products, shipped through the same path. That is the point of owning the pipeline for a whole team: a fix to the shared library or the build reaches every product at once, and a quality gate on a production line is only as reliable as the way it is deployed.
The lesson: in a multi-service system, the shared library is the riskiest artifact and the most valuable one. It needs its own versioning, its own tests and a release process that every dependent service can rely on, or it quietly turns the microservices back into a monolith.
## 3. A private data platform: five stages, no public endpoints
At Hard Rock International I led the architecture of a private-by-default Azure analytics and ML platform connecting Snowflake and Databricks, and built its Databricks environment in-house, in place of a $200k, six-month external consultancy engagement. Delivery was the core of that work.
- Five stages, sandbox, development, integration, user acceptance and production, each with its own subscription, Terraform workspace and long-lived branch.
- One stage-parameterised Terraform configuration, with local modules that wrap Azure Verified Modules where they exist.
- Feature branches can deploy their own isolated stack in the sandbox, so infrastructure changes are tested before they touch a shared environment.
- Machine images for the self-hosted integration runtimes are built by their own pipeline, so the VMs are reproducible rather than hand-configured.
- CI secrets come from HashiCorp Vault, Snowflake is reached with GitHub OIDC, and the analytics agent deploys with workload identity: no long-lived keys in the pipelines.
- The ML code lives in a monorepo with a shared Python package and a single CI/CD path that every model is built and released through.
One decision illustrates the "same shape" principle. I pushed for the sandbox to use the same private-network connectivity as every other stage. A sandbox with easier networking would have been faster to set up, but a job that worked there would have told us little about whether it could reach its data after promotion. Matching the networking from the first stage removed a whole class of "works in sandbox" failures.
## 4. Research code: reproducibility as a pipeline stage
My own projects carry the same habits, adapted to science. In the silicon photonics platform, a benchmark suite is a config file that runs the platform's commands into a run directory, which records:
- the config and its hash, the git commit and whether the tree was dirty;
- Python, platform and package versions;
- the SHA-256 of every input file and a fingerprint of every dataset;
- per-stage logs, times, metrics and acceptance results, plus a self-contained HTML report.

A compare command checks that a rerun reproduces every metric within a tolerance of 10⁻⁶; the published acceptance run matched an earlier run with zero differences. Building this exposed a real defect: when stages ran in one process, a layout library's process-wide state changed the GDS file a later stage wrote. Running each stage in its own process restored identical hashes. A reproducibility check that never fails is not checking much.
In the AI ArchaeoTopia thesis the release gate is the evaluation itself. The test set of 249 mounds was frozen and annotated blind, the criteria and threshold were fixed in advance, and the set could be opened only twice: once for the baseline and once for the retrained detector chosen on separate validation sheets. That is CI/CD for a claim rather than for a binary. It stops a model from being tuned until it passes.
The AI Co-Scientist is a set of six local services with per-service environments and 470 unit tests that run without a GPU, so the whole stack can be checked on any machine before the expensive models are loaded.
## What I would set up on day one
- A template repository with a working example of every deployment target, and test, deploy and undeploy pipelines.
- An ephemeral test environment per change, torn down automatically.
- Post-deployment tests that run a real job, not just an infrastructure check.
- One parameterised definition for all stages, and promotion of the same artifact through them.
- Federated or workload identity for every pipeline; secrets only in a vault.
- A versioned shared library with its own release pipeline, and dependents that pin to releases.
- Multi-architecture builds from one pipeline when edge hardware is involved.
- For models: a frozen evaluation set, metrics recorded with the artifact, and a reproducibility check before anything is published.
## The part that does not change with AI
AI tools now produce code faster than any team can review it line by line. That makes the pipeline more important, not less. When code arrives faster than anyone can read it closely, the tests, the environments and the evaluation gates are what decide whether it is correct. Choosing those gates and shaping the codebase so they can be enforced is still engineering work, and it is the part I enjoy most.
