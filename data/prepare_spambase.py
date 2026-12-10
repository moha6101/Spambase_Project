"""Convert the bundled UCI Spambase files to Weka ARFF."""

import csv
import math
import re
from collections import Counter
from pathlib import Path


def main():
    data_dir = Path(__file__).resolve().parent
    source = data_dir / "uci-original"
    names = (source / "spambase.names").read_text(encoding="ascii")
    features = re.findall(r"^([^|:\s][^:\r\n]*):[ \t]+continuous\.[ \t]*$", names, re.M)
    if len(features) != 57 or len(set(features)) != 57:
        raise ValueError("Expected 57 distinct features in UCI column order.")

    with (source / "spambase.data").open(newline="", encoding="ascii") as input_file:
        rows = list(csv.reader(input_file))
    for line_number, row in enumerate(rows, 1):
        if len(row) != 58 or not all(math.isfinite(float(value)) for value in row[:-1]):
            raise ValueError(f"Invalid feature row at source line {line_number}.")

    counts = Counter(row[-1] for row in rows)
    if counts != {"0": 2788, "1": 1813}:
        raise ValueError(f"Unexpected class counts: {counts}")

    target = data_dir / "spambase.arff"
    with target.open("w", encoding="ascii", newline="\n") as arff:
        arff.write("% UCI Spambase: https://archive.ics.uci.edu/dataset/94/spambase\n")
        arff.write("@relation spambase\n\n")
        for name in features:
            arff.write(f"@attribute '{name}' numeric\n")
        arff.write("@attribute spam {0,1}\n\n@data\n")
        for row in rows:
            arff.write(",".join(row) + "\n")

    print(f"{target.name}: {len(rows)} rows, {len(features)} numeric features, "
          f"{counts['0']} non-spam and {counts['1']} spam.")


if __name__ == "__main__":
    main()
