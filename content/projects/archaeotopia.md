Title: Reading mound symbols on historical maps
Organization: AI ArchaeoTopia · Bulgarian Academy of Sciences
Category: Computer vision
Track: Scientific
Status: Research project
Summary: On a scanned map, a mound can resemble an elevation mark, a grid crossing or a pencil annotation. A detector and a promptable segmenter now find 90 % of them on sheets the models never saw.
Visual: maps

## From cartographic convention to training labels
My background in archaeology helped me define the unit of interest, the printed symbol that records a mound. A correct detection locates a mark on a source map. An archaeologist still has to interpret what that mark means in the field.
## Building the dataset
I built a reproducible annotation and segmentation workflow around CVAT, COCO exports and promptable segmentation. The working dataset contained 2,065 samples. We recorded difficult negatives such as trig points and elevation marks, and kept an explicit label for ambiguous cases.
## The pipeline
A YOLO detector proposes mound locations on 512-pixel windows. Each proposal prompts a fine-tuned SAM decoder, which outlines the symbol. Splits are made by whole map sheet, so no sheet contributes to both training and testing.
## A frozen blind test
Early three-sheet evaluations swung from 60 % to 100 % recall depending on the sheet, which made it clear that the test sheet matters as much as the model. So I froze a test set before scoring anything on it: four sheets, 249 mounds, annotated blind. The protocol was registered in advance and allowed only two openings. The first scored the three existing detectors as a baseline. The second scored a refit detector that had been chosen on separate validation sheets.
::figure archaeotopia-test
| Frozen test, 249 mounds, confidence 0.25 | Baseline (3 checkpoints) | Refit |
| --- | --- | --- |
| Detector recall within 5 px | 0.795–0.819 | 0.904 (225/249) |
| Detector precision | 0.954–1.000 | 0.991 (2 false positives) |
| Detector F1 | 0.885–0.893 | 0.945 |
| Localisation error, 90th percentile | 2.82–2.94 px | 2.51 px |
| End to end, mask IoU ≥ 0.5 | 0.863–0.880 | 0.944 |
| Mounds missed entirely | 20–25 | 1 |
The pre-registered paired test (exact McNemar) favours the refit against every baseline checkpoint, p < 10⁻⁵. The refit found 22 to 29 mounds each baseline missed, and missed 1 to 3 that a baseline found.
## Where it still struggles
One sheet, K-35-39-V-g, remains hard: 36 of its 59 mounds are found within 5 px. Mounds printed as a merged component with a neighbouring symbol are found only 40 % of the time. Mounds next to a trig point, which the baseline found about 60 % of the time, rose to 97 %.
## Delivered to the archaeologists
The pipeline has also run on 56 unlabelled sheets. It proposed 4,100 locations with symbol outlines, delivered as GeoPackages in EPSG:25835 with review instructions in English and Bulgarian. Detector points sit a median of 2.0 px from the mask centroid on these unseen sheets, and the review burden is 0.17–0.30 candidates per window, below the 0.36–0.61 that was projected.
[Source on GitHub](https://github.com/lubomir-angelov/ai_archaeo_topia) · [AI ArchaeoTopia project site](https://archaeotopia.naim.bg/)
