from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.text_features.readability import compute_readability_metrics


def main() -> None:
    documents = pd.read_csv(ROOT / "data" / "synthetic" / "documents.csv")
    summary = pd.read_csv(ROOT / "data" / "synthetic" / "document_summary.csv")
    readability = compute_readability_metrics(summary, documents)
    readability.to_csv(ROOT / "data" / "synthetic" / "readability_metrics.csv", index=False)
    print("Wrote readability metrics")


if __name__ == "__main__":
    main()
