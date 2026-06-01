from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.extraction.read_text_fixtures import read_text_fixtures


def main() -> None:
    documents = read_text_fixtures(ROOT / "data" / "fixtures" / "synthetic_reports")
    output = ROOT / "data" / "synthetic" / "documents.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    documents.to_csv(output, index=False)
    print(f"Wrote extracted text fixtures to {output}")


if __name__ == "__main__":
    main()
