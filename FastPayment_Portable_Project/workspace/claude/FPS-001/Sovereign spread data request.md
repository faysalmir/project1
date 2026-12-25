# Sovereign spread data request

Dec 24, 2026 · @Sadaf Yasmin

We need monthly sovereign spreads in US dollars for 45 emerging economies, from January 2000 to the latest month. The two series are the J.P. Morgan EMBI Global Diversified country spread and the five-year sovereign CDS spread. They are for an academic study of payment-system reform and sovereign borrowing costs.

## Message to send

> I am looking for country-level sovereign spread histories for an academic paper. Could you tell me whether our subscriptions cover the two series below, and help me export them?
>
> 1. J.P. Morgan EMBI Global Diversified, stripped spread by country, monthly, January 2000 to the latest month. LSEG Datastream, Bloomberg or J.P. Morgan Markets may carry it.
> 2. Five-year US dollar sovereign CDS spreads, senior unsecured, same period. S&P Global (Markit) through WRDS, Bloomberg or LSEG may carry it.
>
> The country list and file layout are below. If only some countries are available, please start with priority 1 and 2. A list of which countries and dates you hold would already help. Please also tell me what the licence allows for publication and for sharing data with a co-author at another institution.

## Series specification

| Item | EMBIG spread | CDS spread |
| --- | --- | --- |
| Measure | Stripped spread over US Treasuries, country sub-index | Par or conventional spread, five-year tenor |
| Currency and unit | US dollars, basis points | US dollars, basis points |
| Index or contract | EMBI Global Diversified. If only EMBI Global is held, send that and label it. Do not mix the two | Senior unsecured. Send every restructuring clause held, labelled, so one can be used throughout |
| Frequency | Daily if possible, otherwise month-end and monthly average in separate columns | Same |
| Period | January 2000 to the latest month | January 2001 to the latest month |
| Also needed | Dates each country entered or left the index | Number of contributors or another liquidity measure |

- **For Markit CDS:** Princeton’s [library guide](https://libguides.princeton.edu/econ-finance/cds) explains the route. Look up each country’s Redcode with entity type “Sov”, then use the five-year spread field.
- **State-owned companies:** the EMBI Global Diversified family [includes bonds of fully state-owned issuers](https://jpmorgan.com/content/dam/jpm/cib/complex/content/markets/composition-docs/jpmorgan-emerging-markets-bond-index-global-diversified.pdf). Where a sovereign-only spread exists, please send it too. This may matter most for India and China.
- **Not useful:** local-currency yields, ratings, regional composites, and gaps filled by interpolation.

## Countries, in priority order

| Priority | Countries | Why |
| --- | --- | --- |
| 1. Comparison countries | Georgia, Iraq, Mongolia, Senegal, Zambia; and Armenia, Maldives, Qatar, United Arab Emirates | They had no main system, launched late, or have an unconfirmed date. The study has almost no comparison group without them |
| 2. Launches 2015–2023 | Bahrain, Costa Rica, Egypt, Ghana, Hungary, India, Indonesia, Jordan, Kazakhstan, Kenya, Malaysia, Morocco, Oman, Pakistan, Paraguay, Philippines, Romania, Saudi Arabia, South Africa, Sri Lanka, Thailand, Türkiye, Uruguay, Uzbekistan | 24 launches with no EMBIG data now. These decide whether the study is feasible |
| 3. Early launches | China, Nigeria, Poland, Vietnam; and Chile before 2016 | Useful only if the series starts at least two years before launch |
| 4. Cross-check | Argentina, Brazil, Colombia, Ecuador, Peru; and Chile from 2016 | EMBIG is in hand from a free source. A licensed copy would settle known discrepancies, such as Argentina in April 2020 |
| 5. Low value | Mexico, South Korea | Launched before the sample starts |

For CDS, nothing is in hand for any country, so priority 4 countries move up to priority 2.

## How much data is enough

A launch country counts only if it has at least 24 months of data before launch and 24 after. Three count now: Argentina, Brazil and Peru.

| What comes back, in one series | What the paper can do |
| --- | --- |
| 25 or more launch countries **and** at least 5 comparison countries | Worth pursuing as a causal design, once launch dates and comparison countries are verified |
| 15 to 24 launch countries, or fewer than 5 comparison countries | Report spreads descriptively; keep ratings as the main outcome |
| Fewer than 15 launch countries | Remove borrowing costs from the title and claims |

- **The EMBIG target is 22 more launch countries.** At most 33 are available, 24 of them in priority 2.
- **Launches alone are not enough.** Comparison countries must be observed to the end of the sample and have a verified payment history.
- **EMBIG and CDS cannot be added together** to reach 25. They are separate outcomes.
- **What 25 would buy:** a rough simulation puts the smallest detectable change at 12–19% of the spread, or about 35–55 basis points on a 300-point spread. It uses the few series in hand and ignores crises, so treat it as optimistic.
- **More data does not fix everything.** Governments still choose when to launch, so the causal caveats in the [referee report](https://claude.ai/artifact/PsH5HgApbebJmYSbJLdwMh) remain.

## File layout

One row per country, date and series, as CSV or Excel. Leave missing values blank, and do not carry forward old values.

```csv
iso3,date,series,value_bp,aggregation,index_or_clause,provider,series_code
GEO,2015-03-31,embigd_stripped,312.4,month_end,EMBIGD,Datastream,
ZAF,2015-03-31,cds_5y_usd,205.1,month_end,CR,Markit,
```

The two rows show the format only; the values are invented. Please also send the original export, the download date and the provider’s series definitions.

## Before anyone downloads

- [ ] Ask which countries and start dates are covered. Coverage by country was not checked for this request.
- [ ] Confirm that the co-author may receive the data under the licence.
- [ ] Ask whether results, charts and derived data may be published, and what a journal’s replication file may contain.
