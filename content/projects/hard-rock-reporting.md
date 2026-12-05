Title: Checking an agent’s answers against business data
Organization: Hard Rock International
Category: Applied AI
Track: Enterprise
Stage: Production
Status: Production system
Summary: A reporting agent answers questions over ticketing-system data and backend APIs, then gives a human reviewer an Excel or PDF report.
Visual: feedback

## The product
Casino teams use a live reporting agent to ask questions about ticketing-system data. The agent calls backend APIs to gather the requested information and produces a file that a person reviews.
## My part
I worked mainly on the proof of concept on Snowflake, where the agent first ran over the warehouse data, and on the CI/CD that carries it to production. The pipeline deploys with workload identity rather than stored credentials, and it applies the agent’s role changes and runs its tests on every release. Access to the data is scoped per property, so a team only sees the data it is entitled to.
## Checking the numbers
The team evaluates user queries and agent calls in layers of tests. Predefined semantic views supply the business definitions against which the returned data is checked. An LLM judge was added to the evaluation later.
## What I take from the work
A reporting agent can choose the right tool and still answer the wrong business question. Tracing its calls makes the route to an answer inspectable. Comparing the final values with the semantic view tests whether that route produced the intended result.
