Title: Did the shopper pick it up or put it back?
Organization: CV workshop · Burgas Free University
Category: Computer vision
Track: Scientific
Status: Research manuscript
Summary: A retail video study found that the timing of an annotated clip could reveal part of the answer before a model saw a single frame.
Visual: events

## The unit of evaluation
With Galya Aymalieva, Todor Grozlekov and Marieta Marinova, I studied shelf interactions using 42 human-annotated recordings from one store across five days. We evaluated 259 event groups, including 170 pickups and 89 putdowns. Multiple items moved in one transfer counted as one temporal event.
## A baseline that never saw the video
Positive candidate clips contained fixed padding around the annotated event. A baseline could remove that padding and always predict pickup. On the main held-out day it scored 0.434 event F1 at a temporal intersection-over-union threshold of 0.5. That quantified how much information the candidate construction already supplied.
## What changed in the evaluation
We restricted borrowed negative boxes to the same recording day and evaluated a frozen VideoMAE probe with each day held out in turn. At the same overlap threshold its mean event F1 was 0.249, with a standard deviation of 0.110 across days. The two numbers summarize different evaluation splits. The experiment measures recognition within annotation-derived candidates. Deployment on continuous video is a separate task.
