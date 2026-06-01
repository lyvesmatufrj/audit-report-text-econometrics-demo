from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    dataset = pd.read_csv(ROOT / "data" / "synthetic" / "analytical_dataset.csv")
    output_dir = ROOT / "outputs" / "tables"
    variables = [
        "BTD",
        "ETR",
        "TTVA",
        "ROA",
        "LEV",
        "SIZE",
        "BIG4",
        "TOM",
        "RESS",
        "flesch_mod",
        "fog_mod",
    ]
    dataset[variables].describe().T.to_csv(output_dir / "descriptive_statistics.csv")
    dataset[variables].corr(numeric_only=True).to_csv(output_dir / "correlation_table.csv")
    print("Wrote summary tables")


if __name__ == "__main__":
    main()
