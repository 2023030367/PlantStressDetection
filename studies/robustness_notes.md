# robustness runs, everything on cpu so each fold takes a while

## rotation
- 15 deg: acc basically unchanged, good
- 45 deg: drops ~3 points on early blight

## blur
- gaussian blur 3x3: fine
- 5x5: early blight drops noticeably, late blight ok

## scale
- 0.8x: fine

conclusion: classifier is ok-ish under mild aug, real issue is dark images.
try clahe in the eval pipeline before the model.
