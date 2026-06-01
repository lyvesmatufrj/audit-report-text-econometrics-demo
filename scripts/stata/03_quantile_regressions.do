clear all
set more off

import delimited using "../../outputs/tables/analytical_dataset.csv", clear

local controls ROA LEV SIZE BIG4 TOM RESS flesch_mod

qreg BTD `controls', quantile(.25)
qreg BTD `controls', quantile(.50)
qreg BTD `controls', quantile(.75)

qreg ETR `controls', quantile(.25)
qreg ETR `controls', quantile(.50)
qreg ETR `controls', quantile(.75)
