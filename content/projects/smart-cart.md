Title: Recognizing products in a shopping cart
Organization: Schwarz Digits
Category: Computer vision
Track: Enterprise
Stage: PoC
Status: Proof of concept
Summary: A self-checkout cart connected product recognition to a working interface for a 20-product catalog.
Visual: prototype

## A deliberately small catalog
I built a cart prototype that recognized 20 products and exposed the result through a self-checkout interface. The limited catalog made it possible to exercise the full interaction, from an image to a product the shopper could see in the cart.
## Where time went
Prototype measurements put segmentation at 0.1–0.5 seconds and recognition at 0.1–1 second, depending on how many objects appeared in the frame. A separate run on the Android compute unit took around four to five seconds to recognize one product. These timings describe different execution conditions.
## The hardware mattered
I implemented the recognition backend on both the Android unit and a server. Testing on the cart exposed the latency a shopper could experience on the target hardware.
## My contribution to the first version
My main contribution to the first product-recognition proof of concept was researching and implementing FAISS for the recognition step. FAISS provided the similarity search used to look up candidate products.
