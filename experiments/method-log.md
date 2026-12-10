# Experiment method and execution log

## Dataset and environment

- On 19 November 2026, checked the Apple Silicon Mac and found Java 24.0.1 available. Installed the official Weka 3.8.7 Apple Silicon app in the local workspace. The scored runs use that app and its bundled Java runtime.
- Downloaded [Spambase from UCI](https://archive.ics.uci.edu/dataset/94/spambase). Preserved the source files and generated `spambase.arff` with 57 numeric columns and a nominal final column `spam {0,1}`. Verified that all 4,601 rows and their order match the source, with 2,788 non-spam and 1,813 spam messages.
- Loaded the ARFF directly into Weka Explorer. Used stratified 10-fold cross-validation, validation seed `1`, class `spam`, and positive label `1`. Kept Weka's model, per-class statistics, and confusion-matrix output enabled. See the E01 evidence for the nominal target and validation settings.

## Classifier and comparison decisions

- E01 is the default ZeroR majority-class baseline. It was run without a filter.
- The SMO grid crosses three kernels with complexity `C = 0.1, 1, 10`. Both polynomial kernels use exponent `2` and lower-order terms off. RBF gamma is `0.01`. SMO uses its default internal normalization (`-N 0`), tolerance, epsilon, seed, and uncalibrated output. The kernel's own cache flag sits inside the kernel options and is distinct from SMO's complexity field.
- The original-feature Naive Bayes runs compare the same algorithm with `useSupervisedDiscretization` off (E11) and on (E12).
- Selection uses spam F1 from the confusion-matrix counts, before display rounding. Spam recall breaks ties. The selected base settings are reused for the paired filter comparison.
- E13–E15 use Explorer's `meta.FilteredClassifier` with `filters.supervised.attribute.Discretize`. The filter learns cut points on each training fold, then applies them to that fold's held-out rows. The assignment calls this step normalization. In Weka this specific filter bins numeric predictors into nominal intervals. See [FilteredClassifier documentation](https://weka.sourceforge.io/doc.stable-3-8/weka/classifiers/meta/FilteredClassifier.html).

## What was captured

- `classifier-settings.txt` is the specification entered in Explorer. The `Scheme` line in `weka-explorer-output.txt` is Weka's canonical version with the resolved defaults.
- The configuration screenshot shows the Weka property editor. Setup screenshots show the active classifier and validation controls. Results screenshots show the saved Explorer output, including the confusion matrix.
- On 21 November 2026, recaptured the Weka interface with the recorded classifier settings and saved result buffers. The refreshed captures show the application content without the macOS sharing badge or pointer.
- The class `1` row supplies spam precision, recall, and F-measure. The confusion matrix uses actual labels as rows and predictions as columns, in class order `0, 1`.
- Training time is Weka's displayed full-dataset model build time. For `FilteredClassifier`, this includes fitting and applying the filter on the full data before building that model. Several cross-validation jobs overlapped in separate Explorer windows. The times are observed run times and may vary with system load, memory, and JVM warm-up.
- A displayed `?` is retained in the CSV. ZeroR has undefined spam precision because there are no predicted positives. Weka displays `?` for its spam F-measure, and `2TP / (2TP + FP + FN)` from the counts is zero.
- `summarize_results.py` reads the saved outputs and checks all counts and displayed metrics against the matrices. Run `python3 experiments/summarize_results.py` from the project folder to rebuild the CSVs.

## Execution notes

- E01 was completed in the first session. In the second session, independent SMO settings and the Naive Bayes runs were evaluated in multiple Explorer windows. Run IDs identify the planned configurations and do not indicate launch order.
- For SMO, the Explorer accessibility view truncates long lists of support vectors. Used Weka's **Save result buffer** command to export the complete model and evaluation text.
- The first polynomial run with the default kernel cache recorded 436,941,501 kernel evaluations, with 3.446% cache hits reported. Tested Weka's full kernel cache to reduce repeated evaluations.
- Standardized E02–E10 on the full kernel cache (`-C 0` **inside the kernel options**), and reused it in E14. Seven earlier default-cache runs are retained with their original settings, raw output, screenshots, and [diagnostic metrics](diagnostics/default-kernel-cache/results.csv). Six repeated configurations had identical confusion matrices. E09 with the full cache had five more true positives and one more false positive than its default-cache counterpart, increasing correct predictions from 3,426 to 3,430. The E09 difference is recorded as observed. All comparisons in the main results use one cache policy for SMO.
- E07 was the best original-feature SMO run by spam F1, and E12 was the best original-feature Naive Bayes configuration. Wrapped E01, E07, and E12 in the specified filter and verified the preserved base options in the resulting Weka schemes.
- E14 had the highest spam F1 of all 15 runs. Its matrix changed from E07's 2,663 true negatives, 125 false positives, 147 false negatives, and 1,666 true positives to 2,686, 102, 128, and 1,685 respectively. E13 and E15 reproduced the confusion matrices of E01 and E12.
- Validated each saved run against its confusion matrix and verified all nine SVM settings and the three filtered pairings from the canonical Weka schemes. The [report](../CS1461-Spambase-Report.pdf) includes both comparison tables, every confusion matrix, and a screenshot appendix for E01–E15.
