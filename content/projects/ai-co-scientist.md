Title: A local AI Co-Scientist
Organization: Independent engineering
Category: Applied AI
Track: Scientific
Status: Working prototype
Summary: A local research assistant gives an LLM access to document parsing, research memory and tools through explicit service contracts.
Visual: feedback

## The research problem
I wanted an assistant that could work with technical papers and keep the evidence behind the facts it extracted. A useful answer should lead back to a source document and the passage supporting it.
## What I built
I developed Python services for orchestration, OCR and research memory. Their shared Pydantic contracts represent sections, tables and extracted facts, including the source document, evidence span and conditions under which a fact holds. The orchestrator uses a planner and executor, with configurable time, step and token budgets.
## Running models locally
I integrated Qwen models served with llama.cpp through an OpenAI-compatible interface. Local inference let me exercise the same service contracts with different quantized models while working within GPU memory limits. The platform remains an independent engineering project.
