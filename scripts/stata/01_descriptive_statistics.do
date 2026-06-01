clear all
set more off

import delimited using "../../outputs/tables/analytical_dataset.csv", clear

summarize BTD ETR TTVA ROA LEV SIZE BIG4 TOM RESS flesch_mod fog_mod
