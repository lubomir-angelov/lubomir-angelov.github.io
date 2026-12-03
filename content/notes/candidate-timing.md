Title: What can a video classifier infer without pixels?
Organization: Research note
Category: Computer vision
Status: Field note
Summary: A simple control exposed a shortcut in the way we constructed retail video clips.
Visual: events

## Start with the information the input already carries
In the pickup/putdown study, a positive candidate began before the annotated event and ended after it. The padding was fixed. A system that knew the construction rule could recover the original time boundaries without looking at the shopper.
## Remove the pixels
We built that control and gave every recovered interval the same label, pickup. On the main held-out day it reached 0.434 event F1 at 0.5 temporal overlap. A nonzero score was possible because the input already carried timing information and pickups were common.
## Read the score in terms of the task
This changed what we could claim. A model can be evaluated on a supplied interaction and still leave the harder problem of finding the interaction in continuous footage unanswered. I now want to see a candidate-only baseline whenever a temporal model is handed an interval derived from annotation.
