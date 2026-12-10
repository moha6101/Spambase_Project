# E01 · ZeroR baseline

Weka Explorer 3.8.7 on Apple Silicon macOS, 19 November 2026. The run used the original Spambase features, default `weka.classifiers.rules.ZeroR`, and stratified 10-fold cross-validation with seed `1`. The nominal target was `spam`, with `1` as the positive class.

| Metric | E01 result |
| --- | ---: |
| Overall accuracy | 60.5955% (2,788 of 4,601) |
| Spam precision | Undefined (Weka displays `?`) |
| Spam recall | 0.000 |
| Spam F-measure | `?` in Weka, 0.000 from the confusion-matrix formula |
| Model build time | 0 seconds as displayed in Weka |

The build time is Weka Explorer's displayed time for the model trained on the full dataset. Cross-validation provides the accuracy and per-class metrics.

## Confusion matrix

| Actual ↓ / Predicted → | 0 · Non-spam | 1 · Spam |
| --- | ---: | ---: |
| 0 · Non-spam | 2,788 | 0 |
| 1 · Spam | 1,813 | 0 |

ZeroR predicts the majority class, so its accuracy is the non-spam share of the dataset. It missed every spam email. Spam precision is undefined because there were zero predicted positives. Weka also displays `?` for the spam F-measure. The count-based formula, `2TP / (2TP + FP + FN)`, gives `0 / 1813 = 0`.

## Saved evidence

- [Full Weka Explorer output](weka-explorer-output.txt)
- [Metrics CSV](metrics.csv)
- [01 · Original dataset and nominal class](screenshots/01-spambase-nominal-class.png)
- [02 · Cross-validation seed](screenshots/02-cross-validation-seed.png)
- [03 · ZeroR and 10-fold settings](screenshots/03-zeror-10-fold-setup.png)
- [04 · Accuracy, per-class metrics, and confusion matrix](screenshots/04-zeror-results-confusion-matrix.png)
