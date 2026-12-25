


* Clean data for energy project
*----------------------------------------------
global ds ""

use "$ds\cleaned_R04_data.dta", clear
gen venc0 	= venc_fbp > 0 if !missing(venc_fbp)
gen venc90 	= venc_fbp > 90 if !missing(venc_fbp)
gen post 	= periodo>201406

* Merge datasets
sort insti periodo
merge m:1 insti periodo using "$ds/balance sheet.dta"
keep if _merge == 3
drop _merge
merge m:1 insti periodo using "$ds/r04_oil_costfunds.dta"
keep if _merge == 3
drop _merge *_bp
merge m:1 periodo using "$ds/oil prices cleaned - month.dta"
keep if _merge == 3
drop _merge
sort insti periodo
merge m:1 insti periodo using "$ds/bank_equitycomponents_month.dta"
keep if _merge == 3
drop _merge
sort sec4
merge m:1 sec4 using "$ds/tradable_sectors - cleaned.dta"
drop _merge
sort state
merge m:1 state using "$ds/regions - cleaned.dta"
drop _merge
sort sec2
merge m:1 sec2 using "$ds/GovExp_NAICS - Belo cleaned.dta"
drop _merge
sort sec4
merge m:1 sec4 using "$ds/sectors serving energy - cleaned.dta"
drop _merge
sort sec4
merge m:1 sec4 using "$ds/import share - cleaned.dta"
replace import_share = 0.03 if sec2 == 43 | sec2 == 46
drop _merge
sort municipio
merge m:1 muni using "$ds/exposure_muni.dta"
rename exposure_muni soilcbmuni
encode sector_type, gen(sector_type_code)
encode region, gen(region_code)
drop _merge region sector_type

* Create groups
egen group_fbp = group(rfc periodo)
egen group_sip = group(sec2 state periodo)

* Create logs
bysort rfc periodo: egen size_fp = sum(size_fbp)
foreach var of varlist size* dur* venc_fbp toas_bm culi ncli opre toas {
    gen l`var' = log(`var' + 1)
}
replace lsizei_fbp = . if lsizei_fbp == 0
replace lsizew_fbp = . if lsizew_fbp == 0

cap drop group*
gen year = floor(periodo/100)
egen group_f = group(rfc)
egen group_fb = group(rfc insti)
egen group_sb = group(insti state)
egen group_sp = group(state periodo)
egen group_sy = group(state year)
egen group_ip = group(sec2 periodo)
egen group_sip = group(sec2 state periodo)
egen group_bp = group(insti periodo)
egen group_fp = group(rfc periodo)


gen oil_sector = sec3==211 | sec4==2121 | sec3==213 | sector==23712 | sector==32411 | sector==32419 | sector==32511 | sector==48311 | sec4==4861 | sec4==4862 | sector==48691
bysort insti periodo: egen oil_bp = sum(size_fbp*(oil_sector==1))
bysort periodo: egen oil_p = sum(size_fbp)
gen soil_bp = 100 * oil_bp / size_fbp
gen soilcb_bp = 100 * oil_bp / capbas

winsor2 intrate_fbp coll_fbp, cut(2.5 97.5) replace

* Drop Variables
order rfc insti bank periodo 
save "$ds/r04_oil_fbp_cleaned.dta", replace
exit

