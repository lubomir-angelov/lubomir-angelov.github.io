Title: Selecting a product through a headset
Organization: Schwarz Digits
Category: Computer vision
Track: Enterprise
Stage: PoC
Status: Proof of concept
Summary: An augmented-reality prototype let the wearer select one visible object for recognition.
Visual: prototype

## Let the user choose the object
A shelf can contain many products. For the headset prototype, the first interaction was to segment the visible objects. The wearer could then select an object and request its identity.
## What I built
I developed the interactive application with Unity and C#, connecting the selection step to the recognition backend. The headset displayed segmentation in real time. Recognition ran on the selected object after the user clicked it.
## What this prototype tested
The question was whether user selection could make a crowded scene tractable. The companion cart prototype explored a different interaction, where the system needed to recognize items for self-checkout.
## My contribution to the first version
My main contribution to the first product-recognition proof of concept was researching and implementing FAISS for the recognition step. FAISS provided the similarity search used to look up candidate products.
