"""Validate and summarize the saved Weka Explorer experiments."""

import csv
import re
import shlex
from pathlib import Path


EXPERIMENTS = Path(__file__).resolve().parent
DATASET_SIZE = 4601
NON_SPAM_TOTAL = 2788
SPAM_TOTAL = 1813
RUNS = {
    "E01": "ZeroR",
    "E02": "SMO PolyKernel, C=0.1",
    "E03": "SMO PolyKernel, C=1",
    "E04": "SMO PolyKernel, C=10",
    "E05": "SMO NormalizedPolyKernel, C=0.1",
    "E06": "SMO NormalizedPolyKernel, C=1",
    "E07": "SMO NormalizedPolyKernel, C=10",
    "E08": "SMO RBFKernel, C=0.1",
    "E09": "SMO RBFKernel, C=1",
    "E10": "SMO RBFKernel, C=10",
    "E11": "NaiveBayes, supervised discretization off",
    "E12": "NaiveBayes, supervised discretization on",
    "E13": "ZeroR + Discretize",
    "E14": "Selected SMO + Discretize",
    "E15": "Selected NaiveBayes + Discretize",
}


def parse_output(source):
    run = source.parent.name.split("-")[0]
    raw = source.read_text(encoding="utf-8")
    scheme = re.search(r"^Scheme:\s+(.+)$", raw, re.M).group(1).strip()
    expected_setup = ("Relation:     spambase", "Instances:    4601",
                      "Attributes:   58", "Test mode:    10-fold cross-validation",
                      "=== Stratified cross-validation ===")
    if not all(marker in raw for marker in expected_setup):
        raise ValueError(f"{run} does not match the Spambase evaluation protocol.")

    summary = re.search(r"^Correctly Classified Instances\s+(\d+)\s+([\d.]+)\s+%", raw, re.M)
    accuracy = summary.group(2)
    build_seconds = re.search(r"^Time taken to build model: ([\d.]+) seconds", raw, re.M).group(1)
    matrix = raw.split("=== Confusion Matrix ===", 1)[1]
    values = re.findall(r"^\s*(\d+)\s+(\d+)\s+\|\s+[ab] = ([01])\s*$", matrix, re.M)
    if len(values) != 2 or [row[2] for row in values] != ["0", "1"]:
        raise ValueError(f"{run} has an unexpected confusion matrix.")
    (tn, fp), (fn, tp) = [(int(left), int(right)) for left, right, _ in values]
    per_class = raw.split("=== Detailed Accuracy By Class ===", 1)[1].split("=== Confusion Matrix ===", 1)[0]
    spam_row, = [line.split() for line in per_class.splitlines()
                 if re.match(r"^\s+[\d.]+\s+[\d.]+\s+.*\s1\s*$", line)]
    weka_precision, weka_recall, weka_f1 = spam_row[2:5]
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn)
    f1 = 2 * tp / (2 * tp + fp + fn)
    if (tn + fp, fn + tp, tn + tp) != (NON_SPAM_TOTAL, SPAM_TOTAL, int(summary.group(1))):
        raise ValueError(f"{run} has inconsistent class or correct-prediction counts.")
    if abs(float(accuracy) - 100 * (tn + tp) / DATASET_SIZE) > 0.000051:
        raise ValueError(f"{run} has inconsistent accuracy.")
    for metric, displayed, calculated in (("precision", weka_precision, precision),
                                          ("recall", weka_recall, recall), ("F1", weka_f1, f1)):
        if displayed == "?":
            if calculated not in (None, 0):
                raise ValueError(f"{run} has inconsistent undefined {metric}.")
        elif calculated is None or abs(float(displayed) - calculated) > 0.000501:
            raise ValueError(f"{run} has inconsistent {metric}.")

    return {
        "experiment_id": run,
        "configuration": RUNS[run],
        "weka_scheme": scheme,
        "total": DATASET_SIZE,
        "accuracy_pct": accuracy,
        "spam_precision_weka": weka_precision,
        "spam_recall_weka": weka_recall,
        "spam_f1_weka": weka_f1,
        "spam_f1_from_counts": f"{f1:.9f}",
        "full_model_build_seconds_weka": build_seconds,
        "true_negatives": tn,
        "false_positives": fp,
        "false_negatives": fn,
        "true_positives": tp,
    }


def write_csv(destination, rows):
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def check_schemes(rows, cache):
    kernels = ("PolyKernel", "NormalizedPolyKernel", "RBFKernel")
    by_id = {row["experiment_id"]: row for row in rows}
    for run, row in by_id.items():
        number = int(run[1:])
        scheme = shlex.split(row["weka_scheme"])
        if 2 <= number <= 10:
            kernel_number, complexity_number = divmod(number - 2, 3)
            kernel = shlex.split(scheme[scheme.index("-K") + 1])
            if (scheme[0] != "weka.classifiers.functions.SMO"
                or float(scheme[scheme.index("-C") + 1]) != (0.1, 1, 10)[complexity_number]
                or scheme[scheme.index("-N") + 1] != "0"
                or kernel[0] != "weka.classifiers.functions.supportVector." + kernels[kernel_number]
                or int(kernel[kernel.index("-C") + 1]) != cache
                or (kernel_number < 2 and (float(kernel[kernel.index("-E") + 1]) != 2 or "-L" in kernel))
                or (kernel_number == 2 and float(kernel[kernel.index("-G") + 1]) != 0.01)):
                raise ValueError(f"{run} does not match its SMO grid settings.")
        elif run in ("E11", "E12"):
            if scheme[0] != "weka.classifiers.bayes.NaiveBayes" or ("-D" in scheme) != (run == "E12"):
                raise ValueError(f"{run} does not match its Naive Bayes settings.")
        elif run in ("E13", "E14", "E15"):
            base_id = {"E13": "E01", "E14": "E07", "E15": "E12"}[run]
            expected = shlex.split(by_id[base_id]["weka_scheme"])
            wrapper_end = scheme.index("--") if "--" in scheme else len(scheme)
            actual = [scheme[scheme.index("-W") + 1], *scheme[wrapper_end + 1:]]
            if (scheme[0] != "weka.classifiers.meta.FilteredClassifier"
                or scheme[scheme.index("-F") + 1] != "weka.filters.supervised.attribute.Discretize -R first-last -precision 6"
                or scheme[scheme.index("-S") + 1] != "1"
                or actual != expected):
                raise ValueError(f"{run} does not reproduce the selected base scheme inside the filter.")


def main():
    sources = sorted(EXPERIMENTS.glob("E*/weka-explorer-output.txt"))
    rows = [parse_output(source) for source in sources]
    check_schemes(rows, cache=0)
    for source, row in zip(sources, rows):
        if row["experiment_id"] != "E01":
            write_csv(source.parent / "metrics.csv", [row])
    write_csv(EXPERIMENTS / "results.csv", rows)
    diagnostic = EXPERIMENTS / "diagnostics" / "default-kernel-cache"
    diagnostic_sources = sorted(diagnostic.glob("E*/weka-explorer-output.txt"))
    if diagnostic_sources:
        earlier = [parse_output(source) for source in diagnostic_sources]
        check_schemes(earlier, cache=250007)
        for source, row in zip(diagnostic_sources, earlier):
            write_csv(source.parent / "metrics.csv", [row])
        write_csv(diagnostic / "results.csv", earlier)
    print(f"Verified {len(rows)} of {len(RUNS)} experiments.")
    missing = RUNS.keys() - {row["experiment_id"] for row in rows}
    if missing:
        print("Pending:", ", ".join(sorted(missing)))


if __name__ == "__main__":
    main()
