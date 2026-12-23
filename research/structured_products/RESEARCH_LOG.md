# Autocallable notes · Research log

**Last updated 21 December 2026** · Research ongoing · LaTeX and PDF on hold

[Conversation](TRANSCRIPT.md) · [Archived draft](output/pdf/Autocallables.pdf) · [LaTeX source](main.tex)

## Start here when resuming

**Why we started.** Could an independent analysis of a real structured product change an investor's decision? Zak's question about the first observation of Triple Dutch 15 exposed how much depends on the contract. The longer-term ambition is to understand valuation, hedging and portfolio risk, and to discover whether an unresolved problem is costly enough for someone to pay to solve it. A platform remains a possibility. There is no build decision.

**Agreed research question**

> Under what market conditions, and for which contractual structures, have equity-linked autocallable notes provided superior risk-adjusted outcomes to direct investment in their underlying assets, after accounting for costs?

**Current task.** Explain how the terms of Triple Dutch make a conditional annual coupon of 17% possible. We have yet to establish whether the coupon adequately compensates an investor for the risks assumed.

**Next conversation with Zak.** Compare Triple Dutch with an otherwise identical note that absorbs the first 30% of losses even when the worst share finishes below the barrier. Express the difference in fair annual coupons in terms of the surviving digital and the value of the unit coupon stream. Direct ownership of the shares, including dividends, remains the alternative for the eventual performance comparison.

**Exit condition for this part.** We can explain which cash flows change in a sharp rally, a flat market and a severe fall, and what inputs would be required to put a fair price on them. Then return to the historical comparison. Numerical calibration can wait unless it changes the choice of benchmark.

## Keeping the investigation finite

The question above is agreed. The following sequence and tests are proposals to revisit together.

| Stage | What we need to learn | When to move on |
|---|---|---|
| 1 · Economics | What does the investor give up to receive the coupon? | A path-by-path account of gains and losses and a list of missing pricing inputs. **Current** |
| 2 · Comparison | How would the same cash have performed in shares? | Reconcile one issued note to dated net cash flows and an investable benchmark. |
| 3 · Evidence | Which trade-offs survive costs and different markets? | Finish a defined issuance cohort, quantify dependence and missing observations, and test the strongest counterexample. |
| 4 · Conclusion | For whom and under which conditions does the trade make sense? | A bounded answer, including where evidence is weak and which assumption could reverse it. Decide what to investigate next. |

At each detour record which decision it could change. If it does not change the current decision, add it to the later questions. End each session with one finding, one uncertainty and one next step.

### What would count as an answer?

- Start with a defined family of **actually issued** Dutch equity notes. Select by issuance date and published terms before inspecting returns. Track exclusions, early calls, outstanding notes and missing documents. A sample of successful redemptions cannot settle the question.
- For each issue compare the same initial cash in euros, through the same payment date, against a buy-and-hold portfolio with initially equal weights in its shares. Reconcile price fixings, dividends, corporate actions, currency, dates and investor costs on both sides. Avoid double-counting embedded costs. State the tax convention.
- Separately compare wealth at a common horizon using a rule fixed in advance for reinvesting coupons and early redemptions. This tests what happens to the cash after a call. Keep reconstructed offerings separate from observed offerings.
- Report paired differences in wealth, how often each side wins and by how much. Examine losses in the worst outcomes. For a common-horizon strategy, propose an equal-risk comparison with shares plus cash, using only information available at entry. Choose the risk criterion before seeing the full sample. Estimate drawdown only with credible interim prices.
- Separate conditions known at purchase from realised market paths. Flat or rising markets are useful retrospective descriptions. Any claim that one could select a note in advance needs an entry-time signal and a separate test period.
- Check whether a conclusion survives realistic costs, alternative reinvestment, dependence across issuance dates and removal of one crisis or one underlying. If missing history prevents a credible tail estimate, state that limit. An inconclusive result with a named missing input is a useful outcome.

## Dated record

### 18 December 2026 · From product documentation to an investment decision

**Resolved for the first observation.** For Triple Dutch Cash Flow 15% (NLVLK0009065) the first date, 13 August 2026, was coupon-only. NN Group, Adyen and Euronext closed at 115.12%, 118.06% and 127.77% of their starts. The worst cleared 70%. The first eligible call is 15 February 2027. The distributor reports 8.5% paid, or €85 per €1,000 nominal. The indicative annual 15% became a conditional 17% at issue. See the [brochure, pp. 4 and 25](https://wilgenhaegecapitalmarkets.nl/wp-content/uploads/2026/01/Brochure_Emissie_Triple_Dutch_Cash_Flow_15_DIGITAAL.pdf#page=25), [reported fixings and dates](https://wilgenhaegecapitalmarkets.nl/producten/triple-dutch-15/) and [coupon explanation](https://wilgenhaegecapitalmarkets.nl/hoe-werkt-eigenlijk-zon-triple-dutch-cash-flow/).

**Limit.** The issuer's definitive Final Terms were not obtained. The distributor's maturity summary and detailed coupon examples appear to conflict if all three shares stay at 90%. Keep this path as a check when the legal documents are available. The first observation is explained without settling that case.

**Dutch professional practice.** [Vuurenvaart's policy](https://vuurenvaart.nl/wp-content/uploads/2025/11/Beleggingsbeleid.pdf) and [2023 portfolio report, p. 2](https://vuurenvaart.nl/wp-content/uploads/2023/05/Report_AMC_DE000A3G0ST7_2023-05-04.pdf#page=2) document portfolio controls and overlapping underlyings. [Trustus](https://www.trustus.nl/beleggingsfondsen/trustus-structured-products-strategie) allows packaged notes or separate fixed-income and derivative positions. [Laaken](https://www.laaken.nl/beleggingsstrategie/) highlights liquidity as a reason to avoid structured products. [LexiFi](https://www.lexifi.com/features/diagnose/) and [Quantilia](https://www.quantilia.com/structured-products-monitoring/) already offer analysis or monitoring. This supports investigating a workflow. It tells us little about the number of prospective buyers, tool adoption or budgets.

**Initial evidence.** The [distributor's results archive](https://wilgenhaegecapitalmarkets.nl/diensten/resultaten-beleggingsproducten/) had 70 entries in the 18 December review, 55 completed, including 48 reported positive and 7 negative results, and 15 running. This manual count mixes product families. The archive is live. Early calls can skew a completed-only sample. Three illustrative 2023 issues, [ASMI](https://wilgenhaegecapitalmarkets.nl/producten/asmi_138/), [NN](https://wilgenhaegecapitalmarkets.nl/producten/nn-142/) and [Besi](https://wilgenhaegecapitalmarkets.nl/producten/besi-15/), all paid positive first-call coupons. Only ASMI beat its share including gross cash dividends on the simplified comparison. See Section 3, Table 4 and references [5]–[10] in the lecture notes for the inputs and company sources.

**Why the two studies can coexist.** [Swedish FI, pp. 8 and 13–14](https://www.fi.se/contentassets/ac1331adbeac4339913482f579c4db12/fi-analys-46-stora-risker-och-lagre-avkastning-med-strukturerade-investeringsprodukter.pdf#page=13) reports shares ahead in 67% of cases across overlapping replays of 51 contracts. [Van Steenis and van Wees, table 1](https://cfasociety.nl/uploads/vbajournaal/2025/autumn/Onderzoek3_VBA%20Journaal%20Najaar%202025%20nr%20162.pdf#page=3) report a higher Sharpe ratio for a simulated rolling index strategy than for the equally weighted indices. Different units of comparison, underlying assets and reinvestment make these compatible. The 186,446 Swedish outcomes do not represent 186,446 independent investments.

### 19 December 2026 · Valuation, stress and choice of first question

**Clarified.** The [Market Stability Fund prospectus, §§8.5–8.8](https://cdn.prod.website-files.com/65df4293e0416f0fd8da508b/6a9a886a5c6d40503c4dab20_2026.09.01%20Prospectus%20Market%20Stability%20Fund.pdf) describes ongoing price controls. A difference exceeding 5% on a sampled position prompts an issuer query. This gives no tolerance for pricing errors at issuance. The separate fund-level NAV correction process has a different purpose. [Prospectus archive](https://marketstabilityfund.com/participeren).

**Stress motivation resolved.** A 60% final barrier lies 40% below the initial fixing. Today's distance depends on today's price, and whether a crossing matters depends on monitoring. In the [October 2026 MSF factsheet, p. 3](https://cdn.prod.website-files.com/65df4293e0416f0fd8da508b/6aeb2d4870ef25f29db876c9_2026.10.31%20Factsheet%20oktober%20Market%20Stability%20Fund%20Final.pdf), the one-year portfolio result under a 40% decline moves from −30.6% for an immediate shock to +13.2% for a year-long decline. The 43.8 percentage point difference can involve principal, timing and reinvestment as well as coupons. The factsheet cannot identify each contribution. [Factsheet archive](https://marketstabilityfund.com/factsheets).

**Agreed direction.** Start with the coupon economics and preserve the wider question. Consider pricing, hedging and commercial demand later. Continue as guided discussion. No implementation, architecture, outreach or publishing has been authorised.

**New comparison for the report.** For a first call paying a single coupon, the share price that would tie the note, conditional on that call, is the starting price times one plus the coupon rate, less the cash dividend per share. For ASMI this gives €574.14 against €540.20 observed. For NN and Besi the actual prices exceeded the tie levels. This gives a precise reason to compare the size of rallies with the coupon. It leaves the severe loss states entirely untested.

### 19 December 2026 · Lecture-note edition

Zak asked to retain the substance and use the conventions of physics and mathematics lecture notes. Keep the abstract, linked contents, numbered sections, equations, exercises, tables and figures. Cite sources using numbered links to the final bibliography, where each title opens its source. The three supplied PDFs were design references only. The research question, findings and open exercise are unchanged.

### 21 December 2026 · Pause the report

Zak wants to continue the research in conversation and keep the Markdown records. Leave the existing LaTeX, PDF and Overleaf package alone. Revisit the report once there is enough original analysis to support a coherent argument. The draft repeats the discussion without yet answering the investment question.

The [five comments on the December draft](TRANSCRIPT.md#exchange-7) apply when writing resumes.

1. **Page 2.** Delete §1.2, including Exercise 1.1 and its follow-up paragraph. Assume familiarity with elementary payoff mechanics.
2. **Page 5, §4.3.** Establish what the authors estimated and how before interpreting the two knock-in figures. Explain why the distinction matters for the inference about risk premia, or omit the passage.
3. **Page 5, §4.1.** If discussing overlapping observations, explain how the Swedish study generated its comparisons and how shared histories affect the uncertainty around its reported result. Drop the aside if that issue is peripheral.
4. **Page 6.** Remove the elementary barrier example. Distinguish the initial fixing at issuance from the market level at a later stress-test date whenever both dates matter.
5. **Page 7 and overall.** Build the eventual paper around a finding, the evidence supporting it and the limits of that evidence. Keep agendas, commercial possibilities and unrelated observations in the log unless they advance the argument.

### 21 December 2026 · Decomposing Triple Dutch at issuance

**Question.** How much of the 17% conditional rate compensates the investor for surrendering the 30% cushion on a bad final fixing?

**Derivation.** On paths with no early call, write the principal shortfall per euro of nominal as $(0.70-W_6)^+ + 0.30\,\mathbf 1_{\{W_6<0.70\}}$, where $W_6$ is the lowest final-to-initial share price ratio. The investor is short both claims. An earlier call cancels both. Combine a zero-coupon bond and the exchange of final for earlier repayment on called paths, then add the conditional memory coupons. This is a cash-flow identity, independent of how the issuer hedges. See [the detailed observation scenarios](https://wilgenhaegecapitalmarkets.nl/producten/triple-dutch-15/) and [the fixing of the coupon](https://wilgenhaegecapitalmarkets.nl/hoe-werkt-eigenlijk-zon-triple-dutch-cash-flow/). The issuer’s definitive terms remain unverified.

**Valuation still open.** At par in a frictionless default-free model, $1{,}000=B-P+CA$. Here $B$ includes the repayment timing adjustment, $P$ prices both downside claims and $A$ prices the coupon stream scaled to one euro per live half-year under the memory rules. The quoted semi-annual coupon is €85. We have no calibrated value for the fair coupon. The first proposed counterfactual removes only the digital and leaves every other term fixed. See [exchange 8](TRANSCRIPT.md#exchange-8).

## Questions to return to

- **Model risk.** How far apart can two correct models be after fitting the same observables? Hold contract, market time, curves, credit and price convention fixed. Separate sampling noise and calibration errors from assumptions about future volatility and dependence.
- **Risk premia.** Does compensation for bearing losses in adverse states explain any excess return? Establish the measure used for the Dutch study's model probabilities before comparing them to historical frequencies. See the [BIS background](https://www.bis.org/publications/volatility-concepts-and-risk-premium).
- **Implementation and hedging.** When do separate bonds and OTC derivatives offer better economics than an issued note after funding, collateral, trading, credit and liquidity costs?
- **Commercial relevance.** Which decision recurs often enough and costs enough to merit independent analysis? Reopen only when we can name a decision, the person responsible, their current workaround and evidence of a shortcoming.

## Maintaining the record

**When the report resumes.** Keep the lecture-note typography, centred page numbers, abstract, linked contents, section-numbered equations, captioned tables and figures, and numbered citations leading to linked titles in the bibliography. The existing layout can serve as a template. Choose the argument and structure afresh from the evidence.

Read this file first, then the end of [the transcript](TRANSCRIPT.md). Preserve original words in the transcript. Append exchanges from the last recorded boundary, including the preceding delivery if missing. Put corrections and dated decisions here. The transcript includes personal context and historical machine-specific references, so keep the handoff private.

For each update record the date, question, reason it matters, evidence and locator, assumptions, what changed, outstanding uncertainty and next question. Retain the agreed research question at the top until Zak changes it.
