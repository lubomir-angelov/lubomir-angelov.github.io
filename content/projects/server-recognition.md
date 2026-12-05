Title: Product recognition on a server
Organization: Schwarz Digits
Category: Computer vision
Track: Enterprise
Stage: PoC
Status: Proof of concept
Summary: A server-hosted recognition backend let me exercise the vision pipeline independently of a headset or cart.
Visual: prototype

## Isolating the recognition step
The input was product imagery and the task was to identify the product on a server. The other prototypes added an interaction around that task, selecting an object through a headset or recognizing products for self-checkout.
## What I implemented
I set up and optimized the server and implemented the recognition backend. Across the prototype family, the stack included Python, PyTorch, segmentation models, FAISS and FastAPI. The server provided a separate execution target from the Android compute unit.
## Why keep a separate prototype?
Separating recognition from the user interface made it possible to examine the backend on its own. The cart and headset then posed their own questions about interaction, device constraints and response time.
## My contribution to the first version
My main contribution to the first product-recognition proof of concept was researching and implementing FAISS for the recognition step. FAISS provided the similarity search used to look up candidate products.
