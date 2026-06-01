# Audit Report Text Econometrics Demo

Public demo of a reusable text-processing engine for corporate and audit-report style documents.

The main engineering evidence in this repository is the text pipeline:

1. read synthetic report fixtures;
2. normalize and tokenize report text;
3. compute document summary metrics;
4. compute dictionary-based tone metrics;
5. compute simple readability proxies;
6. merge text features with synthetic financial controls;
7. produce a synthetic analytical dataset;
8. mirror the econometric layer with OLS and quantile-regression scripts.

The repository uses only synthetic text fixtures and synthetic tabular data. It does not include real PDFs, DOCXs, spreadsheets, dissertation material, client files, report outputs, or private audit/corporate documents.

## Quick Start

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the fixture-mode pipeline:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/run_pipeline.ps1
```

Outputs are written to `data/synthetic` and `outputs/tables`.

## Privacy Boundary

This is a public portfolio demo. It intentionally replaces real documents with synthetic `.txt` fixtures and real financial data with synthetic CSV controls.

Do not commit real PDF/DOCX files, real spreadsheets, dissertation text, client documents, logs, or regression outputs from private projects.
