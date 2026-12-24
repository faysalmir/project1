# Fast Payment System Adoption and Sovereign Credit Risk: Critical Investigation & Verified Literature Matrix

> **Date:** 2026-12-24  
> **Scope:** Critical evaluation of whether domestic fast payment system (FPS) adoption affects sovereign credit risk, mapping published studies, working papers, theoretical mechanisms, evidentiary tiers, and unresolved gaps across payment infrastructure, financial inclusion, formalization, fiscal capacity, financial stability, and sovereign borrowing costs.

---

## 1. Bottom-Line Assessment

**Does domestic fast payment system (FPS) adoption affect sovereign credit risk?**  
At present, **there is no direct, causally identified empirical evidence that domestic FPS adoption lowers (or raises) sovereign credit risk** (measured via sovereign CDS spreads, foreign-currency bond spreads, or credit ratings). However, **adjacent literatures establish strong, sometimes conflicting links** across individual segments of the causal chain—payment rails, financial inclusion, informality, fiscal capacity, banking stability, and sovereign borrowing costs.

**Is the proposed research question a defensible contribution?**  
**Yes—with a critical caveat.** Studying whether FPS adoption affects sovereign credit risk bridges a genuine, unaddressed gap between payments/fintech economics and sovereign debt pricing. It is defensible **only if** the study:

1. Treats the **net sign as theoretically ambiguous** (testing both credit-enhancing fiscal/growth channels and credit-weakening bank-run/risk-taking channels).
2. Explicitly distinguishes **true sovereign credit risk** (e.g., FX bond spreads, sovereign CDS) from **mechanical bank liquidity demand** for domestic sovereign bonds (HQLA hoarding).
3. Addresses **institutional endogeneity** (FPS launches often coincide with broader central bank modernization, GovTech reforms, and macro-financial stabilization).

---

## 2. Established Evidence vs. Proposed Mechanisms

The literature separates cleanly into three evidentiary tiers:

| Tier | Link in Causal Chain | Status & Core Takeaway |
| :--- | :--- | :--- |
| **Established Evidence** | FPS → Banking structure, deposits, and liquidity | Strong micro/bank-level evidence (primarily from Brazil’s Pix) shows FPS lowers deposit concentration, raises deposit betas, reduces banks’ netting capacity, increases liquid-asset hoarding (including government bonds), and shifts remaining lending toward riskier loans ([Ding et al., 2025](https://www.bcb.gov.br/content/publicacoes/WorkingPaperSeries/WP619.pdf); Sarkisyan, WP). |
| **Established Evidence** | Broad digital payments → Growth & informality | Cross-country panel evidence links higher digital payment usage to modest short-run GDP growth and lower informal employment ([Aguilar et al., 2024](https://www.bis.org/publ/work1196.htm)), while mobile money drives long-run household resilience ([Suri & Jack, 2016](https://doi.org/10.1126/science.aah5309)). |
| **Established Evidence** | Shadow economy / fiscal fundamentals → Sovereign risk | Smaller shadow economies and stronger macro-fiscal fundamentals are robustly associated with higher sovereign credit ratings and lower borrowing costs ([Cantor & Packer, 1996](https://doi.org/10.3905/jfi.1996.408185); [Markellos et al., 2016](https://doi.org/10.1016/j.ejor.2015.12.039)). |
| **Established Evidence** | Bank distress → Sovereign credit risk | Contingent liabilities and the sovereign-bank doom loop causally transmit banking stress into sovereign CDS spreads and yields ([Acharya et al., 2014](https://doi.org/10.1111/jofi.12206); [Brunnermeier et al., 2016](https://doi.org/10.1257/aer.p20161107)). |
| **Contested / Conditional** | Digital payments → Tax compliance & fiscal capacity | **Not automatic.** Electronic payment incentives failed to raise firm tax compliance in Uruguay ([Brockmeyer & Sáenz Somarriba, 2025](https://doi.org/10.1257/pol.20220434)), whereas firm digitalization boosts tax-to-GDP **only when paired with strong GovTech/tax administration** ([Nose et al., 2025](https://doi.org/10.5089/9798229008402.001)). Direct transaction taxes on digital rails backfire by pushing users back to cash ([Barczay et al., 2025](https://doi.org/10.5089/9798229030717.001)). |
| **Proposed / Unproven** | FPS → Aggregate macro performance → Sovereign credit risk | As [Bossone & Banka (2026)](https://doi.org/10.1596/45217) explicitly state, macro-level effects of FPS via liquidity and information acceleration remain **hypotheses supported by indirect evidence**, not established facts. No identified study directly tests FPS adoption against sovereign spreads, CDS, or ratings. |

### Causal Architecture Diagram

```mermaid
flowchart LR
    FPS["Domestic FPS Adoption<br/>(24/7 Real-Time Settlement)"]
    
    FPS -->|"Established (micro)"| INC["Financial Inclusion &<br/>Deposit Competition"]
    FPS -->|"Established (Brazil)"| HQLA["Bank Liquid-Asset Hoarding<br/>(Higher Gov't Bond Demand)"]
    FPS -->|"Proposed / Mixed"| FORM["Formalization &<br/>Reduced Informality"]
    FPS -->|"Theoretical / Emerging"| RUN["Faster Bank Runs &<br/>Higher Credit Risk-Taking"]
    
    FORM -->|"Conditional on GovTech"| FISC["Fiscal Capacity &<br/>Tax-to-GDP"]
    
    INC -->|"Indirect / Proposed"| SOV["Sovereign Credit Risk<br/>(CDS, FX Spreads, Ratings)"]
    FISC -->|"Established"| SOV
    RUN -->|"Established (Doom Loop)"| SOV
    HQLA -.->|"CONFOUNDER: lowers local yields<br/>without lowering default risk"| SOV
```

> [!WARNING]
> **Critical Theoretical Pitfall (Confounding Demand vs. Credit Risk):**  
> Because FPS strips banks of payment-netting flexibility, banks increase holdings of safe, liquid assets—predominantly **domestic government securities** ([Ding et al., 2025](https://www.bcb.gov.br/content/publicacoes/WorkingPaperSeries/WP619.pdf)). If an empirical paper uses *local-currency sovereign bond yields* as its dependent variable, it could observe lower yields after FPS launch simply because of **captive domestic liquidity demand**, even if fundamental default risk is unchanged or *worse* due to bank risk-taking and run fragility.

---

## 3. Verified Literature Matrix

All references below are verified against published journals or institutional working paper repositories.

| Reference | DOI / Working Paper Link | Research Question | Method / Sample | Key Findings | Unresolved Gap (re: Sovereign Risk) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bossone & Banka (2026)**, *Fast Payment Systems as Macroeconomic Infrastructures (Part I)*, World Bank (Project FASTT) | [10.1596/45217](https://doi.org/10.1596/45217) | Can FPS shift macro outcomes (velocity, credit, fiscal efficiency, growth)? | Conceptual synthesis / macroeconomic framework across global FPS (e.g., Pix, UPI). | Proposes "liquidity acceleration" and "information acceleration" channels; explicitly cautions macro effects are **hypotheses**, not yet empirically proven. | Provides no econometric estimate of FPS effects and does not model sovereign borrowing costs or credit spreads. |
| **Aguilar, Frost, Guerra, Kamin, & Tombini (2024)**, *Digital payments, informality and economic growth*, BIS WP No. 1196 | [bis.org/publ/work1196.htm](https://www.bis.org/publ/work1196.htm) | How does digital payment adoption affect GDP growth, TFP, and informality? | Cross-country panel regressions; 101 economies, 2014–2019. | +1 pp digital payments → +0.10 pp per capita GDP growth and −0.06 pp informal employment over 2 years (stronger in EMs); TFP not significant after IT/governance controls. | Uses **broad digital payments** (pre-Pix/FPS boom), not FPS specifically; stops short of tax revenue or sovereign pricing. |
| **Duarte, Frost, Gambacorta, Koo Wilkens, & Shin (2022)**, *Central banks, the monetary system and public payment infrastructures: lessons from Brazil's Pix*, BIS Bulletin No. 52 | BIS Bulletin No. 52 (March 2022) | What institutional design features explain Pix's rapid adoption and inclusion? | Institutional case study of Brazil's Pix. | Public infrastructure, mandatory bank participation, open APIs, and low/zero end-user fees drove rapid adoption, lowering transaction costs and expanding inclusion. | Descriptive policy analysis; does not identify causal fiscal or sovereign debt effects. |
| **Ding, Gonzalez, Ma, & Zeng (2025)**, *The Effect of Instant Payments on the Banking System: Liquidity Transformation and Risk-Taking*, BCB WP No. 619 | [bcb.gov.br/.../WP619.pdf](https://www.bcb.gov.br/content/publicacoes/WorkingPaperSeries/WP619.pdf) | How do instant payments alter bank liquidity transformation and lending risk? | Theoretical model + empirical analysis using Brazilian bank/Pix data. | Loss of netting forces banks to hoard safe liquid assets (cash/government bonds), compressing profitability and pushing remaining lending into riskier, subprime loans. | Identifies **negative financial stability channel** and HQLA demand shift, but does not link this to sovereign CDS or bond yields. |
| **Sarkisyan (WP)**, *Instant Payment Systems and Competition for Deposits* (also *Payment Convenience and Competition for Deposits*) | Working Paper (OSU / Wharton; no Crossref DOI) | How do FPS reshape deposit market power and banking competition? | Difference-in-differences / structural deposit demand model on Brazil's Pix. | Local deposit concentration falls; smaller banks gain deposits; deposit rate gaps narrow and deposit betas rise, improving monetary policy pass-through and depositor welfare. | Does not examine whether higher deposit betas/lower incumbent rents affect systemic fragility or sovereign contingent liabilities. |
| **De Losso Da Silveira Bueno & Cavalcante (2026)**, *Digital Transformation and Financial Inclusion: The Case of Instant Payments in Brazil*, IDB WP | [10.18235/0014513](https://doi.org/10.18235/0014513) | How does Pix affect local deposit growth and credit access? | Municipality-level empirical analysis in Brazil. | Pix diffusion increases deposits and expands credit (including rural credit) in municipalities with weaker initial digital infrastructure. | Subnational financial deepening only; no fiscal, tax, or sovereign credit risk outcomes. |
| **IMF (2023)**, *Pix: Brazil's Successful Instant Payment System*, IMF Staff Country Report No. 23/289 | [10.5089/9798400249266.002.A004](https://doi.org/10.5089/9798400249266.002.A004) | What are the design, inclusion, and credit impacts of Pix? | Policy/country report assessment (Brazil). | Documents rapid inclusion, lower merchant costs, and broader access to consumer credit via public interoperable rails. | Institutional assessment; no causal test of fiscal capacity or sovereign spreads. |
| **Suri & Jack (2016)**, *The long-run poverty and gender impacts of mobile money*, *Science*, 354(6317), 1288–1292 | [10.1126/science.aah5309](https://doi.org/10.1126/science.aah5309) | What are the long-run household welfare effects of mobile money? | Panel survey exploiting agent network expansion in Kenya (M-Pesa). | Access to mobile money lifted ~2% of Kenyan households out of poverty and increased savings/resilience, especially for female-headed households. | Household-level mobile money (not central-bank FPS); macro-fiscal aggregation untested. |
| **Chodorow-Reich, Gopinath, Mishra, & Narayanan (2020)**, *Cash and the Economy: Evidence from India's Demonetization*, *QJE*, 135(1), 57–103 | [10.1093/qje/qjz027](https://doi.org/10.1093/qje/qjz027) | How do cash shortages affect real activity and digital payment adoption? | Cross-district quasi-experiment using India's 2016 demonetization. | Cash contraction caused sharp short-run declines in economic activity and credit, alongside a surge in alternative/digital payment usage. | Focuses on an exogenous **cash withdrawal shock**, not voluntary FPS adoption; short-run focus without sovereign risk pricing. |
| **Brockmeyer & Sáenz Somarriba (2025)**, *Electronic Payment Technology and Tax Compliance: Evidence from Uruguay's Financial Inclusion Reform*, *AEJ: Economic Policy*, 17(1) | [10.1257/pol.20220434](https://doi.org/10.1257/pol.20220434) (WP: [10.1596/1813-9450-9947](https://doi.org/10.1596/1813-9450-9947)) | Do consumer incentives for electronic payments raise firm tax compliance? | Admin tax & transaction data; Uruguay VAT rebate reform. | Card transactions surged ~50%, and intensive POS use rose, but **firm tax compliance remained unaffected** due to endogenous POS adoption and low electronic sales share. | Crucial **null result** challenging the naive "digital payments → automatic tax revenue" link; card rails rather than 24/7 FPS. |
| **Nose, Pierri, & Honda (2025)**, *Leveraging Digital Technologies in Boosting Tax Collection*, IMF WP/25/89 | [10.5089/9798229008402.001](https://doi.org/10.5089/9798229008402.001) | When does digitalization boost tax revenue collection? | Cross-country macro + firm-level micro analysis. | 1-SD higher firm digitalization correlates with up to +3 pp tax-to-GDP, **conditioned on digital tax administration (GovTech)**; boosts compliance among small/informal firms. | Studies broad corporate digitalization + GovTech, not FPS adoption specifically; does not test whether bond markets price the fiscal gain. |
| **Barczay, Hebous, Sawadogo, & Wen (2025)**, *Taxing Mobile Money: Theory and Evidence*, IMF WP/25/255 | [10.5089/9798229030717.001](https://doi.org/10.5089/9798229030717.001) | What are the fiscal and inclusion costs of taxing digital payment transactions? | Theoretical model + transaction data (Cameroon, CAR, Mali). | Transaction taxes trigger cash substitution and informality; deadweight loss reaches ~35% of revenue raised and is regressive for the unbanked. | Shows governments can **undo** FPS formalization benefits via distortionary taxes; no sovereign spread test. |
| **Shy (2025)**, *Faster Bank Runs*, *European Economic Review*, 172, 104915 | SSRN preprint: [10.2139/ssrn.4573035](https://doi.org/10.2139/ssrn.4573035) | How do instant/real-time transfers affect bank run speed and liquidity policy? | Theoretical banking model of real-time money transfers. | Removing settlement delays sharply compresses bank survival times during runs, altering optimal liquidity reserve requirements. | Theoretical; does not empirically measure whether FPS-induced run risk is priced into sovereign CDS. |
| **Markellos, Psychoyios, & Schneider (2016)**, *Sovereign debt markets in light of the shadow economy*, *EJOR* | [10.1016/j.ejor.2015.12.039](https://doi.org/10.1016/j.ejor.2015.12.039) | Does shadow economy size affect sovereign ratings and borrowing costs? | Ordered probit, MLP/RBF neural networks, decision trees; 64–85 countries, 2003–2007. | Larger shadow economy lowers ratings and raises borrowing costs across all development stages; shrinking informality from 30% to 20% of GDP associates with ~1% lower debt cost and ~2.5 notch better rating. | Pre-GFC cross-section; no payment-infrastructure driver of informality; endogeneity concerns remain. |
| **Cantor & Packer (1996)**, *Determinants and Impact of Sovereign Credit Ratings*, *Journal of Fixed Income*, 6(3), 76–91 | [10.3905/jfi.1996.408185](https://doi.org/10.3905/jfi.1996.408185) | What macroeconomic fundamentals drive sovereign ratings and yields? | Cross-country regressions on Moody's/S&P ratings and spreads. | Per capita income, GDP growth, inflation, external debt, default history, and development level explain most variation in ratings; ratings strongly move yields. | Baseline benchmark; predates modern digital payment infrastructure. |
| **Acharya, Drechsler, & Schnabl (2014)**, *A Pyrrhic Victory? Bank Bailouts and Sovereign Credit Risk*, *Journal of Finance*, 69(6), 2689–2739 | [10.1111/jofi.12206](https://doi.org/10.1111/jofi.12206) | How do bank bailouts transmit financial sector risk to sovereign credit risk? | Theoretical model + Eurozone CDS panel (2007–2011). | Bailouts relieve bank distress in the short run but transfer risk to the sovereign, widening sovereign CDS spreads and feeding back to banks. | Does not consider payment-system modernization (e.g., FPS) as a trigger or shock amplifier. |
| **Brunnermeier et al. (2016)**, *The Sovereign-Bank Diabolic Loop and ESBies*, *AER P&P*, 106(5), 508–512 | [10.1257/aer.p20161107](https://doi.org/10.1257/aer.p20161107) | How do sovereign bond holdings by domestic banks amplify sovereign risk? | Conceptual/policy framework for the sovereign-bank nexus. | High domestic sovereign exposure creates a mutually reinforcing "diabolic loop" when either bank solvency or sovereign credit deteriorates. | Relevant to FPS via HQLA/bond hoarding, but not linked to instant payment rails. |

---

## 4. How to Make the Research Question Defensible

Because the existing literature does **not** directly connect FPS adoption to sovereign credit risk, a well-executed paper has a clear novelty claim—**provided it resolves four design challenges**:

1. **Separate Credit Risk from Liquidity Demand:** Use **sovereign CDS spreads** and **foreign-currency bond spreads** (e.g., EMBIG) as primary outcomes, and treat *local-currency bond yields* as a secondary contrast to test whether banks’ HQLA hoarding ([Ding et al., 2025](https://www.bcb.gov.br/content/publicacoes/WorkingPaperSeries/WP619.pdf)) depresses domestic yields independently of default risk.
2. **Exploit Staggered Adoption *and* Design/Intensity:** Binary "FPS exists" dummies are weak because many FPS achieve negligible usage. Combine staggered Difference-in-Differences (Callaway–Sant’Anna / Sun–Abraham) with **adoption intensity** (FPS transactions/GDP) and **design architecture** (public vs. private, mandatory participation, zero-fee P2P, GovTech integration).
3. **Test Competing Mechanisms Explicitly:** Rather than running a reduced-form FPS → CDS regression alone, interact FPS with:
   - **GovTech / Tax Administration capacity** (testing whether fiscal gains only appear where tax authorities can ingest digital trails, per [Nose et al., 2025](https://doi.org/10.5089/9798229008402.001) vs. [Brockmeyer & Sáenz Somarriba, 2025](https://doi.org/10.1257/pol.20220434)).
   - **Pre-existing Banking Fragility / Uninsured Deposit Share** (testing whether FPS increases perceived run risk and widens sovereign CDS via the doom loop, per [Shy, 2025](https://doi.org/10.2139/ssrn.4573035) and [Acharya et al., 2014](https://doi.org/10.1111/jofi.12206)).
4. **Confront Endogeneity & Timing:** Expect pre-trend tests and long horizons. Sovereign ratings and structural fiscal capacity move over **years**, not quarters; a realistic contribution will likely need to separate *immediate market repricing / banking-channel effects* from *slow-moving fiscal/formalization effects*.
