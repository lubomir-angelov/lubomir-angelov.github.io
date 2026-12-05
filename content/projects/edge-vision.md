Title: Computer vision at the retail edge
Organization: Schwarz Digits
Category: Computer vision
Track: Enterprise
Stage: Production
Status: Production system
Summary: As AI product engineer for computer vision, I owned CI/CD for every microservice and the shared library behind models running on about 100 edge devices. Training data preparation went from ten hours to one.
Visual: edge

## The role
From 2023 to 2024 I worked as an AI product engineer in the group's computer vision team. Its models ran on about 100 retail edge devices. I was mainly responsible for the CI/CD of all the team's microservices and of the shared library they were built on, and I worked across preprocessing, training jobs and inference deployment.
## The bottleneck was in the execution model
The preprocessing code started life on engineers' laptops. On Databricks, Python lists and loops still ran on the Spark driver. The team had a cluster, but the workers had little of the expensive work to do. I rewrote preprocessing in PySpark so the workers could share the workload, and automated deployment of the processing and training jobs. The job that had taken ten hours finished in about one.
## From a distributed monolith to microservices
The inference side was a set of tightly coupled services that had to change and ship together. I helped turn this distributed monolith into independently deployable microservices built on a common shared library, and owned the CI/CD for both: the library's releases and the build, test and deployment of every service that depends on it.
## One build for every target
The services target several hardware platforms, including ARM and x86. I unified the containerisation of inference apps across those platforms, with ONNX Runtime for inference. I also removed privileged pod access on the shared K3s clusters and on the edge devices.
| Measure | Before | After |
| --- | --- | --- |
| Training-data preprocessing | 10 hours | about 1 hour |
| Container build for inference apps | 2–3 hours | 30–40 minutes |
| Feature lead time to production | 2–3 days | a few hours |
## Why CI/CD was the product
With many services, two architectures and a fleet of devices, the release path decides how fast a model improvement reaches a store. Owning that path, from the shared library to the device rollout, is what turned days of coordinated releases into a change that could reach production in hours.
