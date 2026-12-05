Title: Designing a real-time recommendation engine
Organization: Hard Rock International
Category: Applied AI
Track: Enterprise
Stage: Production
Status: Architecture and platform
Summary: An event-driven design for personalised recommendations across gaming, hotels and shopping, targeting responses under 100 ms at more than ten million recommendations a day.
Visual: feedback

## The brief
Guests interact with Hard Rock across casinos, hotels and retail. The goal was one recommendation capability that could personalise offers in all three, react to events as they happen and answer within an interactive latency budget. I wrote the high-level design and drove the decision records that turned it into a platform.
## Design targets
| Target | Value |
| --- | --- |
| End-to-end response | under 100 ms |
| Candidate retrieval | under 50 ms |
| Online feature or embedding lookup | under 5 ms |
| Volume | more than 10 million recommendations a day |
| Availability | 99.9 % |
| Retraining | nightly |
## First design: assemble the best parts
The first design streamed events through Kafka into a Feast feature store, with Redis online and Snowflake offline, trained on Databricks with MLflow and served from Kubernetes or serverless endpoints, with a vector database as an option. A technology evaluation kept that core and recorded where managed alternatives, serverless endpoints and Event Hubs, could replace Kubernetes and Kafka.
## Choosing where models are trained
A comparison of Databricks with Azure Machine Learning recommended Databricks, because it handles distributed GPU and Spark training and integrates natively with Snowflake. A separate evaluation of Snowflake against Databricks as the ML platform, scored on six criteria, came out four to three for Databricks: Snowflake was faster at data processing and training, while Databricks won on serving latency, throughput and the maturity of its ML operations.
## The platform design
The final design moved to Databricks-native components. A two-tower model embeds items and users. Item embeddings are indexed in Databricks Vector Search, the user tower runs on Model Serving, and Redis caches embeddings for the hot path. The design budgets 50 ms for retrieval and 100 ms for the full response; these are targets, not measured production figures.
## The models
The team trained a TorchRec two-tower recommender on GPUs, with streamed training data, Ray for tuning and MLflow for tracking and the model registry, against an ALS baseline. For offers, a multi-treatment uplift model estimates which offer changes a guest’s behaviour rather than who would have converted anyway. My contribution on this side was the shared package, repository structure and CI/CD that every model is built and released through.
