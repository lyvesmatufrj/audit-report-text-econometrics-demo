import pandas as pd

from src.text_features.cleaning import split_sentences, tokenize_words


def compute_document_summary(documents: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for row in documents.itertuples(index=False):
        words = tokenize_words(row.text)
        sentences = split_sentences(row.text)
        char_count = sum(len(word) for word in words)
        word_count = len(words)
        sentence_count = len(sentences)
        rows.append(
            {
                "document_id": row.document_id,
                "word_count": word_count,
                "sentence_count": sentence_count,
                "character_count": char_count,
                "avg_word_length": char_count / word_count if word_count else 0,
                "words_per_sentence": word_count / sentence_count if sentence_count else 0,
            }
        )
    return pd.DataFrame(rows)
