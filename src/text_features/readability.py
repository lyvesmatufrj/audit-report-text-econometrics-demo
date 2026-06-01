import pandas as pd

from src.text_features.cleaning import tokenize_words


def compute_readability_metrics(summary: pd.DataFrame, documents: pd.DataFrame) -> pd.DataFrame:
    rows = []
    text_by_id = dict(zip(documents["document_id"], documents["text"]))
    for row in summary.itertuples(index=False):
        words = tokenize_words(text_by_id[row.document_id])
        complex_words = sum(len(word) >= 8 for word in words)
        complexity_share = complex_words / row.word_count if row.word_count else 0
        readability_index = 100 - (1.5 * row.words_per_sentence) - (35 * complexity_share)
        fog_proxy = 0.4 * (row.words_per_sentence + 100 * complexity_share)
        rows.append(
            {
                "document_id": row.document_id,
                "complex_word_count": complex_words,
                "complexity_share": complexity_share,
                "readability_index": readability_index,
                "fog_proxy": fog_proxy,
            }
        )
    return pd.DataFrame(rows)
