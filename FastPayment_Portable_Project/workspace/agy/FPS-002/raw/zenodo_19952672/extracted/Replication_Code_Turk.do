*-------------------------------------------------------------------------------
* REPLICATION CODE
* Title: The Link Between Real Economic Activity and Financial Stress: 
*        Time–Frequency Evidence from Türkiye
* Author: Asst. Prof. Dr. Mehmet Mert TÜRK
* Journal: Applied Economics Letters
* Software: Stata 14.2
*-------------------------------------------------------------------------------

* 1. LOAD AND PREPARE DATA
* Replace the path below with the directory where your .dta file is located
use "Data_Turk.dta", clear
tsset mdate

* 2. UNIT ROOT TESTS (TABLE 1)
* Note: Fourier-based tests require external .ado files (Enders & Lee, 2012).
* Below are standard ADF tests for reference; differenced series are I(0).
dfuller lnIPI, trend
dfuller lnCDS, trend
dfuller d.lnIPI, noconstant
dfuller d.lnCDS, noconstant

* 3. COINTEGRATION ANALYSIS (TABLE S7)
* Testing for long-run equilibrium (Johansen Test).
* Results identify one cointegrating vector (r=1) at 5% significance level.
vecrank lnIPI lnCDS, lags(3)

* 4. VAR MODEL ESTIMATION (TABLE S3 & S4)
* Lag selection via AIC/FPE suggests optimal lag length as three (3).
varsoc d.lnIPI d.lnCDS
var d.lnIPI d.lnCDS, lags(1/3)

* 5. DIAGNOSTIC TESTS (TABLE S5)
* Checking for stability, serial correlation, and normality.
varstable, graph
varlmar, mlag(4)
varnorm

* 6. TIME-DOMAIN GRANGER CAUSALITY (TABLE 2)
* Testing unidirectional causality from IPI to CDS.
vargranger

* 7. FREQUENCY-DOMAIN CAUSALITY
* Note: Breitung & Candelon (2006) and cross-spectral analysis (Figure 2) 
* are performed using specialized spectral density commands or external 
* scripts compatible with Stata's matrix outputs.
