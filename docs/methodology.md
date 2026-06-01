# Methodology

The demo converts synthetic audit-report style text into quantitative features.

The public pipeline preserves the project architecture while replacing all private sources with synthetic fixtures. It focuses on text processing first and econometrics second.

## Feature Groups

- Document summary: word count, sentence count and average word length.
- Audit flags: synthetic indicators for auditor type and qualified/reserved wording.
- Tone: dictionary-based positive and negative term counts.
- Readability: transparent proxies based on sentence length and word complexity.
- Econometrics: OLS and quantile-regression style specifications on synthetic outcomes.
