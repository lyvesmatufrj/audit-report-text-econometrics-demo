clear all
set more off

import delimited using "../../outputs/tables/analytical_dataset.csv", clear

reg BTD ROA LEV SIZE BIG4 TOM RESS flesch_mod
estat vif
estat ovtest
