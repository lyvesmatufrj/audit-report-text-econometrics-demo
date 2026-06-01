from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.text_features.tone import compute_tone_metrics


def main() -> None:
    documents = pd.read_csv(ROOT / "data" / "synthetic" / "documents.csv")
    dictionary = ROOT / "data" / "fixtures" / "sentiment_dictionary.csv"
    tone = compute_tone_metrics(documents, dictionary)
    tone.to_csv(ROOT / "data" / "synthetic" / "tone_metrics.csv", index=False)
    print("Wrote tone metrics")


if __name__ == "__main__":
    main()
