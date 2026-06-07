# error analysis on the regression head

## biggest misses
- mostly late blight images where the lesions cover > 70% of the leaf,
  the head under-predicts severity there
- a few healthy leaves with sun spots get mild severity predictions (0.2-0.3)

## ideas
- log-transform the severity target, it clusters near 0
- or bucket into 4 classes instead of regression
- add the entropy drift score as a feature

## rough numbers
- mae 0.11, but p95 error is 0.31 -> tail is the problem
