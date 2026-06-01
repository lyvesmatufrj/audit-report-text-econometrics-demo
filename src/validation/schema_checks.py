import pandas as pd


REQUIRED_COLUMNS = {
    "document_id",
    "firm_id",
    "year",
    "ROA",
    "LEV",
    "SIZE",
    "BIG4",
    "TOM",
    "RESS",
    "BTD",
    "ETR",
    "TTVA",
    "readability_index",
    "tone_score",
}


def validate_dataset(dataset: pd.DataFrame) -> pd.DataFrame:
    checks = {
        "required_columns": REQUIRED_COLUMNS.issubset(dataset.columns),
        "unique_document_year": not dataset.duplicated(["document_id", "year"]).any(),
        "no_missing_text_metrics": dataset[["readability_index", "tone_score"]].notna().all().all(),
        "nonnegative_word_count": (dataset["word_count"] >= 0).all(),
    }
    return pd.DataFrame([{"check": key, "passed": value} for key, value in checks.items()])
