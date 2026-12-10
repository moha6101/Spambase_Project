# CS1461 · Spambase spam classification

All 15 planned runs were completed in Weka Explorer 3.8.7 using stratified 10-fold cross-validation with seed `1`. The best result was E14, the E07 normalized polynomial SMO configuration with fold-by-fold supervised discretization. It achieved **95.0011% accuracy** and **0.936 spam F1**.

- [Project report with Weka screenshots](CS1461-Spambase-Report.pdf)
- [Experiment index and raw evidence](experiments/README.md)
- [Consolidated metrics and confusion matrices](experiments/results.csv)
- [Execution log and reproduction notes](experiments/method-log.md)
- [Oral discussion prep](discussion-prep.md)

## Dataset

Spambase is credited to Mark Hopkins, Erik Reeber, George Forman, and Jaap Suermondt (1999), UCI Machine Learning Repository, [DOI 10.24432/C53G6X](https://doi.org/10.24432/C53G6X). UCI licenses the dataset under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The project converts the original records into Weka ARFF and declares the target column nominal. [UCI dataset and license](https://archive.ics.uci.edu/dataset/94/spambase#License)

[UCI Spambase](https://doi.org/10.24432/C53G6X) provides 4,601 email records with 57 numeric features. The class is `0` for non-spam (2,788 records) and `1` for spam (1,813 records). The source files in [data/uci-original](data/uci-original/) were extracted from the [official UCI ZIP](https://archive.ics.uci.edu/static/public/94/spambase.zip). The ARFF preserves the original feature names, values, and row order, and declares the last attribute as `spam {0,1}`.

Open [spambase.arff](data/spambase.arff) directly in Weka. To rebuild it, run `python3 data/prepare_spambase.py` from this folder. The script checks the column count, numeric values, and class counts. [Data checksums](data/SHA256SUMS.txt) record the exact input and output files. To verify them on macOS, run `cd data && shasum -a 256 -c SHA256SUMS.txt`.

## Reproduce E01 in Weka Explorer

1. Open [Weka 3.8.7](https://waikato.github.io/weka-wiki/downloading_weka/#mac-os-arm-processors) and choose **Explorer**.
2. In **Preprocess**, open `data/spambase.arff` and select the last attribute, `spam`. Verify that it is nominal and has the labels `0` and `1`. Use the original features with no filters applied.
3. In **Classify**, choose **rules → ZeroR** and keep the classifier defaults. Choose `(Nom) spam` as the class.
4. Select **Cross-validation** with **10** folds. In **More options**, verify that **Random seed for XVal / % Split** is **1**. Keep model, per-class statistics, and confusion-matrix output enabled.
5. Click **Start**. Right-click the result entry in **Result list** and select **Save result buffer** to export the text. Use the class `1` row for spam precision, recall, and F-measure. Use the build time under **Classifier model (full training set)** for training time.

See [E01 results](experiments/E01-ZeroR/README.md) for the experiment record.

## Reproduce the other experiments

For E02 through E15, use the same data and validation options. Right-click the classifier name in **Classify**, choose **Enter configuration**, and paste the corresponding `classifier-settings.txt`. The saved output also shows the complete resolved Weka scheme. The best-model comparisons use the same base settings on both sides. Regenerate the tables from the raw run files with `python3 experiments/summarize_results.py`.
