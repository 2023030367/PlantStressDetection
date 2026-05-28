# comparing the two anomaly detectors on mobilenet embeddings (1024-d)

## ocsvm (nu=0.05, rbf)
- precision 0.88, recall 0.71 on the anomaly set
- slow to train on the full feature matrix, ~4 min

## isolation forest (400 trees)
- precision 0.82, recall 0.79
- way faster, scales fine

keep both in the ensemble for now, the roc curve in results/anomaly
is from the combined score.
