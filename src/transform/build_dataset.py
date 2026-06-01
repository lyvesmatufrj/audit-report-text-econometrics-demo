from functools import reduce

import pandas as pd


def build_analytical_dataset(
    summary: pd.DataFrame,
    tone: pd.DataFrame,
    readability: pd.DataFrame,
    flags: pd.DataFrame,
    controls: pd.DataFrame,
) -> pd.DataFrame:
    frames = [controls, summary, tone, readability, flags]
    dataset = reduce(lambda left, right: left.merge(right, on="document_id", how="left"), frames)
    dataset["TOM"] = dataset["tone_score"]
    dataset["flesch_mod"] = dataset["readability_index"]
    dataset["fog_mod"] = dataset["fog_proxy"]
    return dataset
