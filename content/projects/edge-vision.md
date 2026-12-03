Title: Computer vision at the retail edge
Organization: Schwarz Digits
Category: Computer vision
Track: Enterprise
Status: Production system
Summary: A vision pipeline took ten hours to prepare its training data. The work was running on one machine inside a distributed cluster.
Visual: edge

## The bottleneck was in the execution model
The preprocessing code started life on engineers’ laptops. On Databricks, Python lists and loops still ran on the Spark driver. The team had a cluster, but the workers had little of the expensive work to do.
## What I changed
I rewrote preprocessing in PySpark so the workers could share the workload, and automated deployment of the processing and training jobs. The job that had taken ten hours finished in about one.
## Getting a model to the stores
Inference had a different bottleneck. I reworked tightly coupled services on approximately 100 retail edge devices and standardized container builds across target platforms. Build time fell from two to three hours to 30–40 minutes. A feature that previously took two to three days to deploy could reach production in hours.
