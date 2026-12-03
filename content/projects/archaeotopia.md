Title: Reading mound symbols on historical maps
Organization: AI ArchaeoTopia · Bulgarian Academy of Sciences
Category: Computer vision
Track: Scientific
Status: Master's thesis
Summary: On a scanned map, a mound can resemble an elevation mark, a grid crossing or a pencil annotation. A detector and a promptable segmenter now find 90 % of them on sheets the models never saw.
Visual: maps

## The thesis
This project is the subject of my master's thesis in Artificial Intelligence at Burgas Free University: "A model for identifying geographic and archaeological features of burial mounds: YOLO detection and conditional segmentation with the MapSAM module". It was supervised by Assoc. Prof. Dr. Penka Georgieva. The project itself is led by Nadezhda Kecheva at the Bulgarian Academy of Sciences. The thesis builds a two-stage pipeline for Bulgarian 1:25,000 topographic maps from the AI ArchaeoTopia project, and turns the printed mound symbols into GIS layers that experts can review.
## From cartographic convention to training labels
My background in archaeology helped me define the unit of interest, the printed symbol that records a mound. A correct detection locates a mark on a source map. An archaeologist still has to interpret what that mark means in the field: the system does not tell burial from settlement mounds, date them, or confirm they survive on the ground.
## Building the dataset
I built a reproducible, versioned annotation workflow around CVAT and COCO exports. Difficult negatives such as trig points, elevation marks and decorative symbols are labelled explicitly, and ambiguous cases carry their own label. An expert audit of the development set found 12 "mounds" that were in fact watermills, which is why the labels are versioned. Expert review of model proposals on 55 sheets produced 1,551 positives (1,366 confirmed, 140 corrected, 45 added) and 984 hard negatives. Sheets that share a 1:100,000 parent sheet always land in the same split, so no map area leaks between training and testing.
## The pipeline
A YOLO26 detector proposes mound locations on 512-pixel windows. Each proposal prompts a SAM model with a fine-tuned mask decoder, which outlines the symbol. Before building the detector, I measured how far a prompt can drift before the segmentation degrades, about 5 px, and made that tolerance the detector's acceptance criterion.
## A frozen blind test
Early three-sheet evaluations swung from 60 % to 100 % recall depending on the sheet, which made it clear that the test sheet matters as much as the model. So I froze a test set before scoring anything on it: four sheets, 249 mounds and 1,240 hard negatives, annotated blind, with the criteria and the confidence threshold fixed in advance. The test was opened only twice. The first opening scored the three existing detectors as a baseline. The second scored a retrained detector that had been chosen on separate validation sheets.
::figure archaeotopia-test
| Frozen test, 249 mounds, confidence 0.25 | Baseline (3 checkpoints) | Retrained |
| --- | --- | --- |
| Detector recall within 5 px | 0.795–0.819 | 0.904 (225/249) |
| Detector precision | 0.954–1.000 | 0.991 (2 false positives) |
| Detector F1 | 0.885–0.893 | 0.945 |
| Localisation error, 90th percentile | 2.82–2.94 px | 2.51 px |
| End to end, mask IoU ≥ 0.5 | 0.863–0.880 | 0.944 (235/249) |
| End to end, mask IoU ≥ 0.75 | 0.518–0.622 | 0.570–0.679 |
| Mounds with no mask overlap at all | 20–25 | 1 |
An exact McNemar test favours the retrained detector against every baseline checkpoint (p = 4.6·10⁻⁷, 4.6·10⁻⁶ and 5.7·10⁻⁶). It found 22 to 29 mounds each baseline missed, and missed 1 to 3 that a baseline found.
## Where it still struggles
The detector still misses 24 of the 249 mounds, and 23 of those are on a single crop where neighbouring symbols are printed as one merged component. Mounds merged with another symbol are found only 40 % of the time. Mounds next to a trig point, which the baseline found about 60 % of the time, rose to 97 %. Strict mask precision, IoU ≥ 0.75, remains the weakest number. The test sheets come from three parent sheets of one map series, so the result should not be read as a guarantee for other series.
## Delivered to the archaeologists
The pipeline has also swept 56 working sheets. It proposed 4,100 locations with symbol outlines, delivered as GeoPackages in EPSG:25835 with review instructions in English and Bulgarian. Detector points sit a median of 2.0 px from the mask centroid, and the review burden is 0.17–0.30 candidates per window, below the 0.36–0.61 that was projected. Reviewed proposals flow back into the training data.
[Source on GitHub](https://github.com/lubomir-angelov/ai_archaeo_topia) · [AI ArchaeoTopia project site](https://archaeotopia.naim.bg/)
