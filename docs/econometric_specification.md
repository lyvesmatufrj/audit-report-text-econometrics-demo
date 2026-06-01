# Econometric Specification

The private project used text-derived variables as regressors in econometric models. This demo mirrors that structure with synthetic data.

Example public specification:

```text
outcome = beta0 + beta1 * readability_index + beta2 * tone_score
        + beta3 * ROA + beta4 * LEV + beta5 * SIZE + beta6 * BIG4 + error
```

The Stata scripts are demonstrative and use relative paths. Python generates the main synthetic outputs.
