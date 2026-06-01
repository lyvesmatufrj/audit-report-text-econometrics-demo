from pathlib import Path

import pandas as pd


def read_text_fixtures(folder: Path) -> pd.DataFrame:
    rows = []
    for path in sorted(folder.glob("*.txt")):
        rows.append(
            {
                "document_id": path.stem,
                "source_file": path.name,
                "text": path.read_text(encoding="utf-8"),
            }
        )
    return pd.DataFrame(rows)
