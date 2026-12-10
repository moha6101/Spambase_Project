# CS1461 oral discussion prep

## One-minute walkthrough

We compared ZeroR, SVM using Weka's SMO, and Naïve Bayes on UCI Spambase. The dataset has 4,601 labeled emails and 57 numeric predictors. We used stratified 10-fold cross-validation and treated spam as class 1. E01, ZeroR, scored 60.5955% by predicting every email as non-spam. The best original-feature result was E07, normalized polynomial SMO with degree 2 and C = 10. Its spam F1 was 0.925. With the supervised Discretize filter learned inside each fold, the same model settings in E14 reached 95.0011% accuracy and 0.936 spam F1.

## Questions to rehearse

**Why report spam F1 as well as accuracy?** ZeroR gets the majority of emails right but detects none of the 1,813 spam messages. Spam F1 combines the fraction of spam predictions that are correct with the fraction of actual spam detected. Weka marks ZeroR's precision and F-measure undefined because there are no spam predictions.

**What did changing C do?** In these runs, raising SMO's complexity C increased spam F1 within each tested kernel family. A larger C penalizes training errors more strongly. C, polynomial degree, and RBF gamma are different settings.

**What changed after the filter?** Compare E07 and E14. False positives fell from 125 to 102 and missed spam fell from 147 to 128. E14 caught 1,685 of 1,813 spam emails and had 0.943 precision and 0.929 recall. ZeroR and the selected Naïve Bayes configuration kept their original confusion matrices.

**Why did internal discretization help Naïve Bayes?** E11 predicted spam more often and caught 1,725 spam messages, with 865 false positives. E12 caught 1,513, with 167 false positives. This tradeoff raised F1 from 0.784 to 0.866. In E15, the external filter already supplied nominal bins, so the selected Naïve Bayes configuration produced the same matrix as E12.

**How did we prevent leakage?** Weka randomized the original data with seed 1 and stratified the ten folds the same way for every run. For each held-out fold, FilteredClassifier learned bin boundaries from the nine training folds and applied those boundaries to the held-out rows.

**What do the results say about real inboxes?** The comparisons are valid for this dataset and protocol. The same folds informed model selection, and some Spambase features reflect the original data source. A separate test on another mailbox would be needed to estimate generalization.

Practice reading the E14 matrix aloud. The rows are actual non-spam and spam, and the columns are predicted non-spam and spam. See the [paper and screenshot appendix](CS1461-Spambase-Report.pdf) and [complete experiment index](experiments/README.md).
