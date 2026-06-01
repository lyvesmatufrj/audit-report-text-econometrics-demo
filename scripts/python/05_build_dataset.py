from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.transform.build_dataset import build_analytical_dataset
from src.validation.schema_checks import validate_dataset


def main() -> None:
    synthetic = ROOT / "data" / "synthetic"
    controls = pd.read_csv(ROOT / "data" / "fixtures" / "synthetic_financial_controls.csv")
    summary = pd.read_csv(synthetic / "document_summary.csv")
    tone = pd.read_csv(synthetic / "tone_metrics.csv")
    readability = pd.read_csv(synthetic / "readability_metrics.csv")
    flags = pd.read_csv(synthetic / "audit_flags.csv")

    dataset = build_analytical_dataset(summary, tone, readability, flags, controls)
    output_dir = ROOT / "outputs" / "tables"
    output_dir.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(synthetic / "analytical_dataset.csv", index=False)
    dataset.to_csv(output_dir / "analytical_dataset.csv", index=False)
    validate_dataset(dataset).to_csv(output_dir / "validation_report.csv", index=False)
    print("Wrote analytical dataset and validation report")


if __name__ == "__main__":
    main()
