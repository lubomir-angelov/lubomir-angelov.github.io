Title: Checking an agent’s answers against business data
Organization: Hard Rock International
Category: Applied AI
Track: Enterprise
Status: Production system
Summary: A reporting agent queries Ticketmaster and backend APIs, then gives a human reviewer an Excel or PDF report.
Visual: feedback

## The product
I contributed to a live reporting agent used by casino teams working with Ticketmaster data. The agent calls backend APIs to gather the requested information and produces a file that a person reviews.
## Checking the numbers
The team evaluates user queries and agent calls. Predefined semantic views supply the business definitions against which we check the returned data. We also use an LLM judge as part of the evaluation.
## What I take from the work
A reporting agent can choose the right tool and still answer the wrong business question. Tracing its calls makes the route to an answer inspectable. Comparing the final values with the semantic view tests whether that route produced the intended result.
