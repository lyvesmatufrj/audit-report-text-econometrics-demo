$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot

Write-Host "Extracting synthetic text fixtures..."
python "$root\scripts\python\01_extract_text.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Computing document summary metrics..."
python "$root\scripts\python\02_compute_document_summary.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Computing tone metrics..."
python "$root\scripts\python\03_compute_tone_metrics.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Computing readability metrics..."
python "$root\scripts\python\04_compute_readability_metrics.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Building analytical dataset..."
python "$root\scripts\python\05_build_dataset.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Writing summary tables..."
python "$root\scripts\python\06_make_summary_tables.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Synthetic text-econometrics pipeline completed."
