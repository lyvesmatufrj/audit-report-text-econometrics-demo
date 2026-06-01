import pandas as pd

from src.text_features.cleaning import tokenize_words


def load_dictionary(path) -> dict[str, set[str]]:
    dictionary = pd.read_csv(path)
    return {
        "positive": set(dictionary.loc[dictionary["polarity"] == "positive", "term"]),
        "negative": set(dictionary.loc[dictionary["polarity"] == "negative", "term"]),
    }


def compute_tone_metrics(documents: pd.DataFrame, dictionary_path) -> pd.DataFrame:
    lexicon = load_dictionary(dictionary_path)
    rows = []
    for row in documents.itertuples(index=False):
        words = tokenize_words(row.text)
        positive = sum(word in lexicon["positive"] for word in words)
        negative = sum(word in lexicon["negative"] for word in words)
        total = len(words) or 1
        rows.append(
            {
                "document_id": row.document_id,
                "positive_count": positive,
                "negative_count": negative,
                "tone_score": 1000 * ((positive - negative) / total),
            }
        )
    return pd.DataFrame(rows)
