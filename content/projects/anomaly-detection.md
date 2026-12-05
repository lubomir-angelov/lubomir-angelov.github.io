Title: Closing the feedback loop for anomaly detection
Organization: Schwarz Digits
Category: Applied AI
Track: Enterprise
Stage: Production
Status: Production system
Summary: An alert is useful to model training only if the team can recover what happened after it fired.
Visual: feedback

## From alert to training example
I worked with the users of the anomaly-detection service to define what data it needed to receive and what it should return. I designed and implemented a feedback path using a REST API, Azure Kubernetes Service, Azure Alerts and Splunk.
## Improving the data path
I implemented Spark micro-batch preprocessing. Job execution time was cut in half. The feedback system also gave the team a way to bring reviewed outcomes back into subsequent training cycles.
## The observed result
Over three months the project’s reported model accuracy rose from 86% to 93%. That is a seven-percentage-point change over a period that included both pipeline and training work.
