from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.text_features.audit_flags import compute_audit_flags
from src.text_features.document_summary import compute_document_summary


def main() -> None:
    documents = pd.read_csv(ROOT / "data" / "synthetic" / "documents.csv")
    summary = compute_document_summary(documents)
    flags = compute_audit_flags(documents)
    output_dir = ROOT / "data" / "synthetic"
    summary.to_csv(output_dir / "document_summary.csv", index=False)
    flags.to_csv(output_dir / "audit_flags.csv", index=False)
    print("Wrote document summary and audit flags")


if __name__ == "__main__":
    main()
