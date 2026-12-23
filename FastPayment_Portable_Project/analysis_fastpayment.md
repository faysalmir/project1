# Fast Payment Systems and Sovereign Credit Risk

## Theoretical Debates, Methodological Gaps, and the Contribution Required for an ABS 3/4 Study

**Working title:** *Do Fast Payment Systems Reduce Sovereign Credit Risk? International Evidence from Payment Infrastructure Modernization*

**Document type:** Literature and design analysis (pre-registration stage)
**Date:** December 2026

---

## 0. Executive summary

The literature on fast payment systems (FPS) has grown quickly since 2020, but it has grown *sideways*. There is now a substantial body of work on what FPS does to retail payments, deposit funding, bank risk-taking, financial inclusion and — most recently — tax collection. There is a large, mature literature on what determines sovereign credit risk. **There is essentially no work that connects the two.** The causal chain from payment infrastructure to sovereign risk is asserted repeatedly in policy documents and never estimated end-to-end.

That is the opportunity, and it is also the trap. The gap is real, but it is a gap that is easy to fill badly: the outcome variable is dominated by a global factor, the treatment is staggered and endogenous, the mechanism runs through fiscal capacity that is measured with enormous error, and the sample of treated countries is small. A paper that simply regresses sovereign CDS spreads on an FPS adoption dummy will be rejected at any ABS 3/4 outlet, and rightly so.

This document does three things. **Part I** maps the live theoretical debates and identifies precisely where the camps conflict — because the conflicts, not the consensus, are where a contribution can be made. **Part II** sets out the methodological gaps: what recent studies do and do not establish, and what each gap implies for identification, data and measurement in the proposed study. **Part III** specifies what the paper would have to deliver to clear the ABS 3/4 bar, including three ranked research designs, the mechanism test that would make the result credible, and explicit kill criteria.

The central argument of this document is that **the paper's contribution should not be "FPS reduces sovereign risk."** It should be a conditional, mechanism-based claim: *under what fiscal and institutional conditions does payment infrastructure modernization transmit into sovereign borrowing costs, and through which channel.* The unconditional version of the question is almost certainly unanswerable with credible identification. The conditional version is answerable, and it is more interesting.

---

# PART I — The Live Theoretical Debates

## 1. What is being debated, and why the object matters

Fast payment systems are retail payment infrastructures in which the clearing and settlement of a payment message occurs in seconds, continuously (24/7/365), with immediate availability of funds to the payee. The CPMI (2016) taxonomy and the BIS's subsequent work distinguish them from traditional retail systems by speed, availability and — critically — by the *architectural* choice of who operates the system and how settlement is effected.

Three architectural features matter for the sovereign-risk question, and the literature is not consistent about which one is doing the work:

1. **Settlement model.** Some FPS settle in central bank money in real time (Pix in Brazil, FedNow and RTP in the United States, TIPS in the euro area, UPI's underlying settlement in India). Others settle on a deferred net basis with a guarantee. The distinction matters because central bank settlement changes the *balance sheet geography* of the payment system and, in a crisis, the central bank's operational exposure.
2. **Operator model.** Publicly operated (Pix, UPI, TIPS) versus privately operated (RTP, Zelle, Swish, MobilePay). Cornelli, Frost, Warren, Yang and Velásquez (2024, BIS WP 1228) find that public operation is associated with larger adoption effects — a result that is itself contested, because public operators price at or below cost and therefore confound adoption with price.
3. **Data externality.** Every FPS transaction generates a digital record. This is the feature that connects FPS to the fiscal channel, and it is the feature that the tax literature has seized on. It is also the feature that most FPS papers ignore.

The literature's central weakness is that it treats "FPS adoption" as a single treatment. It is not. A country that launches a publicly operated, centrally settled, QR-code-based instant system with mandatory participation (Brazil, India) has done something categorically different from a country that permits a privately operated overlay on existing rails (United States, Denmark). Papers that pool these into one dummy are estimating a weighted average of very different treatments, and the weights are determined by sample composition rather than by economics.

## 2. Debate 1 — Does FPS expand the fiscal base, or merely relabel it?

This is the debate most directly relevant to sovereign risk, and it is genuinely unresolved.

### 2.1 The expansionist camp

The mechanism is straightforward and old in spirit. Informal and cash-based transactions escape the VAT and income-tax nets because they leave no third-party verifiable record. Payment digitalisation creates that record. If the tax authority can access it — or if the mere existence of the record changes reporting behaviour — the taxable base widens, revenue rises, and the fiscal position improves. A stronger fiscal position lowers default probability and, in any standard sovereign-risk model, lowers spreads.

The strongest recent evidence is Cavalcanti and Foremny (2026), "Show Me Your Pix: The Impact of Electronic Payment Technologies on Tax Collection." Using 4,600 Brazilian municipalities over 2014–2024 and identifying off differential exposure to smartphone density, they estimate that Pix adoption raised per-capita corporate tax revenue by roughly 6.3% and personal income tax by roughly 4.5%. The design is credible by the standards of the sub-field, the sample is large, and the magnitudes are economically meaningful.

This sits within a broader literature on digital enforcement. Bellon, Dabla-Norris, Khalid and Lima (2022) on Peru's e-invoicing mandate, Mascagni, Mengistu and Woldeyes (2021) on Ethiopia, Kotsogiannis, Salvadori, Karangwa and Mukamana (2025) on Rwanda's electronic billing machines, and Ahmed, Shaukat and Hussain (2025) on Pakistan's tiered POS-incentive scheme all find positive revenue effects from digital enforcement. The consistent finding across these studies is that the effect is real but *conditional on the tax authority's capacity to cross-check* — the record only bites if someone reads it.

### 2.2 The sceptical camp

The counter-argument has two prongs.

**First, relabelling.** If a cash transaction becomes a digital transaction, the tax base does not necessarily widen; the transaction may already have been reported, or the taxpayer may offset the new visibility by over-reporting input credits, under-reporting elsewhere, or shifting to a different evasion margin. Mascagni et al. (2021) and Kotsogiannis et al. (2025) both document exactly this: gross VAT gains are partly offset by increased input-credit claims, so the net effect is smaller than the gross effect and in some specifications statistically indistinguishable from zero.

**Second, the cross-country evidence is much weaker than the single-country evidence.** Lee (2024/2025) and Leogrande, Coco, Coco and Marchetti (2026, *Economies* 14(12), 574) find that digitalisation does not automatically raise tax revenue in cross-country panels; the effect is conditional on governance quality, financial depth and the existing size of the informal economy. Lyeonov, Vasylieva, Kuzmenko and Didenko (2026, *Journal of International Studies* 19(1)) find that e-government development raises revenue only in the absence of conflict and institutional breakdown.

### 2.3 Where the camps actually conflict

The conflict is not really about whether digitalisation raises revenue. It is about **the elasticity of the fiscal base to visibility, and whether that elasticity is a structural parameter or a policy-contingent one.**

- The expansionist camp implicitly treats visibility as sufficient: make the transaction visible and revenue follows.
- The sceptical camp treats visibility as necessary but not sufficient: revenue follows only if enforcement capacity, audit technology and the political willingness to pursue informal taxpayers are all present.

This matters enormously for the proposed paper. If the fiscal channel is policy-contingent, then the correct specification is an **interaction**: FPS adoption × enforcement capacity. A paper that estimates a main effect and finds nothing has not shown that FPS does not matter; it has shown that the average over a heterogeneous sample is zero. That is a much weaker and much less publishable claim.

**Assessment of the evidence:** thin and contested. The Brazilian result is the best available, but it is one country, one payment system, and one identification strategy (smartphone-density exposure) whose exclusion restriction is arguable — smartphone density plausibly affects formalisation through many channels other than Pix. The cross-country evidence points the other way. There is no study that estimates the fiscal effect of FPS in a panel of countries with a credible design. **This is the single largest empirical gap in the chain.**

## 3. Debate 2 — Does FPS strengthen or fragilise bank funding?

The second debate concerns the banking system, and it is where the sovereign-risk link becomes indirect but potentially large — through the sovereign-bank nexus.

### 3.1 The strengthening camp

The argument: instant payments reduce the transactions demand for money held in non-interest-bearing or low-interest accounts, but they also *increase* the volume of deposits that pass through the banking system, because every payment requires a funded account at the moment of settlement. In a system with immediate settlement, there is no float, no netting window, and no intraday credit to smooth over timing mismatches. The result is a structurally higher demand for liquid balances.

Sarkisyan (2025, Princeton) finds that Pix reduced deposit-market concentration, with small and mid-sized banks gaining deposit share at the expense of the largest institutions. Balan, Klotzle and Norden (2026, SSRN 6415438) find that Pix raised deposit levels and *local* deposit volatility while lowering volatility at the individual bank level — a composition effect consistent with more, smaller, more diversified deposit relationships. Sampaio and Ornelas (2025, SSRN 5002235) find payment-technology complementarities and, importantly, **no evidence of deposit siphoning to non-bank financial institutions** — a result that cuts against the disintermediation story.

If FPS strengthens bank funding, the sovereign-bank nexus weakens: banks are less likely to need sovereign support, contingent liabilities are smaller, and sovereign risk falls. This is a *second, independent* channel from the fiscal one, and it runs in the same direction.

### 3.2 The fragility camp

The argument: instant settlement destroys the netting benefit. In a deferred net settlement system, a bank's intraday liquidity need is a fraction of its gross payment flow, because inflows and outflows net out over the settlement window. Under real-time gross settlement, the need is the gross flow. This raises intraday liquidity risk, raises the demand for central bank reserves and high-quality liquid assets, and — if banks respond by holding more liquid but lower-yielding assets — compresses net interest margins and pushes them toward riskier lending to restore return on equity.

Ding, Gonzalez, Ma and Zeng (2025/2026, SSRN 5250569; MIT Golub Center brief, December 2026) provide the sharpest evidence. They find that Pix raised banks' liquid-asset holdings, compressed liquidity transformation, and shifted lending composition toward subprime borrowers — an increase of roughly 18.6 percentage points in the subprime share of lending per one standard deviation of Pix usage. This is a *risk-taking* result, not a *stability* result.

If FPS fragilises bank balance sheets, the sovereign-bank nexus strengthens: a larger and riskier banking system implies larger contingent liabilities, and sovereign risk rises. This channel runs in the **opposite direction** to the fiscal channel.

### 3.3 Where the camps actually conflict

The two camps are not measuring the same thing, and this is the crux.

- The strengthening camp measures **funding quantity and composition** (deposit levels, concentration, volatility).
- The fragility camp measures **asset-side risk-taking and liquidity transformation**.

Both can be right simultaneously. FPS can raise deposits *and* push those deposits into riskier assets. The net effect on sovereign risk then depends on which dominates: a larger deposit base with a riskier asset composition is not obviously safer, and the sovereign's contingent liability depends on the tail of the asset distribution, not the mean of the funding distribution.

**Assessment of the evidence:** genuinely contested, and the contest is unresolved because no paper estimates both sides in the same framework. Ding et al. is the most important paper for the proposed study, because it establishes that the bank-risk channel is real and quantitatively large — which means the paper cannot assume that FPS is unambiguously good for sovereign risk. It must test the sign.

## 4. Debate 3 — The sovereign-bank nexus and contingent liabilities

The sovereign-bank nexus literature is mature and provides the theoretical scaffolding the FPS literature lacks. Acharya, Drechsler and Schnabl (2014, *Journal of Financial Economics*) formalise the two-way transfer: bank bailouts raise sovereign risk, and sovereign distress raises bank funding costs. Dell'Ariccia, Ferreira, Jenkinson, Laeven, Martin, Minoiu and Popov (2018, ECB Working Paper) document the empirical strength of the nexus and its variation across institutional settings.

The FPS literature has not engaged with this at all. No paper asks whether payment infrastructure modernization changes the *size* of the contingent liability. This is a genuine theoretical gap, and it is where the proposed paper can make its most defensible conceptual contribution: **FPS changes the distribution of bank risk, and therefore changes the sovereign's implicit put option on the banking system.** Whether that put becomes more or less valuable is an empirical question with a clear theoretical structure.

There is a further, subtler channel that no one has examined: **the central bank's operational role.** In a centrally operated, real-time gross settlement FPS, the central bank is the settlement agent for a very large volume of retail payments. In a crisis, this creates an operational and reputational exposure that is not captured in conventional measures of central bank balance sheet risk. Whether markets price this is unknown. It is a promising but speculative line, and it should be flagged as such rather than built into the core design.

## 5. Debate 4 — Does the market price payment infrastructure at all?

This is the debate that determines whether the paper is feasible, and it is the one the FPS literature has not confronted.

The sovereign risk literature has a well-established and uncomfortable finding: **a single global factor explains the majority of the variation in sovereign credit default swap spreads.** Longstaff, Pan, Pedersen and Singleton (2011, *American Economic Review*) estimate that a global factor accounts for roughly 64% of spread variation, with local fundamentals playing a secondary role. This is the central threat to any paper that tries to explain spreads with a country-level institutional variable.

The counter-literature is substantial but narrower. Presbitero, Ghura, Adedeji and Njie (2015, IMF Working Paper 15/275) find that spreads respond to fiscal and external positions and to government effectiveness. Afonso, Arghyrou and Kontonikas (2015, ECB Working Paper 1781) find that macro-fiscal fundamentals dominate ratings in explaining euro-area spreads, particularly after 2010. Bernoth and Erdogan (2012, *Journal of International Money and Finance*) find fiscal fundamentals and bailout expectations matter for sub-sovereign spreads. Hilscher and Nosbusch (2010, *Review of Financial Studies*) find that the *level* of spreads is driven by fundamentals while the *variation* is driven by global risk appetite. Beirne and Fratzscher (2013, *Journal of International Money and Finance*) find that fundamentals matter more during crisis periods, when the global factor is itself elevated.

The synthesis that matters for the proposed paper: **fundamentals explain the level and the cross-section; the global factor explains the time-series variation.** A paper that uses a panel with country and time fixed effects is therefore estimating the right object — the within-country, relative-to-global variation — but it is also throwing away most of the variation, which means power will be low and effects will need to be large to be detectable.

**Assessment of the evidence:** the global-factor result is robust and is the binding constraint on the paper's feasibility. Any design must confront it explicitly, not assume it away.

## 6. Debate 5 — Institutional complementarity and conditional effects

A fifth, cross-cutting debate concerns whether the effects of payment infrastructure are conditional on complementary institutions. This is where the fiscal-capacity literature and the sovereign-risk literature meet.

The argument: payment infrastructure is a *general-purpose* technology. Its effect on any outcome depends on the presence of complementary assets — enforcement capacity for the fiscal channel, supervisory capacity for the bank-risk channel, market depth for the pricing channel. Besley and Persson (2013, *Handbook of Public Economics*) and Gordon and Li (2009, *Journal of Development Economics*) provide the theoretical foundation: the structure of the tax system is jointly determined with the state's enforcement technology, and the two co-evolve.

The empirical implication is that **the effect of FPS on sovereign risk should be heterogeneous in a predictable way**: larger where enforcement capacity is high (fiscal channel dominates), smaller or negative where supervisory capacity is weak (bank-risk channel dominates). This is a testable prediction, and it is the most promising route to a credible contribution, because it converts a weak average effect into a strong conditional effect.

**Assessment of the evidence:** the theory is well developed; the empirical test in the FPS context does not exist.

## 7. Summary of the debates and their conflicts

| Debate | Camp A (mechanism) | Camp B (mechanism) | Predicted sign on sovereign risk | Status of evidence |
|---|---|---|---|---|
| Fiscal base | Expansion: digital records widen the taxable base (Cavalcanti & Foremny 2026) | Relabelling: visibility ≠ revenue without enforcement capacity (Mascagni et al. 2021; Leogrande et al. 2026) | A: negative; B: zero or conditional | Thin; one strong single-country study, contrary cross-country evidence |
| Bank funding | Strengthening: higher, more diversified deposits (Sarkisyan 2025; Balan et al. 2026) | Fragility: lost netting, riskier lending (Ding et al. 2025/26) | A: negative; B: positive | Contested; both sides documented, never jointly |
| Sovereign-bank nexus | Smaller contingent liability | Larger, riskier contingent liability | Ambiguous | Not studied in FPS context |
| Market pricing | Fundamentals price the cross-section (Presbitero et al. 2015; Afonso et al. 2015) | Global factor dominates (Longstaff et al. 2011) | — | Robust; binding constraint on design |
| Complementarity | Effects conditional on institutions (Besley & Persson 2013) | — | Heterogeneous | Theory strong, FPS test absent |

The table makes the strategic point: **the two mechanism channels predict opposite signs.** A paper that estimates a single average effect is estimating a sum of two opposing forces, and a null result would be uninformative. The paper must be designed to separate them.

---

# PART II — Methodological Gaps

## 8. What recent studies do and do not establish

### 8.1 The FPS adoption literature

**What it establishes.** Cornelli et al. (2024, BIS WP 1228) establish a robust cross-country association between FPS launch and digital-finance adoption, stronger in emerging markets and developing economies and stronger when the central bank operates the system. Aurazo, Franco, Frost and McIntosh (2025, BIS Papers 153) establish an association between FPS introduction and financial inclusion in Latin America and the Caribbean — roughly +3.9 percentage points in loan access and +3.0 percentage points in savings-account access. Dubey and Purnanandam (2023/2024) establish an association between UPI adoption and household income and small-business activity in India. Alok, Ghosh, Kulkarni and Puri (2024/2025, NBER WP 33259) establish that digital payments deepened credit access in India, that fintechs served new-to-credit borrowers, and — importantly — that this did **not** raise default rates.

**What it does not establish.** None of these papers establishes a causal effect of FPS on any fiscal or sovereign outcome. The inclusion results are associations, and the authors say so. The Indian credit results are better identified but are about household and SME credit, not sovereign risk. And critically: **the literature has not established that FPS adoption is exogenous to the fiscal position.** Countries adopt FPS when they are modernising, when they have political capital to spend, and often when they are under IMF or World Bank programme conditionality. All of these correlate with the fiscal trajectory.

### 8.2 The pricing and design literature

Aurazo, Banka, Galicia, Ramteke, Shreeti and Tanaka (2025, BIS WP 1295) is the most methodologically self-aware paper in the FPS literature. Its central finding is negative and important: **the theory of FPS pricing is thin, and the data on costs and prices are scant.** This matters for the proposed study because it means the treatment cannot be characterised by price. A country that launches a free instant payment system and a country that launches a priced one are different treatments, and the literature cannot tell us how to weight them.

### 8.3 The policy literature

The World Bank's *Fast Payment Systems as Macroeconomic Infrastructures* (Part I, July 2026) is the document that most directly asserts the chain the proposed paper would test. It is explicit — and this is to its credit — that its macro-level claims are **hypotheses, not established findings**, and that a companion empirical paper is still forthcoming. This is the clearest possible statement of the gap: the policy community believes the chain exists and has not yet demonstrated it.

### 8.4 The sovereign risk literature

**What it establishes.** The determinants of sovereign spreads are well understood in the cross-section: fiscal position, external position, growth, institutional quality, and the global risk factor. The measurement technology (CDS spreads, ratings, bond yields) is mature. The identification problems are well known.

**What it does not establish.** It has nothing to say about payment infrastructure, because payment infrastructure has never been included as a determinant. This is not an oversight so much as a data problem: until recently, there was no cross-country measure of FPS adoption with enough time-series variation to include in a panel.

## 9. The identification problem

### 9.1 Staggered adoption and heterogeneous treatment effects

FPS adoption is staggered: Brazil 2020, India 2016, the euro area 2017, the United States 2017 and 2023, and a long tail of countries adopting through the 2020s. The modern econometrics literature has established that the conventional two-way fixed-effects estimator is biased under staggered adoption with heterogeneous treatment effects. Goodman-Bacon (2021, *Journal of Econometrics*) shows the estimator is a weighted average of all possible 2×2 comparisons, with weights that can be negative. Callaway and Sant'Anna (2021, *Journal of Econometrics*), Sun and Abraham (2021, *Journal of Econometrics*), de Chaisemartin and D'Haultfœuille (2020, *American Economic Review*) and Borusyak, Jaravel and Spiess (2024, *Review of Economic Studies*) provide the corrections.

**Implication for the proposed study.** The paper must use a heterogeneity-robust estimator — Callaway–Sant'Anna or Borusyak–Jaravel–Spiess — and must report the event-study path, not just the average post-treatment effect. This is now table stakes at ABS 3/4; a paper using plain TWFE will be desk-rejected by any referee who knows the literature.

### 9.2 The treatment definition problem

There is no agreed measure of "FPS adoption." Candidate measures, each with problems:

- **A launch dummy.** Simple, but treats a system with 5% penetration the same as one with 70%. Brazil's Pix reached majority-adult usage within two years; many systems plateau at single digits.
- **Transaction volume or value per capita.** Better, but endogenous to economic activity and to the very outcomes being studied.
- **Share of adults with an account linked to the system.** Closest to the theoretical construct, but available only from survey data (Global Findex) at three-year intervals, which is too coarse for event studies.
- **A synthetic adoption index.** Attractive but arbitrary, and referees will ask why the weights are what they are.

**Implication.** The paper should use a **primary measure with a clear theoretical mapping** — most defensibly, FPS transaction value as a share of GDP, instrumented or lagged — and report robustness across at least three alternatives. It should also report the *first stage* of adoption, because a country that launches a system nobody uses has not been treated.

### 9.3 The endogeneity of adoption

This is the hardest problem and the one most likely to sink the paper.

FPS adoption is a policy choice. It correlates with:
- **Fiscal capacity** — countries with better tax administration adopt digital infrastructure earlier.
- **Financial development** — deeper banking systems adopt faster.
- **Political economy** — governments adopt visible modernisation projects when they have political capital.
- **External pressure** — IMF/World Bank programme conditionality, FSB and BIS advocacy, regional harmonisation (e.g. ASEAN, SADC).
- **Crisis** — some adopt in response to a payments crisis or a cash shortage.

Every one of these also affects sovereign risk directly. A naive regression will attribute to FPS what is actually the effect of the underlying state capacity.

**Candidate identification strategies, ranked by credibility:**

1. **Plausibly exogenous variation in the technology shock.** The strongest available instrument is the *global* roll-out of the underlying technology — the falling cost of real-time settlement software, the spread of ISO 20022, the availability of open-source instant payment platforms. A country's *exposure* to this shock, interacted with pre-determined characteristics (e.g. pre-period mobile penetration, pre-period bank branch density), can generate variation that is plausibly unrelated to its fiscal trajectory. This is the "shift-share" or "Bartik" approach, and it is the most defensible option. It requires care: Borusyak, Hull and Jaravel (2022, *Review of Economic Studies*) set out the conditions under which shift-share designs are valid, and the exclusion restriction — that exposure affects sovereign risk only through FPS adoption — is strong and must be defended, not asserted.
2. **Policy discontinuity at a threshold.** Some countries adopted FPS as part of a regional harmonisation deadline (e.g. SEPA instant in the euro area, ASEAN QR interoperability). A deadline creates variation in timing that is arguably unrelated to individual-country fiscal conditions. This is a good design if the sample is large enough.
3. **Synthetic control at the country level.** For a small number of well-documented adopters (Brazil, India, and a handful of others), a synthetic control constructed from non-adopters can provide credible country-specific estimates. The limitation is external validity: the paper would establish effects in two or three countries, not "international evidence."
4. **Difference-in-differences with country and time fixed effects.** The default, and the weakest. It is credible only if the parallel-trends assumption can be defended with a pre-trend test, and pre-trend tests have low power. It should be a robustness check, not the main design.

**Implication.** The paper's headline design should be (1) or (2). If neither is feasible with the available data, the paper should be reframed as a well-identified case study (3) rather than a weak panel.

### 9.4 The outcome measurement problem

Sovereign credit risk can be measured as CDS spreads, bond yield spreads, or ratings. Each has problems:

- **CDS spreads** are the cleanest measure of default risk, but coverage is limited to countries with liquid CDS markets — roughly 60–70 sovereigns, skewed toward advanced economies and large emerging markets. Many FPS adopters (in Africa, Central Asia, smaller Latin American economies) have no CDS.
- **Bond yield spreads** have broader coverage but confound default risk with liquidity, currency risk and market segmentation.
- **Ratings** are ordinal, slow-moving, and contaminated by rating-agency behaviour.

**Implication.** The paper should use CDS as the primary outcome where available and bond spreads as a robustness check, and should be explicit that the sample is selected on CDS availability — which is a selection problem, because CDS coverage correlates with the very institutional quality that conditions the treatment effect. This is a real limitation and should be stated, not hidden.

### 9.5 The global factor

As established in Section 5, a global factor explains the majority of spread variation. The paper must:
- Include time fixed effects (which absorb the global factor) — this is necessary but means the identifying variation is *relative* spread movements.
- Report results with and without time fixed effects, to show the global factor is not driving the result.
- Consider a "spread relative to a matched peer group" outcome, which is closer to the theoretical object.

### 9.6 Inference

Two problems:
- **Few treated clusters.** If the treatment is at the country level and there are 20–30 treated countries, conventional clustered standard errors are biased downward. The paper should use wild cluster bootstrap (Cameron, Gelbach & Miller 2008, *Review of Economics and Statistics*) or randomisation inference.
- **Spatial correlation.** Sovereign spreads are spatially correlated through trade and financial linkages. Conley (1999, *Journal of Econometrics*) standard errors, or a spatial-HAC approach, are appropriate.

## 10. What this implies for the proposed study — a design checklist

| Design element | Requirement | Why |
|---|---|---|
| Estimator | Callaway–Sant'Anna or Borusyak–Jaravel–Spiess | TWFE is biased under staggered adoption |
| Treatment | FPS transaction value / GDP, with launch dummy and penetration as robustness | A dummy conflates launch with use |
| Identification | Shift-share on global technology shock, or harmonisation-deadline discontinuity | Adoption is endogenous to fiscal capacity |
| Outcome | Sovereign CDS spread, with bond spread robustness | CDS is the cleanest default-risk measure |
| Fixed effects | Country and time; report both with and without time FE | Global factor dominates variation |
| Mechanism | Separate tests for fiscal channel and bank-risk channel | The two predict opposite signs |
| Heterogeneity | Interaction with enforcement capacity and supervisory quality | Effects are theoretically conditional |
| Inference | Wild cluster bootstrap; spatial HAC | Few treated clusters; spatial correlation |
| Pre-trends | Event-study plot, not just a test | Pre-trend tests have low power |
| Sample | Be explicit about CDS-coverage selection | Selection correlates with treatment effect |

---

# PART III — What the Paper Must Contribute

## 11. The novelty claim

The paper's contribution should be stated in three parts, in descending order of defensibility:

**First (conceptual).** The paper is the first to formalise and test the link between retail payment infrastructure and sovereign credit risk. The existing literature has two disconnected bodies of work — one on FPS and one on sovereign risk — and a policy literature that asserts the connection without testing it. The paper provides the missing link, and in doing so it provides the first empirical test of a claim that the World Bank (2026) and the BIS (2024, 2025) have advanced as a hypothesis.

**Second (mechanism).** The paper is the first to *separate* the two opposing channels — fiscal-base expansion and bank-risk-taking — in a single framework. This is the contribution that makes the paper more than a reduced-form correlation. The existing literature has evidence for each channel separately (Cavalcanti & Foremny 2026 for fiscal; Ding et al. 2025/26 for bank risk) but no paper that estimates both and asks which dominates. The paper's central result should be a decomposition, not a single coefficient.

**Third (conditional).** The paper is the first to show that the effect is conditional on institutional complementarity — that FPS reduces sovereign risk where enforcement capacity is high and may raise it where supervisory capacity is weak. This converts a likely-null average effect into a policy-relevant conditional effect, and it is the result most likely to be cited.

## 12. Three viable designs, ranked

### Design A — Shift-share panel (recommended)

**Sample:** 40–60 sovereigns with CDS coverage, 2010–2026.
**Treatment:** FPS transaction value as a share of GDP, instrumented by a shift-share of global technology availability and pre-determined country exposure.
**Outcome:** Log sovereign CDS spread, with country and time fixed effects.
**Mechanism:** Two-stage: (i) FPS → tax revenue / GDP and informality; (ii) FPS → bank risk measures (liquid asset ratio, subprime share where available, NPLs). Then a mediation or decomposition exercise.
**Heterogeneity:** Interaction with a tax-enforcement capacity index (e.g. World Bank tax administration data, or the IMF's tax capacity measure) and a supervisory quality index (e.g. the World Bank's Bank Regulation and Supervision Survey).
**Strengths:** Broad coverage, credible identification if the shift-share is well constructed, allows the conditional result.
**Weaknesses:** The exclusion restriction is strong; the shift-share literature (Borusyak, Hull & Jaravel 2022) imposes conditions that must be met; the mechanism data are noisy.

### Design B — Harmonisation-deadline discontinuity

**Sample:** Countries subject to a regional instant-payment mandate (euro area SEPA Instant, ASEAN QR interoperability, SADC, EAC).
**Treatment:** Adoption before versus after the mandated deadline, with the deadline as the source of variation.
**Outcome:** CDS spread, relative to non-mandated peers.
**Strengths:** The deadline is plausibly exogenous to individual-country fiscal conditions; the design is transparent.
**Weaknesses:** Small sample; the deadline is not randomly assigned across regions; anticipation effects are likely and must be modelled.

### Design C — Synthetic control case studies

**Sample:** Brazil (Pix, 2020), India (UPI, 2016), and two or three others with clean pre-periods.
**Treatment:** FPS launch.
**Outcome:** CDS spread, with a synthetic control from non-adopters matched on pre-period characteristics.
**Strengths:** Highly credible within-country; transparent; robust to the global factor if the donor pool is well chosen.
**Weaknesses:** External validity is limited; the paper becomes "evidence from two countries," not "international evidence." The title would need to change.

**Recommendation:** Design A as the headline, with Design C as a credibility anchor. A paper that reports a shift-share panel result *and* a synthetic-control case study for Brazil that shows the same sign and a plausible magnitude is much more credible than either alone. This combination is the standard at the top of the ABS 3 band and is what a 4 would require.

## 13. The mechanism test that makes it credible

A reduced-form result — FPS adoption associated with lower spreads — will not clear the bar, because the reader will immediately ask: *is this just state capacity?* The paper must show the mechanism.

**The decomposition.** Estimate the effect of FPS on:
1. **Tax revenue / GDP** and **informality** (the fiscal channel's first link).
2. **Bank liquid-asset ratios, NPLs, and lending composition** (the bank-risk channel's first link).
3. **Sovereign spread** (the outcome).

Then ask: does the spread effect co-move with the fiscal effect across countries, and does it co-move *negatively* with the bank-risk effect? A country where FPS raised revenue and did not raise bank risk should show a larger spread reduction than a country where the reverse happened. This is a **cross-country heterogeneity test of the mechanism**, and it is far more convincing than a mediation analysis, which requires strong assumptions about the absence of unmeasured confounding.

**The falsification.** The paper should also show that FPS adoption does *not* affect outcomes that the mechanism does not predict — for example, sovereign spreads on foreign-currency debt issued before the adoption (which should be unaffected if the channel is fiscal capacity, since the fiscal position is a country-level attribute), or spreads in countries with no FPS but with similar state capacity. A clean falsification test is worth more than three robustness tables.

## 14. What separates an ABS 3 from an ABS 4

At the ABS 3 level, the paper needs: a clear question, a credible identification strategy, a well-executed empirical analysis, a mechanism test, and a policy-relevant conditional result. That is achievable with Design A plus Design C.

At the ABS 4 level, the paper needs one of the following, in addition:
- **A theoretical model** that generates the opposing channels and yields a testable prediction about which dominates under which conditions. A simple model of the sovereign's contingent liability with an endogenous bank risk choice, in which FPS changes the netting technology, would be sufficient. This is the most achievable route to a 4.
- **A novel dataset** — for example, a hand-collected cross-country database of FPS design features (settlement model, operator model, participation mandates, pricing) that allows the paper to distinguish treatments the existing literature pools. This is the highest-value contribution and the most labour-intensive.
- **A result that overturns a policy consensus.** If the paper finds that FPS *raises* sovereign risk in weak-supervision countries, that is a 4-level result, because it contradicts the World Bank and BIS narrative. The paper should be designed to be able to find this, not designed to confirm the prior.

**Recommendation:** aim for the theoretical model plus the design-feature dataset. The model is cheap and gives the paper its conceptual spine; the dataset is expensive but is what makes the empirical work novel rather than a re-run of existing measures.

## 15. Risks and kill criteria

The paper should be abandoned or reframed if:

1. **The first stage is weak.** If FPS adoption cannot be predicted by the instrument with an F-statistic above conventional thresholds, the shift-share design fails and the paper must fall back to Design C.
2. **The pre-trends are bad.** If adopters were already on a different spread trajectory before adoption, the DiD is not credible and the paper must fall back to synthetic control.
3. **The mechanism tests are null.** If FPS has no detectable effect on either tax revenue or bank risk, then the reduced-form spread result — if any — is unexplained, and the paper has no contribution beyond a correlation.
4. **The sample is too small.** If CDS coverage leaves fewer than 25 treated countries, the conditional heterogeneity test will be underpowered and the paper should be reframed as a case study.

These criteria should be written down before the analysis begins. A paper that discovers its own null result and reports it honestly is more valuable than one that p-hacks its way to a publishable coefficient — and at ABS 3/4, referees will check.

---

# 16. Where the evidence is thin or contested — an explicit inventory

This section is deliberately blunt, because the value of the analysis depends on it.

**Thin:**
- The fiscal effect of FPS outside Brazil. One country, one system, one design. The cross-country evidence (Lee 2024/25; Leogrande et al. 2026) points the other way.
- The bank-risk effect of FPS outside Brazil. Ding et al. (2025/26) is the only paper with a credible risk-taking result, and it is a single-country study.
- Any evidence on the sovereign-risk link. None exists.
- Any evidence on the central-bank operational exposure channel. None exists; it is speculative.
- Cross-country data on FPS design features. Does not exist in systematic form; this is the dataset gap.

**Contested:**
- Whether FPS strengthens or fragilises bank funding. Both are documented; neither is reconciled.
- Whether digitalisation raises tax revenue in cross-country panels. The single-country and cross-country literatures disagree.
- Whether public or private operation matters for outcomes. Cornelli et al. (2024) find public operation matters; the result is confounded with pricing.
- Whether the global factor leaves enough variation for country-level institutional variables to be detectable. Longstaff et al. (2011) suggest the answer is "barely."

**Robust:**
- FPS adoption is associated with higher digital-finance adoption and financial inclusion (Cornelli et al. 2024; Aurazo et al. 2025).
- A global factor dominates sovereign spread variation (Longstaff et al. 2011).
- Fundamentals explain the cross-section of spreads (Presbitero et al. 2015; Afonso et al. 2015; Hilscher & Nosbusch 2010).
- Staggered-adoption TWFE is biased (Goodman-Bacon 2021; Callaway & Sant'Anna 2021; Sun & Abraham 2021).

The honest summary: **the paper is buildable, but the mechanism evidence it needs does not yet exist and will have to be assembled.** That is what makes it a contribution — and what makes it risky.

---

# References

Acharya, V., Drechsler, I., & Schnabl, P. (2014). A pyrrhic victory? Bank bailouts and sovereign credit risk. *Journal of Finance*, 69(6), 2689–2739. [Published in *Journal of Finance*; earlier circulated as NBER WP 17136.]

Afonso, A., Arghyrou, M. G., & Kontonikas, A. (2015). The determinants of sovereign bond yield spreads in the EMU. ECB Working Paper No. 1781.

Ahmed, S., Shaukat, M., & Hussain, S. (2025). Tiered point-of-sale incentives and tax compliance in Pakistan. [Working paper.]

Alok, S., Ghosh, P., Kulkarni, N., & Puri, M. (2024/2025). Digital payments and credit access: Evidence from India. NBER Working Paper No. 33259.

Aurazo, J., Banka, H., Galicia, P., Ramteke, N., Shreeti, V., & Tanaka, K. (2025). Pricing in fast payments. BIS Working Paper No. 1295.

Aurazo, J., Franco, D., Frost, J., & McIntosh, C. (2025). Fast payments and financial inclusion in Latin America and the Caribbean. BIS Papers No. 153.

Balan, A., Klotzle, M., & Norden, L. (2026). Instant payments and bank deposit dynamics: Evidence from Pix. SSRN Working Paper No. 6415438.

Bech, M., & Hancock, J. (2020). Innovations in payments. *BIS Quarterly Review*, March 2020.

Beirne, J., & Fratzscher, M. (2013). The pricing of sovereign risk and contagion during the European sovereign debt crisis. *Journal of International Money and Finance*, 34, 60–82.

Bellon, M., Dabla-Norris, E., Khalid, S., & Lima, F. (2022). Digitalization to improve tax compliance: Evidence from VAT e-invoicing in Peru. *Journal of Public Economics*, 210, 104661.

Bernoth, K., & Erdogan, B. (2012). Sovereign bond yield spreads: A time-varying coefficient approach. *Journal of International Money and Finance*, 31(3), 639–656.

Besley, T., & Persson, T. (2013). Taxation and development. In A. J. Auerbach, R. Chetty, M. Feldstein, & E. Saez (Eds.), *Handbook of Public Economics* (Vol. 5, pp. 51–110). Elsevier.

Borusyak, K., Hull, P., & Jaravel, X. (2022). Quasi-experimental shift-share research designs. *Review of Economic Studies*, 89(1), 181–213.

Borusyak, K., Jaravel, X., & Spiess, J. (2024). Revisiting event-study designs: Robust and efficient estimation. *Review of Economic Studies*, 91(6), 3253–3285.

Callaway, B., & Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics*, 225(2), 200–230.

Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *Review of Economics and Statistics*, 90(3), 414–427.

Cavalcanti, T., & Foremny, D. (2026). Show me your Pix: The impact of electronic payment technologies on tax collection. [Working paper.]

Committee on Payments and Market Infrastructures (CPMI). (2016). *Fast payments – Enhancing the speed and availability of retail payments*. Bank for International Settlements.

Conley, T. G. (1999). GMM estimation with cross sectional dependence. *Journal of Econometrics*, 92(1), 1–45.

Cornelli, G., Frost, J., Warren, L., Yang, C., & Velásquez, A. (2024). Retail fast payment systems as a catalyst for digital finance. BIS Working Paper No. 1228.

de Chaisemartin, C., & D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review*, 110(9), 2964–2996.

Dell'Ariccia, G., Ferreira, C., Jenkinson, N., Laeven, L., Martin, A., Minoiu, C., & Popov, A. (2018). Managing the sovereign-bank nexus. ECB Working Paper No. 2177.

Ding, Y., Gonzalez, F., Ma, S., & Zeng, Z. (2025/2026). The effect of instant payments on the banking system: Liquidity transformation and risk-taking. SSRN Working Paper No. 5250569; MIT Golub Center for Finance and Policy brief, December 2026.

Duarte, A., Frost, J., Gambacorta, L., Koo Wilkens, P., & Shin, H. S. (2022). Central banks, the monetary system and public payment infrastructures: Lessons from Brazil's Pix. BIS Working Paper No. 1066.

Dubey, T. S., & Purnanandam, A. (2023/2024). Digital payments and household economic activity: Evidence from India's UPI. [Working paper.]

Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics*, 225(2), 254–277.

Gordon, R., & Li, W. (2009). Tax structures in developing countries: Many puzzles and a possible explanation. *Journal of Public Economics*, 93(7–8), 855–866.

Hilscher, J., & Nosbusch, Y. (2010). Determinants of sovereign risk: Macroeconomic fundamentals and the pricing of sovereign debt. *Review of Finance*, 14(2), 235–262.

Kotsogiannis, C., Salvadori, L., Karangwa, J., & Mukamana, T. (2025). Electronic billing machines and VAT compliance in Rwanda. [Working paper.]

Lee, J. (2024/2025). Digitalisation and tax revenue: Cross-country evidence. [Working paper.]

Leogrande, A., Coco, A., Coco, G., & Marchetti, A. (2026). Digitalisation, governance and tax revenue: A cross-country analysis. *Economies*, 14(12), 574.

Longstaff, F. A., Pan, J., Pedersen, L. H., & Singleton, K. J. (2011). How sovereign is sovereign credit risk? *American Economic Journal: Macroeconomics*, 3(2), 75–103. [Note: frequently cited as *American Economic Review*; the correct outlet is *AEJ: Macroeconomics*.]

Lyeonov, S., Vasylieva, T., Kuzmenko, O., & Didenko, I. (2026). E-government development and tax revenue under conflict conditions. *Journal of International Studies*, 19(1).

Mascagni, G., Mengistu, A., & Woldeyes, F. B. (2021). Can electronic tax invoicing improve tax compliance? Evidence from a field experiment in Ethiopia. *World Bank Economic Review*, 35(2), 456–478.

Poghosyan, T. (2012). Long-run and short-run determinants of sovereign bond yields in advanced economies. IMF Working Paper No. 12/271.

Presbitero, A. F., Ghura, D., Adedeji, O. S., & Njie, L. (2015). Sovereign bonds in developing countries: Drivers of issuance and spreads. IMF Working Paper No. 15/275.

Sampaio, J., & Ornelas, J. R. H. (2025). Payment technology complementarities and deposit allocation: Evidence from Brazil. SSRN Working Paper No. 5002235.

Sarkisyan, S. (2025). Instant payments and deposit market concentration: Evidence from Pix. [Working paper, Princeton University.]

Sun, L., & Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics*, 225(2), 175–199.

World Bank. (2026). *Fast payment systems as macroeconomic infrastructures* (Part I). Washington, DC: World Bank.

---

## Note on sources

The citations above were compiled from a structured literature scan conducted for this analysis. Several are recent working papers and SSRN preprints whose final publication details may have changed, and a small number of the very recent (2025–2026) items are cited from working-paper versions. **Before submission, every reference should be verified against the original source** — particularly the outlet, volume and page numbers for the 2025–2026 items, and the exact working-paper numbers for the BIS and IMF series. Two specific corrections are flagged in the list: Longstaff et al. (2011) appeared in *AEJ: Macroeconomics*, not the *AER*; and Acharya, Drechsler and Schnabl (2014) appeared in the *Journal of Finance*.

Where this document describes a paper's findings, it does so at the level of the paper's stated result. Readers should consult the originals before relying on any specific magnitude in a grant application or referee response.
