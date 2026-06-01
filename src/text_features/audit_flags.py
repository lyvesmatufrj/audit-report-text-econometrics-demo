import pandas as pd

from src.text_features.cleaning import normalize_text


def compute_audit_flags(documents: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for row in documents.itertuples(index=False):
        text = normalize_text(row.text)
        rows.append(
            {
                "document_id": row.document_id,
                "mentions_uncertainty": int("uncertainty" in text),
                "mentions_controls": int("control" in text or "controls" in text),
                "mentions_restriction": int("restriction" in text or "restrictions" in text),
            }
        )
    return pd.DataFrame(rows)
