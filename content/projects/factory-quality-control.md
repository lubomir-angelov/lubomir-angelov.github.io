Title: Checking best-before dates on the production line
Organization: Schwarz Digits
Category: Computer vision
Track: Enterprise
Stage: Production
Status: Production system
Summary: The main quality gate for all three of the team's products: a pipeline that reads the printed best-before date on each package and checks that it is present, correctly placed, readable and in the expected format.
Visual: edge

## The task
On a packaging line, a missing, smeared or misplaced best-before date is a product defect. The pipeline watches a live camera stream and decides, per package, whether the printed date passes: it must be present, in the right place, readable and in the expected format. It served as the main quality gate for all three of the team's products.
## A detector first, then OCR
camera stream → frame extraction → preprocessing → YOLOv7 detector → crop the date region → EasyOCR → rule engine → pass or fail.
Running OCR on the full frame was unstable, so the pipeline localises first. YOLOv7, a one-stage detector, finds the small date-print region; OCR then reads only the cropped region; a rule engine checks placement, readability and the date format. Localisation quality directly drives OCR quality, so most of the modelling effort went into robust detection of a small, noisy target.
## Real factory images
Images on the line suffer from blur, glare, low contrast and many near-duplicate frames. I extracted frames quickly with ffmpeg and custom C++, then curated and labelled them by hand, removing duplicates so that near-identical frames could not end up in both training and test data.
## My ownership
- The production ML lifecycle: data flow, preprocessing, training and release.
- Packaging inference with ONNX Runtime.
- Docker images for both ARM and x86 targets.
- CI/CD and deployment reliability, through the same release pipeline and shared library as the team's other edge services.
