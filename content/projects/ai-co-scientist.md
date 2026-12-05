Title: A local AI Co-Scientist
Organization: Independent engineering
Category: Applied AI
Track: Scientific
Status: Working prototype
Summary: A research assistant that runs entirely on one GPU. It has read, remembered and voiced a corpus of 41 photonics papers, and keeps every extracted fact tied to its source.
Visual: feedback

## The research problem
I wanted an assistant that could work with technical papers and keep the evidence behind the facts it extracted. A useful answer should lead back to a source document and the passage supporting it. It also had to run on consumer hardware, so that unpublished work never leaves the machine.
## The services
The system is a set of Python services with shared Pydantic contracts for documents, pages, blocks and extracted facts. Everything runs locally on a single RTX 5090 with 32 GB of memory.
| Service | Role |
| --- | --- |
| Language model | Qwen3.8-27B served by llama.cpp with a 262k-token context, behind an authenticated OpenAI-compatible gateway |
| OCR | DeepSeek-OCR extraction, a GPU-free document reader, and an MCP server that exposes OCR to agents |
| Memory | A temporal knowledge graph, Graphiti on FalkorDB, with embeddings on the CPU |
| Voice | Kokoro-82M text-to-speech and faster-whisper speech-to-text |
| Agent | Planner, executor and solver with typed tool wrappers, time, step and token budgets, and a two-phase paper ingest |
## The first corpus: 41 photonics papers
The first real workload was a corpus of 41 papers on integrated photonics, photonic computing and quantum photonics, mostly published in 2025 and 2026. Every paper went through every stage with zero failures.
| Measure | Result |
| --- | --- |
| Papers processed | 41 of 41, 421 pages |
| OCR | 7.0 GPU hours, about 60 s per page |
| Knowledge graph | 757 episodes and 10,693 entities, about 261 entities per paper |
| Graph ingest | 25.6 hours, about 219 s per page, slowing as the graph grows |
| Audio | 27.8 hours in 395 sections, 0.80 GB of MP3 |
| Speech synthesis | 13.7 minutes of compute, about 121× faster than real time |
| Engineering | 470 unit tests passing across 6 services, 8,884 lines of service code and 6,659 lines of tests |
## Listening to papers
The voice service turns each paper into a spoken script. Tables, figures, display equations and captions are dropped by OCR block type, so what is read aloud is the argument of the paper. Rendering all 41 papers took 51 minutes of wall time, about 41 minutes of audio per paper on average.
## What is still open
The agent cannot yet answer questions against this memory end to end: its HTTP entrypoint is the next piece of work, together with wiring memory search into the planner and an end-to-end check from question to cited answer. About 89 more papers are waiting to be ingested, roughly 15 hours of OCR and two to four days of graph ingest at the measured rates. Contradiction detection still relies on the model’s judgement rather than a rule, and undated papers need a date policy so that as-of queries stay correct.
