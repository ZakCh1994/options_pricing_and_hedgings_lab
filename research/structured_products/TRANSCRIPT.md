# Structured products · Conversation transcript

[Start with the research log](RESEARCH_LOG.md) · [Read the paper](output/pdf/Autocallables.pdf) · [Edit the LaTeX source](main.tex)

This private record covers the conversation of 18–21 December 2026 through the first decomposition of Triple Dutch. It includes the user messages, selected passages and comments, assistant updates and replies in order. Original wording, links and historical claims are retained, including any subsequently corrected. The research log gives the current interpretation. Machine-specific links in earlier messages may only work on the original computer.

Times are the starts of exchanges in Bucharest local time (UTC+2). Speaker headings and quoted passage formatting are editorial. Interface instructions and tool activity are excluded. Exchanges 1–4 and 6–8 are from thread `01a28a1c-8144-7383-8a7f-1027e72f9889`. Exchange 5 is from thread `01a28ed3-ae1b-73d2-9aa4-e429e1be9a67`.

1. [The platform idea and Triple Dutch](#exchange-1)
2. [Independent Dutch wealth managers](#exchange-2)
3. [Valuations, stress tests and evidence](#exchange-3)
4. [Choosing the first question and preserving the research](#exchange-4)
5. [Physics and mathematics lecture-note format](#exchange-5)
6. [Keeping the lecture-note style](#exchange-6)
7. [Pausing the report](#exchange-7)
8. [Decomposing Triple Dutch at issuance](#exchange-8)

---

<a id="exchange-1"></a>

## 1 · The platform idea and Triple Dutch

**18 December 2026 · 19:04**

### Zak

I am interested in exploring the possibility of building a structured-products analytics platform, both as an intellectually interesting quantitative finance project and as something with genuine commercial potential.

For context, I am an MSc Theoretical Physics student at the University of Groningen, preparing for a career in quantitative finance. I have been developing an options-pricing and hedging library in Python and studying structured products, including Trigger Notes, Participation Notes and Index Guarantee Notes, in preparation for a case interview with Van Lanschot Kempen.

My initial idea is a platform that takes actual structured-product documentation and translates complex contractual terms into transparent, interactive analytics. This could eventually include payoff visualisation, coupon and barrier conditions, autocall schedules, scenario analysis, valuation, sensitivities and risk modelling. However, I don't want to assume at this stage that this is necessarily the right product to build.

One particularly interesting starting point is Triple Dutch 15 (ISIN NLVLK0009065). During my preparation, I found that understanding exactly when its coupon and autocall barriers are observed was less straightforward than I expected. Even though all three underlying stocks were above their initial levels at the first observation, the note paid a coupon and continued rather than being redeemed. I wonder whether this kind of complexity creates a broader opportunity.

I would like us to have an exploratory, ongoing conversation about this idea. Help me understand the existing market, the problems that investors and financial professionals face, what competing platforms already solve, and where there might be a genuinely underserved niche, particularly in the Netherlands or Europe. I am equally interested in the quantitative challenges, the technical feasibility and the commercial viability.

Challenge my assumptions rather than simply agreeing with me. Distinguish evidence of real demand from speculation, and feel free to suggest alternative directions if you think they have greater potential.

For now, I don't want us to start implementing anything or settle prematurely on a technical architecture. I want to develop the idea through research and discussion until we have enough conviction to formulate a well-defined project that a powerful autonomous coding agent could eventually execute.

Let's begin with your assessment of the underlying idea. What do you find promising, what are you sceptical about, and what do you think we should investigate first?


### Codex · Progress update

I’ll check Triple Dutch 15 against the issuer’s documents, then look at what competing platforms already offer and what evidence exists of unmet demand in the Netherlands and Europe. I’ll keep this at the research and discussion stage.

### Codex · Progress update

Wilgenhaege explicitly excludes the first observation from autocall. I also found a separate sentence on its page that appears to contradict the coupon rules. I’ll use the PDF skill to check both points against the legal documents.

### Codex · Progress update

I found a second Dutch note that first becomes callable at observation four. I also found vendors already offering PDF extraction and event tracking, so I’ll look for evidence of what professionals still have to check manually. I’ll use the Google Drive skill to look for a copy of the specific note’s terms in your preparation materials.

### Codex · Progress update

The original offer described a 7.5% half-year coupon, while the live page reports 8.5% paid. That could reflect final pricing. The distributor’s Final Terms link returned a 404, so I’ll check what the brochure says about how the rate was set.

### Codex · Progress update

Wilgenhaege confirms that 15% was indicative and 17% was fixed at issue. I also found a direct connection to your Python work. Your practice model would have redeemed this note six months early if given the same observation dates and barriers. That gives us a concrete example of what a useful check could catch.

### Codex · Reply

My initial assessment is that **this is an excellent quantitative finance project with a credible, but still unproven, commercial opportunity.** I would pursue the research quite seriously. I would be considerably more cautious about committing to building a platform.

Having investigated the market and Triple Dutch itself, I think there is a more interesting opportunity here than I initially expected. There is also considerably more competition than you might expect.

## 1. Triple Dutch is a particularly good case study

I looked into the documentation for NLVLK0009065. There are actually three interesting findings.

### The observation schedule

The [original brochure, pages 4 and 25](https://wilgenhaegecapitalmarkets.nl/wp-content/uploads/2026/01/Brochure_Emissie_Triple_Dutch_Cash_Flow_15_DIGITAAL.pdf#page=25) distinguishes the following events.

| Observation | Date | Coupon test | Autocall test |
|---|---|---|---|
| 1 | 13 Aug 2026 | ≥ 70% | Ineligible |
| 2 | 15 Feb 2027 | ≥ 70% | ≥ 100% |
| 3 | 13 Aug 2027 | ≥ 70% | ≥ 100% |
| 4 | 14 Feb 2028 | ≥ 70% | ≥ 100% |
| 5 | 14 Aug 2028 | ≥ 70% | ≥ 100% |
| 6 | 13 Feb 2029 | ≥ 70% | Maturity settlement |

All thresholds apply to the worst-performing underlying relative to its initial level.

Using the [published observation results](https://wilgenhaegecapitalmarkets.nl/producten/triple-dutch-15/), we can reconstruct the first observation.

| Underlying | Initial price | First observation | Normalised level |
|---|---:|---:|---:|
| NN Group | €67.98 | €78.26 | 115.12% |
| Euronext | €124.60 | €159.20 | 127.77% |
| Adyen | €897.20 | €1,059.20 | 118.06% |

The worst-performing stock was at 115.12%. The note consequently paid €85 per €1,000 nominal and continued because early redemption was ineligible.

Interestingly, your existing [Trigger Note implementation](</C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/src/options_lab/trigger_note.py>) would have redeemed this product at the first observation if supplied with those barriers and dates. It assumes every observation before maturity is eligible for autocall.

That assumption was perfectly reasonable for your synthetic interview exercise. Extending it to a real product exposes a limitation.

**This is precisely the kind of discrepancy that makes the project intellectually worthwhile.**

### The product's name is misleading without additional context

Why is it called Triple Dutch **15%** when the first semi-annual coupon was **8.5%**?

The original marketing material advertised 7.5% per half-year. Wilgenhaege subsequently [explained that the indicative annual coupon was 15%, while the definitive coupon was fixed at 17% upon issuance](https://wilgenhaegecapitalmarkets.nl/hoe-werkt-eigenlijk-zon-triple-dutch-cash-flow/).

An automated system reading the original brochure could therefore produce a beautifully presented, mathematically consistent and financially incorrect analysis.

### Even the published explanations require reconciliation

The live product page contains a passage in its maturity section suggesting that no interest is received if the shares never reach their starting levels. That appears inconsistent with the detailed coupon scenarios on the same page.

Consider a hypothetical path where all three shares remain at 90% of their initial values throughout. The detailed coupon rules imply six successful coupon observations, despite the autocall threshold never being reached.

I could verify the brochure and distributor's explanations, but the distributor's link to the issuer's Final Terms returned a 404. I would reserve definitive contractual verification until we obtain that document.

These findings suggest a potentially valuable problem of **establishing which information is authoritative, reconciling inconsistent descriptions and translating the result into verifiable financial behaviour.**

## 2. Is there a real market?

Yes. The distinction we need to make is between demand for structured products and demand for software analysing them.

Some relevant evidence I found:

- **Europe.** ESMA reports approximately €392 billion in outstanding EU structured retail products in 2024, an 8% annual increase. [ESMA market report, p. 32](https://www.esma.europa.eu/sites/default/files/2026-03/ESMA50-1949966494-4065_Market_Report_-_Costs_and_Performance_of_EU_Retail_Investment_Products.pdf#page=32).
- **The Netherlands.** Van Lanschot Kempen reportedly distributed an estimated €225 million across 195 products in 2025, compared with €90 million across approximately 100 products in 2024. [Structured Retail Products, March 2026](https://www.structuredretailproducts.com/insights/82973/dutch-manager-reaps-benefits-from-clear-story-line-and-advisor-education).
- **Investor comprehension.** A British FCA study involving 384 investors found systematic overestimation of returns from structured deposits, including relatively simple products. Its findings concern structured deposits specifically, but they demonstrate a broader comprehension problem. [FCA Occasional Paper 9](https://www.fca.org.uk/publications/occasional-papers/occasional-paper-no-9-two-plus-two-makes-five-survey-evidence).
- **Regulatory attention.** In 2026, the French AMF published a study examining how structured-product documentation could be made clearer. Its recommendations explicitly address how investors understand investment duration, redemption conditions and barriers. [AMF working group study](https://www.amf-france.org/en/news-publications/news/amf-publishes-working-group-study-structured-products).

There is also a particularly interesting connection to your interview preparation.

Van Lanschot Kempen previously developed its own MATLAB-based document generation system because its Excel/VBA workflow required manual data transfers that introduced operational risk. [MathWorks' Kempen case study](https://www.mathworks.com/company/user_stories/kempen-takes-financial-documentation-to-the-next-level-using-matlab.html) describes this in some detail.

That is concrete evidence that financial institutions invest resources in solving related problems.

What we have yet to establish is whether a sufficiently large group of customers remains dissatisfied with its existing solutions and would pay us to improve them.

## 3. The competition is substantial

This is where I would challenge your initial idea most strongly.

Several companies already offer capabilities remarkably close to what you described.

| Platform | Existing capabilities |
|---|---|
| [LexiFi](https://www.lexifi.com/features/) | Contract representation, PDF extraction, pricing, risk management, lifecycle events and reporting |
| [Quantilia](https://www.quantilia.com/structured-products-monitoring/) | Automated term-sheet extraction, coupon monitoring, memory effects, barriers and portfolio reporting |
| [WSD](https://www.wsd.com/products/wsd-lifecycle) | Structured-product reference data and automated lifecycle monitoring |
| [Structured Edge](https://www.futurevc.co.uk/hubdisplay.cfm?contententryid=203) | Independent product research, comparisons, adviser analytics and portfolio tracking in the UK |
| [SG Markets Life Cycle](https://wholesale.banking.societegenerale.com/en/news-insights/all-news-insights/news-details/news/automating-structured-product-portfolio-management-markets-life-cycle/) | Issuer-provided monitoring, valuations, coupon and redemption notifications |
| [Token Engine](https://speval.tokenengine.ai/) | PDF upload, Monte Carlo analysis, loss probabilities and adviser-facing reports |

These are advertised capabilities. I haven't independently tested their accuracy or coverage.

**LexiFi deserves particularly close attention.** Its [Diagnose functionality](https://www.lexifi.com/features/diagnose/) compares the mathematical representation of a booked financial product against its original documentation. It can identify discrepancies in barrier monitoring, payment schedules and redemption amounts, while referring users back to the relevant contractual passages.

There is evidence of actual institutional adoption too. [Quintet Private Bank](https://www.lexifi.com/client-stories/quintet/) uses LexiFi for independent pricing, sensitivities, risk calculations, regulatory documentation and client reporting.

Consequently, I would abandon any assumption that converting PDFs into executable financial contracts is itself a novel commercial proposition.

The question becomes whether existing solutions leave particular customers poorly served through pricing, accessibility, complexity, geographical coverage or usability.

## 4. Where I would look for an underserved niche

I currently see five possible directions.

| Direction | Quantitative interest | Commercial potential | Principal concern |
|---|---|---|---|
| Retail investor analytics | High | Uncertain | Willingness to pay |
| Independent wealth-manager analytics | High | Promising | Existing vendor coverage |
| Contract verification and reconciliation | Very high | Promising | Accuracy and liability |
| Independent valuation and fair-value analysis | Very high | Potentially high | Market data and model validation |
| Educational and training platform | High | Moderate | Limited budgets |

These are my preliminary judgements, rather than established market findings.

### A. Independent analytics for smaller wealth managers

This is currently my preferred commercial hypothesis.

Imagine an independent Dutch wealth manager whose clients collectively hold 80 structured products issued by six different banks.

The manager might want to answer questions such as:

- Which products could redeem during the next three months?
- How much capital would become available if they did?
- Which clients have significant exposure to the same underlying company through different notes?
- What happens to the portfolio if ASML falls by 30%?
- Which notes have accumulated unpaid memory coupons?
- How should today's observation results be explained to each client?

These are recurring business problems. They could justify a recurring subscription if existing systems leave significant manual work.

The key uncertainty is whether such managers exist in sufficient numbers and whether they already receive satisfactory software through their banks, custodians or portfolio-management providers.

### B. Independent product economics

This might be the most interesting direction from a quantitative perspective.

Suppose an investor is considering Triple Dutch 15. Understanding the contractual rules is only the first step.

They might reasonably want to know:

- What is the estimated fair value of the note at issuance?
- What compensation are they receiving for the downside risk?
- How sensitive is its valuation to correlation between the three stocks?
- How does its return distribution compare with directly holding those stocks?
- What happens after accounting for fees, forgone dividends and early redemption?

For example, the original Triple Dutch brochure discloses a one-off **4% intermediary fee**. That is economically meaningful when assessing a product capable of redeeming after one year.

There is evidence that independent comparison matters. Sweden's financial regulator found that direct investment in a comparable portfolio of underlying shares would have produced higher returns in 67% of the autocall cases it investigated. This is a Swedish historical finding and cannot simply be extrapolated to Dutch products. [Finansinspektionen analysis](https://fi.se/en/published/reports/fi-analysis/2024/fi-analysis-46-poor-profitability-for-consumers-from-autocalls/?language=en).

I find this direction particularly compelling because it addresses a question that product documentation alone cannot answer.

### C. Contract verification and documentation quality

There may be an opportunity to help distributors and financial professionals independently verify consistency across:

- Marketing brochures.
- Final Terms and prospectuses.
- PRIIPs Key Information Documents.
- Internal product records.
- Published observation results.
- Actual cash payments.

Triple Dutch already illustrates why this could matter.

However, LexiFi's existing verification functionality makes this a competitive area. We would need to discover a specific workflow that incumbent systems handle inadequately.

## 5. The quantitative side could become genuinely sophisticated

Your current library provides a useful foundation for the first of several distinct mathematical problems.

| Problem | Central question |
|---|---|
| Contractual modelling | What does the product pay for a given market path? |
| Scenario analysis | What happens under particular hypothetical market conditions? |
| Statistical modelling | How likely are different possible outcomes under a specified real-world model? |
| Derivative valuation | What is the present value of the contingent cash flows under appropriate pricing assumptions? |
| Risk modelling | How does that value change as market conditions change? |
| Hedging | How effectively can the resulting exposures be managed? |

The difference between the third and fourth rows is particularly important.

An investor asking about the probability of losing money is asking a question involving a real-world probability measure, \(\mathbb P\). An institution valuing the embedded derivatives will generally work with a risk-neutral pricing measure, \(\mathbb Q\).

Confusing those two would be a serious flaw in a financial analytics product.

A three-asset autocallable alone opens up considerable research into:

- Multivariate stochastic processes.
- Dependence and correlation modelling.
- Implied volatility surfaces and skew.
- Discrete barrier monitoring.
- Path-dependent Monte Carlo simulation.
- Numerical estimation of Greeks around discontinuities.
- Issuer credit risk and discounting.
- Model uncertainty and independent validation.

There is genuine academic depth here. For example, [research on autocallable pricing under local-stochastic volatility](https://www.aimsciences.org/article/doi/10.3934/fmf.2022008) demonstrates how model choice can materially influence valuation.

From a career perspective, I think this could develop into a particularly strong bridge between your theoretical physics background and professional quantitative finance.

## 6. What makes me sceptical

There are four significant commercial risks.

**Retail investors may have little incentive to subscribe.** Someone purchasing two structured products annually might appreciate an excellent free tool while having very little willingness to pay for it.

**Professional customers may already be adequately served.** The existence of imperfect documentation doesn't establish that banks or wealth managers lack sophisticated internal systems.

**Reliable financial data can be expensive.** Historical prices, corporate actions, implied volatility surfaces, dividend expectations, credit curves and redistribution rights all introduce potential commercial constraints. Even publicly accessible documentation may have usage restrictions.

**Financial correctness creates a demanding standard of trust.** An application that misinterprets one autocall date could produce an incorrect repayment, valuation, maturity forecast and client report simultaneously. Commercial users will care about verification, accountability and the ability to investigate discrepancies.

I would also investigate the regulatory implications of providing personalised analysis or recommendations in the Netherlands before pursuing any customer-facing commercial offering.

## 7. What I think we should investigate first

I would approach this as a research project before treating it as a software project.

### First, investigate the Dutch market

Identify the principal issuers, distributors, independent wealth managers and family offices. Understand how structured products reach investors, who maintains the records and who is responsible for monitoring them.

We should estimate the number of potential paying organisations, alongside the volume of products they distribute.

### Second, conduct a serious competitor investigation

I would start with LexiFi, Quantilia and Structured Edge.

We should investigate their customers, pricing where available, onboarding requirements, product coverage, usability, limitations and whether smaller financial firms can realistically adopt them.

### Third, investigate real products systematically

Collect a research sample of perhaps 20–30 publicly documented Dutch structured products across multiple issuers.

Without implementing anything, we could investigate:

- How frequently observation schedules differ.
- Whether product documentation is readily accessible.
- How often indicative and definitive terms differ.
- Whether contractual rules are consistently explained.
- Whether historical cash flows can be independently reconstructed.

This would help establish whether Triple Dutch is representative.

### Fourth, speak to potential customers

Eventually, I would want conversations with perhaps ten professionals working across structured-product sales, wealth management, operations and investment advisory.

One especially valuable interview question would be:

> Can you walk me through the last time you had to investigate an unexpected coupon payment or redemption on a structured product?

Their descriptions of actual workarounds, time spent, errors and existing tools would be much more informative than asking whether they liked our platform idea.

---

## My current recommendation

I would keep two ambitions alive simultaneously.

**The intellectual ambition** is to develop the ability to translate real financial contracts into independently verifiable mathematical models, and eventually understand their valuation and risk.

**The commercial ambition** is to discover a group of financial professionals or investors for whom that capability solves a recurring, sufficiently expensive problem.

The intellectual ambition is already justified. The commercial one needs investigation.

If the commercial hypothesis ultimately fails, the research could still underpin an outstanding quantitative finance portfolio project. If it succeeds, we will have acquired the domain knowledge needed to specify something genuinely useful.

There is one question I would particularly like to explore with you before we narrow our direction.

**When you were studying Triple Dutch 15, which of these questions did you find yourself most interested in answering?**

1. *How exactly does this product work, and why did it behave this way?*
2. *Is this product actually an attractive investment given the risks I am assuming?*
3. *How would a quantitative analyst value, model and hedge this product?*
4. *How could someone efficiently manage hundreds of products like this?*

Each could lead to a substantially different business. They also lead to different quantitative research programmes, and I think your own intellectual motivation should influence which one we investigate most deeply.

---

<a id="exchange-2"></a>

## 2 · Independent Dutch wealth managers

**18 December 2026 · 20:11**

### Zak

<a id="comment-1498b79d-0ac1-4503-8e03-ba4df5a6e27a"></a>

**Selected passage 1**

> I would approach this as a research project before treating it as a software project.

**Zak’s comment**

I aggree on this point.

<a id="comment-66fbdc1c-cba1-434f-bf6b-36783ef6ba43"></a>

**Selected passage 2**

> Sweden's financial regulator found that direct investment in a comparable portfolio of underlying shares would have produced higher returns in 67% of the autocall cases it investigated. This is a Swedish historical finding and cannot simply be extrapolated to Dutch products.

**Zak’s comment**

That is interesting and promising. It means that there might actually be some utility in what we want to investigate.

<a id="comment-d1a410b2-6216-4a3c-94c8-b44e10024d03"></a>

**Selected passage 3**

> My current recommendation
> I would keep two ambitions alive simultaneously.
> 
> The intellectual ambition is to develop the ability to translate real financial contracts into independently verifiable mathematical models, and eventually understand their valuation and risk.
> 
> The commercial ambition is to discover a group of financial professionals or investors for whom that capability solves a recurring, sufficiently expensive problem.

**Zak’s comment**

I like this approach. Let us start with the intellectual ambition first and see how that can progress later.

**Zak’s message**

Mostly 2-4, I don't have too much trouble with 1 since after you learn how trigger notes work they all look more or less the same. Let's start by investigating the Dutch market and how independent wealth managers currently deal with structured products.

### Codex · Progress update

I’ll look for Dutch wealth managers that publicly describe how they select, value and monitor structured products. I’ll also check what the Swedish comparison measured, since that could give us a useful starting point for the quantitative research.

### Codex · Progress update

I found a Dutch manager’s report that lists individual notes, issuers, barrier distances and autocall dates. It credits Kepler Cheuvreux and LexiFi, which suggests some managers already receive sophisticated monitoring through a partner. I’ll check what the report reveals about risk across the whole portfolio.

### Codex · Progress update

Wilgenhaege’s public archive gives us 70 products to start with. I also checked the Swedish study’s methodology. Its 67% figure came from overlapping historical simulations of 51 autocalls. I’ll compare two actual Dutch issues with their underlying shares, including dividends, to show what a different test can tell us.

### Codex · Reply

I think we have a much more interesting research direction now. Given your preference for questions 2–4, I would make **the economic value, valuation and portfolio management of structured products** our central research topic.

:codex-annotation{index="1" id="1498b79d-0ac1-4503-8e03-ba4df5a6e27a"}

We'll treat this as an open-ended research project. I would like us to be willing to discover that our original platform idea is commercially uninteresting if the evidence points that way.

:codex-annotation{index="3" id="d1a410b2-6216-4a3c-94c8-b44e10024d03"}

Meanwhile, the intellectual ambition gives us a productive direction regardless of the commercial outcome. I've already found some particularly interesting evidence from Dutch investment managers.

# 1. Who actually operates in the Dutch market?

The Dutch market contains several distinct types of participants whose interests and analytical requirements differ considerably.

| Participant | Dutch examples | Principal interest |
|---|---|---|
| Issuers and structurers | Van Lanschot Kempen, Société Générale, BNP Paribas | Pricing, structuring, hedging |
| Distributors | Wilgenhaege, Wijs & van Oostveen, Quant Capital | Product selection and distribution |
| Independent wealth managers | Vuurenvaart, Trustus | Client portfolio construction and risk |
| Specialist investment funds | Market Stability Fund | Generating returns through structured-product strategies |
| Custodians and intermediaries | InsingerGilissen, Saxo | Execution, administration and reporting |
| Investors | Private clients, family offices | Income, capital protection and investment performance |

Some institutions occupy multiple categories.

The [AFM's latest market overview, Figure 4.1](https://www.afm.nl/~/profmedia/files/publicaties/2026/trendzicht-2027/trend-monitor-2027.pdf#page=39) indicates approximately 100 Dutch firms in its portfolio-management category in 2026, with the number declining through consolidation.

We don't yet know what proportion actively uses structured products. That distinction matters commercially. The potential domestic customer base could be relatively small.

## 2. How independent wealth managers actually operate

I found three particularly informative examples.

### A. Vuurenvaart Vermogensbeheer — an independent wealth manager

This is probably the closest match to the type of customer we initially imagined.

Its [published investment policy](https://vuurenvaart.nl/wp-content/uploads/2025/11/Beleggingsbeleid.pdf) explicitly describes the use of structured products as a supplementary allocation within client portfolios.

Interestingly, Vuurenvaart classifies certain structured products as alternatives to bonds. To qualify, a product must satisfy criteria including:

- Guaranteed coupons throughout its lifetime.
- Exposure to broadly diversified indices.
- Euro denomination.
- A European protection barrier satisfying specified maturity-dependent thresholds.
- An investment-grade issuer.

Products failing these criteria are classified as equity alternatives.

The manager also conducts quarterly portfolio controls covering structured-product weights, issuer credit risk, concentration and deviations from model portfolios.

**This already tells us something important.** A wealth manager needs to understand what a product contributes to the overall investment mandate. Knowing its individual payoff is only part of the task.

#### I also found an actual structured-product portfolio report

This is worth opening yourself.

:codex-file-citation{path="C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/sources/Vuurenvaart-AMC-2023-05-04.pdf" purpose="source"}

The [May 2023 report](https://vuurenvaart.nl/wp-content/uploads/2023/05/Report_AMC_DE000A3G0ST7_2023-05-04.pdf#page=2) contains the following historical portfolio.

| Product | Underlying assets | Weight |
|---|---|---:|
| Autocall Barrier Reverse Convertible | S&P 500, Euro Stoxx 50 | 29.60% |
| Phoenix Memory | S&P 500, Euro Stoxx 50 | 18.69% |
| Phoenix Memory Worst-of | Emerging markets ETF, European banks index | 13.48% |
| Reverse Convertible | S&P 500, Nikkei 225 | 11.65% |
| Cash | EUR | 26.59% |

The report provides individual valuations, purchase prices, performance, barrier distances and upcoming autocall observations.

Crucially, it identifies **Kepler Cheuvreux Solutions and LexiFi** as its information sources.

Kepler independently confirms that it uses LexiFi for product monitoring, repricing, lifecycle management and risk calculations. [Kepler–LexiFi case study](https://www.lexifi.com/client-stories/kepler-cheuvreux-solutions/).

This challenges our initial commercial hypothesis. Even an independent wealth manager can potentially obtain sophisticated analytics through an intermediary. We cannot assume that smaller firms are managing everything manually in Excel.

The report dates from 2023, so we should still establish what Vuurenvaart uses today.

### B. Trustus — pooling structured products into a fund

[Trustus Structured Products Strategie](https://www.trustus.nl/beleggingsfondsen/trustus-structured-products-strategie) is a dedicated investment fund available exclusively to Trustus wealth-management clients.

Its November 2025 factsheet reported approximately **€30.9 million in assets**. [Fund factsheet](https://www.trustus.nl/media/fywpqhsx/factsheet-trustus-structured-products-strategie-2025-11.pdf).

The strategy allows the manager to purchase structured notes directly or construct similar exposures through fixed-income securities and separate derivatives.

Its [supplementary prospectus](https://www.trustus.nl/media/utyhiinb/g10-aanvullend-prospectus-structured-products-strategie-20240315-final.pdf) specifies restrictions including:

- At least 60% exposure to structures referencing broad equity indices.
- Investment-grade issuers for structured notes.
- Generally a maximum 15% allocation per issuer, increasing to 30% under specified full-collateral arrangements.

This introduces an interesting quantitative question.

Suppose a wealth manager can obtain essentially the same economic payoff by purchasing a structured note or separately purchasing bonds and entering derivative contracts.

**Under what conditions is each implementation preferable?**

That involves counterparty risk, funding, collateral, liquidity, transaction costs and derivative valuation. It is an excellent institutional quantitative finance problem.

### C. Laaken Asset Management — deliberately avoiding them

This is equally important evidence.

[Laaken's investment philosophy](https://www.laaken.nl/beleggingsstrategie/) explicitly excludes structured products, citing the importance of daily liquidity. [CapitalatWork](https://www.capitalatwork.com/nl-nl/blog/de-belangen-van-onze-clienten-staan-centraal/) has also publicly explained its preference for avoiding them.

We should investigate why some managers reject the entire asset class.

Perhaps greater transparency would change their minds. Alternatively, their objections may concern the fundamental economics of the instruments, in which case improved analytics would have limited commercial value to them.

# 3. The most interesting discovery — Market Stability Fund

This is the institution I would most like us to study in depth.

[Market Stability Fund](https://marketstabilityfund.com/strategie) is an Amsterdam-based investment fund specialising in structured-product strategies. It reported approximately **€222 million in assets in October 2026**.

Its investment objective is to achieve long-term equity-like returns with lower risk.

I retrieved its latest available factsheet and prospectus.

:codex-file-citation{path="C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/sources/MSF-October-2026.pdf" purpose="source"}

:codex-file-citation{path="C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/sources/MSF-Prospectus-2026-09-01.pdf" purpose="source"}

### How they value their positions

Section 8.5 of the [September 2026 prospectus](https://marketstabilityfund.com/participeren) describes their valuation procedure in considerable detail.

1. They obtain closing valuations from the issuing institutions on a weekly and monthly basis.
2. Every month, they select a sample of at least five products, covering every issuer.
3. They independently recalculate valuations using Bloomberg.
4. Every position is checked at least twice annually, subject to earlier sale or redemption.
5. A discrepancy exceeding 5% is escalated to the issuing institution for an explanation.

This is direct evidence of a genuine professional workflow that requires independent quantitative analysis.

It also establishes a realistic benchmark for us. Eventually, we could investigate how accurately an independently developed pricing model can reproduce institutional valuations and explain discrepancies.

### How they conduct scenario analysis

Page 3 of their [October 2026 factsheet](https://marketstabilityfund.com/factsheets) contains something particularly relevant to your recent three-note stress-test project.

They estimate the one-year portfolio performance under different market declines and different speeds of decline.

Here is a selection of their published scenarios.

| Time taken for market move | −50% | −40% | −30% | −20% |
|---|---:|---:|---:|---:|
| Immediate | −48.5% | −30.6% | +5.3% | +15.5% |
| 3 months | −47.1% | −28.0% | +8.6% | +15.9% |
| 6 months | −38.6% | −17.3% | +11.9% | +16.2% |
| 9 months | −24.0% | −1.4% | +14.4% | +16.2% |
| 12 months | −5.2% | +13.2% | +15.8% | +15.9% |

These are the fund's indicative scenario calculations, conditional on its portfolio, reinvestment assumptions and issuers meeting their obligations.

Look at the **−40% column**.

An immediate decline produces a portfolio loss of 30.6%. An equivalent decline spread over twelve months produces a positive return of 13.2%.

That is a difference of **43.8 percentage points**.

The final market level is identical. The trajectory is different.

This is where structured products become fascinating from a mathematical perspective. The portfolio evolves through coupon observations, barrier events, early redemptions, changing investment opportunities and reinvestment decisions.

Your Project 9 was a simplified introduction to this exact class of problem.

# 4. Are structured products actually worthwhile investments?

:codex-annotation{index="2" id="66fbdc1c-cba1-434f-bf6b-36783ef6ba43"}

I investigated the Swedish study more closely, and there is an important methodological qualification to my earlier description.

The regulator examined 51 actual autocallable contracts and simulated their historical performance across **186,446 possible investment outcomes**, comparing them against equally weighted portfolios of their underlying shares.

Direct equity investment produced higher returns in 67% of those simulations.

These were overlapping historical simulations, rather than 186,446 independent realised investments. [Finansinspektionen, especially pp. 8 and 13–14](https://fi.se/contentassets/ac1331adbeac4339913482f579c4db12/fi-analys-46-stora-risker-och-lagre-avkastning-med-strukturerade-investeringsprodukter.pdf#page=13).

However, I found Dutch research reaching a substantially more favourable conclusion.

## A competing Dutch study

In October 2025, Tobias van Steenis and Ivo van Wees of MSF Asset Management published [Long-term analysis of autocallable structured products](https://cfasociety.nl/uploads/vbajournaal/2025/autumn/Onderzoek3_VBA%20Journaal%20Najaar%202025%20nr%20162.pdf).

Their research simulated a rolling portfolio of autocallables between April 2006 and October 2023, estimating historical coupons and using a multi-asset Heston model for valuation.

Their reported results using monthly observations were:

| Metric | Autocallable strategy | Equally weighted indices |
|---|---:|---:|
| Annualised return | 7.95% | 4.99% |
| Annualised volatility | 21.38% | 16.54% |
| Sharpe ratio | 0.372 | 0.302 |

The authors conclude that autocallables can provide attractive risk-adjusted returns, while acknowledging their vulnerability during extreme market conditions.

Their affiliation with a fund specialising in this strategy deserves consideration when assessing their methodology.

The two studies answer different questions.

| Swedish regulator | Dutch researchers |
|---|---|
| Individual investment outcomes | Continuously reinvested portfolio |
| Individual underlying shares | Diversified equity indices |
| Existing contractual terms applied historically | Historically estimated coupons |
| Frequency of outperformance | Long-run risk-adjusted performance |

Both findings could be correct simultaneously.

**Reconciling these two studies could itself form the foundation of our research project.**

## 5. A preliminary investigation using Dutch products

I also found that [Wilgenhaege publishes its historical product results](https://wilgenhaegecapitalmarkets.nl/diensten/resultaten-beleggingsproducten/) going back to 2008.

I counted the individual entries in the published table.

| Status | Products |
|---|---:|
| Total listed | 70 |
| Completed | 55 |
| Positive reported net result | 48 |
| Negative reported net result | 7 |
| Still running | 15 |

Approximately 87% of completed products generated positive reported net results.

That sounds impressive, but positive returns alone tell us very little about relative investment performance.

I therefore performed a small comparison using three single-stock notes issued in 2023 that redeemed at their first observation.

| Note | Initial share price | Observation price | Gross dividends per share | Gross share return | Gross note return |
|---|---:|---:|---:|---:|---:|
| [ASMI 13.8%](https://wilgenhaegecapitalmarkets.nl/producten/asmi_138/) | €491.60 | €540.20 | €2.75 | +10.45% | **+17.35%** |
| [NN 14.2%](https://wilgenhaegecapitalmarkets.nl/producten/nn-142/) | €31.23 | €45.90 | €3.36 | **+57.73%** | +18.15% |
| [Besi 15%](https://wilgenhaegecapitalmarkets.nl/producten/besi-15/) | €94.38 | €149.00 | €2.15 | **+60.15%** | +19.42% |

Dividend information comes from [ASM](https://www.globenewswire.com/news-release/2024/05/13/2880824/0/en/ASM-International-N-V-announces-voting-results-of-the-Annual-General-Meeting.html), [NN Group](https://www.nn-group.com/investors/share-information/dividend-policy-and-dividend-history) and [Besi](https://www.besi.com/investor-relations/press-releases/2024/details/be-semiconductor-industries-nv-announces-results-of-2024-annual-general-meeting-of-shareholders/).

I used the distributor's published fixing prices, gross cash dividends without reinvestment and gross contractual coupons, ignoring fees, taxes and settlement timing.

All three products generated attractive positive returns. Two substantially underperformed direct ownership.

This is an illustrative sample with obvious selection bias. It cannot establish anything statistically meaningful yet, particularly because selecting early-redemption cases favours rising equity markets.

Nevertheless, we now have evidence that the underlying data required for a Dutch investigation is at least partially accessible.

# 6. Where I think our research should go

My thinking has evolved somewhat following this investigation.

I would organise our intellectual exploration around four connected research questions.

| Research question | Quantitative subject |
|---|---|
| Do structured products improve investor outcomes? | Empirical finance, backtesting, statistics |
| Are investors adequately compensated for the risks they assume? | Derivative pricing, implied volatility, risk premia |
| How can structured products improve a diversified portfolio? | Portfolio theory, dependence, tail risk |
| How should a portfolio of these instruments be managed dynamically? | Path dependence, stochastic modelling, reinvestment and hedging |

The commercial possibilities can emerge naturally from discovering which analytical questions are difficult to answer with existing tools.

For example, the Vuurenvaart portfolio contains three different products referencing the S&P 500, collectively representing **59.94% of portfolio value**. That does not imply 59.94% effective equity exposure. Calculating the true exposure would require understanding the nonlinear sensitivities and interactions of the instruments.

That is exactly the sort of problem I would find worth investigating further.

---

**My recommendation for our next discussion is to examine the Dutch autocallable study in detail.**

I would like us to understand its methodology, question its assumptions, compare it against the Swedish regulator's findings and identify what would constitute a genuinely fair experiment.

There is a fundamental financial question underneath all of this that I think is worth exploring first.

Suppose a bank constructs a structured note, sells it to an investor, hedges its exposure and earns a commercial margin. The distributor also receives compensation. The investor ultimately bears these costs.

**Where could a genuine economic advantage for the investor come from?**

If we can develop a rigorous answer to that question, we will have a much better foundation for everything that follows.

---

<a id="exchange-3"></a>

## 3 · Valuations, stress tests and evidence

**19 December 2026 · 14:07**

### Zak

<a id="comment-16dd72c4-192c-4dc3-96c7-1843bc755a5a"></a>

**Selected passage 1**

> Under what conditions is each implementation preferable?
> 
> That involves counterparty risk, funding, collateral, liquidity, transaction costs and derivative valuation. It is an excellent institutional quantitative finance problem

**Zak’s comment**

Yes, that is a very interesting question and one that hides a lot of complexity and is not easily answerable (I would think).

<a id="comment-489aa518-f2fe-4ba4-8980-641ebead6995"></a>

**Selected passage 2**

> A discrepancy exceeding 5% is escalated to the issuing institution for an explanation.

**Zak’s comment**

That sounds like quite a large discrepancy for it to be the threshold of investigating any differences in valuation. Unless I am not understanding correctly what this 5% is or accounts for.

<a id="comment-97c49d70-8174-4c10-8341-f8efdd381471"></a>

**Selected passage 3**

> we could investigate how accurately an independently developed pricing model can reproduce institutional valuations and explain discrepancies.

**Zak’s comment**

I am not exactly certain what this is doing here. They already buy the structured products from the issuers, then after the fact they check if they are sold in a fair price? Or?

<a id="comment-642a4c01-2fb8-45b9-b38b-068abd298337"></a>

**Selected passage 4**

> Time taken for market move	−50%	−40%	−30%	−20%
> Immediate	−48.5%	−30.6%	+5.3%	+15.5%
> 3 months	−47.1%	−28.0%	+8.6%	+15.9%
> 6 months	−38.6%	−17.3%	+11.9%	+16.2%
> 9 months	−24.0%	−1.4%	+14.4%	+16.2%
> 12 months	−5.2%	+13.2%	+15.8%	+15.9%

**Zak’s comment**

On this table; declines of -50% or -40% are insane no? When does the market fall like crazy by this much? Almost never, or am I missing something?

<a id="comment-1d2604d4-75ed-4f9b-bd27-b2bac5f15600"></a>

**Selected passage 5**

> Look at the −40% column.
> 
> An immediate decline produces a portfolio loss of 30.6%. An equivalent decline spread over twelve months produces a positive return of 13.2%.
> 
> That is a difference of 43.8 percentage points.
> 
> The final market level is identical. The trajectory is different.
> 
> This is where structured products become fascinating from a mathematical perspective. The portfolio evolves through coupon observations, barrier events, early redemptions, changing investment opportunities and reinvestment decisions.

**Zak’s comment**

Right yes. This definitely looks like a case where coupon premiums were paid or something of that sort.

<a id="comment-4e00d048-c8b9-492c-8a66-fa8821622b6b"></a>

**Selected passage 6**

> Both findings could be correct simultaneously.
> 
> Reconciling these two studies could itself form the foundation of our research project.

**Zak’s comment**

Naively I am thinking that there should be a way to settle this argument. There have been so many structured products over the years and so much historic data on underlying prices etc that one, after careful analysis of the abundance of data, can reliably answer that question. Of course the answer might different based on an economic period or country etc, but that could be taken into account to.

<a id="comment-cd822c5e-67e3-4f97-b72e-8a5e2535970c"></a>

**Selected passage 7**

> The commercial possibilities can emerge naturally from discovering which analytical questions are difficult to answer with existing tools.

**Zak’s comment**

Yes I like that. Good point.

<a id="comment-084f50e8-2f86-475e-a108-28cc026c5581"></a>

**Selected passage 8**

> Where could a genuine economic advantage for the investor come from?
> 
> If we can develop a rigorous answer to that question, we will have a much better foundation for everything that follows.

**Zak’s comment**

Yes I agree, good question to ask.

### Codex · Progress update

I’ll recheck the fund’s valuation policy and stress scenarios, then look at historical market declines and what the two studies can tell us about investor outcomes. The distinction between an issuer’s price today and the price paid at purchase matters here.

### Codex · Progress update

The prospectus separates the 5% trigger for contacting an issuer from a 1% threshold for confirmed errors in the fund’s value per unit. I also found that the fund’s existing positions had an average of about seven months left to run. That helps explain why the speed of a decline matters so much.

### Codex · Reply

I think we're starting to uncover the beginnings of a genuine quantitative research question. Your observations about valuation discrepancies, extreme market movements and historical performance are actually quite closely connected.

Let me address each of them, because I also discovered some additional details in the Market Stability Fund documentation that clarify their methodology.

# 1. Why would a fund independently value something it has already purchased?

:codex-annotation{index="3" id="97c49d70-8174-4c10-8341-f8efdd381471"}

There are two distinct valuation problems here.

### At issuance

Suppose Goldman Sachs offers a structured note for €1,000. An investment manager might independently calculate its theoretical value and obtain €965.

The manager can then investigate the €35 difference, negotiate better conditions, compare competing issuers or reject the investment.

This is pre-trade analysis.

### During the lifetime of the product

Suppose the manager purchases the note. Six months later, the underlying assets have declined, implied volatility has increased and interest rates have changed.

**What is the note worth today?**

This question matters even if the manager intends to hold it until maturity.

Imagine a fund with the following balance sheet.

| Asset | Current valuation |
|---|---:|
| Government bonds | €40 million |
| Equities | €30 million |
| Structured products | €30 million |
| **Total** | **€100 million** |

Suppose the fund has one million outstanding units and no liabilities. Its Net Asset Value (NAV) per unit is €100.

Now suppose the structured products are actually worth €27 million. The correct NAV per unit becomes €97.

If an existing investor redeems 10,000 units at the incorrectly calculated price, they receive €30,000 more than they should. The remaining investors effectively bear that loss.

This is one reason why reliable ongoing valuation is essential.

For many structured products, there is no sufficiently liquid secondary market providing an independently observable price. The issuer may be the primary source of pricing information. [The SEC's structured-notes bulletin discusses this limitation](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-76).

MSF's independent checks are therefore primarily concerned with **the reliability of current portfolio valuations**.

# 2. Is a 5% valuation discrepancy unusually large?

:codex-annotation{index="2" id="489aa518-f2fe-4ba4-8980-641ebead6995"}

Your interpretation of the percentage is broadly correct. I went back through sections 8.5–8.8 of the prospectus.

:codex-file-citation{path="C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/sources/MSF-Prospectus-2026-09-01.pdf" purpose="source"}

There are actually three separate controls.

| Control | Purpose |
|---|---|
| Individual product discrepancy exceeding 5% | Escalation to the issuer for an explanation |
| Excessive changes relative to previous valuations | Investigation by the fund administrator |
| Confirmed NAV calculation error exceeding 1% | Assessment of investor harm and potential corrective action |

The first threshold deserves particular attention.

Suppose Bloomberg calculates a value of €900 and the issuer supplies €950. The relative difference is approximately 5.56%, triggering escalation under the prospectus.

I would consider that an economically significant discrepancy. However, the prospectus does not establish that smaller differences are ignored or that 5% is a typical pricing error.

Several things can cause two sophisticated institutions to disagree on the valuation of an autocallable:

- Different implied volatility surfaces.
- Different assumptions about correlations between stocks.
- Different dividend forecasts.
- Different issuer credit and funding assumptions.
- Different treatment of volatility dynamics.
- Different market data timestamps or bid–ask conventions.
- An incorrectly represented contractual condition.

Some of these are perfectly legitimate modelling disagreements. Others are errors.

Also, if a particular position represents 2% of the fund, a 5% discrepancy in its valuation corresponds approximately to a 0.1% discrepancy in the overall NAV, assuming everything else remains unchanged.

What I find particularly interesting is the following research question.

**How much disagreement should we expect between two correctly implemented pricing models calibrated to the same observable market?**

That is a question about model risk, and I would very much like us to investigate it eventually.

# 3. Buying a structured note versus constructing it independently

:codex-annotation{index="1" id="16dd72c4-192c-4dc3-96c7-1843bc755a5a"}

There is a beautiful theoretical starting point here.

Consider two portfolios with exactly identical cash flows in every possible state of the world. Under the usual frictionless-market assumptions, the law of one price requires them to have identical values.

Now consider two implementations of a structured investment.

| | Implementation A | Implementation B |
|---|---|---|
| Instrument | Bank-issued structured note | Bonds plus OTC derivatives |
| Principal | Exposed to issuing bank | Invested separately |
| Derivative exposure | Embedded | Explicit |
| Collateral management | Generally handled within the structure | Potentially required directly |
| Credit exposure | Primarily the issuer | Bond issuers and derivative counterparties |
| Operational complexity | Lower | Higher |

Once we introduce default, collateral, funding and liquidity, the assumption of identical cash flows becomes questionable.

Interestingly, MSF's October 2026 factsheet reports that **100% of its structured positions were implemented through the separate building blocks** at that time.

Its prospectus also describes the use of initial and variation margin for the OTC derivatives.

This gives us a practical example of an institution choosing the more complicated implementation. We should investigate what motivated that decision and under what circumstances the additional complexity pays for itself.

# 4. How realistic are market declines of 40–50%?

:codex-annotation{index="4" id="642a4c01-2fb8-45b9-b38b-068abd298337"}

The timescale is crucial.

A 50% instantaneous decline across several major equity indices would be an extraordinarily extreme event. A cumulative decline of that magnitude over a year is historically quite possible.

For example:

- On Black Monday, 19 October 1987, the S&P 500 declined approximately 20% in a single day. [Federal Reserve historical analysis](https://www.federalreserve.gov/pubs/feds/2007/200713/index.html).
- During 2008, the Dutch AEX index lost approximately **52%** of its value. [Historical Dutch market report](https://www.dutchnews.nl/2009/01/aex_share_index_halves_in_2008/).

There is an important distinction between two exercises.

| Exercise | Question |
|---|---|
| Probabilistic risk modelling | How likely is a particular loss? |
| Stress testing | What happens if a particular event occurs? |

MSF's table belongs to the second category.

It becomes especially interesting when you consider the nonlinear structure of these investments. If your portfolio contains products with protection barriers at 60% of their starting levels, a 40% decline is approximately where you might encounter a dramatic transition in portfolio behaviour.

You deliberately investigate that region because you want to understand the consequences of crossing it.

In fact, I would be concerned if a risk manager responsible for such products restricted their stress tests to relatively ordinary market movements.

# 5. Why does the speed of the decline matter so enormously?

:codex-annotation{index="5" id="1d2604d4-75ed-4f9b-bd27-b2bac5f15600"}

Coupon payments are certainly part of the explanation. However, I think there is a more significant mechanism here.

I revisited the factsheet.

:codex-file-citation{path="C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/sources/MSF-October-2026.pdf" purpose="source"}

The fund reports the following characteristics.

- Average remaining contractual lifetime of **0.6 years**, assuming no early redemptions.
- Maximum remaining contractual lifetime of **0.9 years**.
- Average outstanding annual coupon of 14.9%.
- Average remaining protection buffer of just over 37%.
- Reinvestment of proceeds in the scenario analysis at the average coupon over the preceding twelve months.

Consider a simplified hypothetical example.

A €1,000 note has six months remaining until maturity. Its initial underlying level was 100, its current level is 90, its European protection barrier is 60 and its coupon barrier is 70. Suppose the remaining conditional coupon is €70.

We impose two market paths, both ending 40% below today's level.

| Month | Immediate decline | Gradual decline |
|---|---:|---:|
| 0, before shock | 90 | 90 |
| 0, after shock | 54 | 90 |
| 3 | 54 | 81 |
| **6 — maturity** | **54** | **72** |
| 9 | 54 | 63 |
| 12 | 54 | 54 |

At maturity, assuming the usual one-for-one downside repayment below the protection barrier:

| | Immediate | Gradual |
|---|---:|---:|
| Coupon | €0 | €70 |
| Principal repayment | €540 | €1,000 |
| Total repayment | **€540** | **€1,070** |

The difference is €530, of which only €70 comes from the coupon.

Furthermore, the investor in the gradual-decline scenario can reinvest at month six, when the market is already substantially lower, potentially obtaining a new product with a lower absolute protection barrier.

This is a very powerful mechanism.

The precise MSF results cannot be reconstructed from their factsheet alone. Their reinvestment assumptions also deserve scrutiny, particularly whether comparable investment conditions would actually remain available during a crisis.

# 6. Can historical data settle the argument?

:codex-annotation{index="6" id="4e00d048-c8b9-492c-8a66-fa8821622b6b"}

I largely agree with your intuition, with one important qualification.

**We can obtain a convincing empirical answer to a sufficiently precise question.** The broader question of whether structured products are superior investments requires us to define what superior means.

### What would constitute superiority?

Suppose we compare two hypothetical investment strategies.

| Metric | Strategy A | Strategy B |
|---|---:|---:|
| Annualised return | 8% | 7% |
| Annualised volatility | 20% | 12% |
| Probability of a positive year | 65% | 90% |
| Worst annual loss | −35% | −65% |

Which would you prefer?

The answer depends on your investment objectives and tolerance for extreme losses.

Structured products make this particularly important because their return distributions can be highly asymmetric. A strategy may generate frequent, relatively modest gains punctuated by occasional catastrophic losses.

Consequently, a comparison based purely on the Sharpe ratio or the frequency of outperformance would be incomplete.

### There is also a statistical problem with the apparent abundance of data

The Swedish study generated 186,446 simulated outcomes from 51 actual contracts using historical prices. [See the methodology in Appendix 2](https://www.fi.se/contentassets/ac1331adbeac4339913482f579c4db12/fi-analys-46-stora-risker-och-lagre-avkastning-med-strukturerade-investeringsprodukter.pdf#page=13).

Imagine simulating two five-year autocallables purchased on consecutive trading days.

Their underlying price histories overlap almost entirely.

Even if we simulate 100,000 investments spanning the 2008 financial crisis, we have still observed only one 2008 financial crisis.

This is analogous to estimating an expectation from highly correlated samples in a physics simulation. The effective sample size can be much smaller than the number of observations.

There is another, potentially more fundamental problem.

### Historical prices do not necessarily tell us what products would have been offered

Suppose we take Triple Dutch 15, with its definitive 17% annual coupon, and simulate how it would have performed had it been issued in 2010.

Would an issuing bank actually have offered a 17% coupon in 2010?

That would depend on the prevailing interest rates, implied volatilities, correlations, dividend expectations, credit spreads and other market conditions.

We must distinguish between two research designs.

| Historical product study | Simulated investment strategy |
|---|---|
| Use products actually issued | Construct hypothetical products |
| Use their actual contractual terms | Estimate realistic terms at each historical date |
| Measure realised investor outcomes | Measure historical strategy behaviour |
| Limited by available documentation | Limited by model assumptions and historical market data |

Both are valuable.

I would personally start with the first, because it gives us an empirical foundation against which we could subsequently validate the second.

## 7. Something particularly interesting in the Dutch research

I reread the [Dutch autocallable study](https://cfasociety.nl/uploads/vbajournaal/2025/autumn/Onderzoek3_VBA%20Journaal%20Najaar%202025%20nr%20162.pdf#page=3), and there is a finding that I think deserves considerable scrutiny.

The authors report:

| Quantity | Probability |
|---|---:|
| Average model-implied knock-in probability | 15.8% |
| Observed knock-in frequency | 4.2% |

They interpret this discrepancy as evidence supporting the existence of a volatility premium.

This brings us directly to a topic that you will encounter repeatedly in quantitative finance.

\[
\mathbb P(\text{knock-in})
\quad\text{versus}\quad
\mathbb Q(\text{knock-in})
\]

The first concerns the probability under the real-world measure. The second concerns the probability under a risk-neutral pricing measure.

We need to establish exactly how the researchers generated their model probabilities. If they calculated risk-neutral knock-in probabilities, a difference from historical frequencies would be entirely compatible with correctly priced markets.

Investors may be willing to pay a substantial premium to insure themselves against particularly undesirable economic states. The [BIS explains the relationship between implied volatility, realised volatility and risk premia](https://www.bis.org/publications/volatility-concepts-and-risk-premium).

This is where I would challenge the interpretation that the market is necessarily inefficient.

# 8. Where does the genuine economic advantage come from?

:codex-annotation{index="8" id="084f50e8-2f86-475e-a108-28cc026c5581"}

My current leading hypothesis is that, for many autocallable products, part of the investor's economic return comes from **selling financial insurance**.

The investor accepts exposure to adverse market movements, potentially sacrifices substantial upside and receives enhanced conditional income in exchange.

There are several possible sources of investor value.

| Source | Economic explanation |
|---|---|
| Volatility risk premium | Compensation for accepting volatility-related risks |
| Tail risk premium | Compensation for bearing severe losses in adverse states |
| Investor preferences | A particular distribution of future cash flows may better suit the investor |
| Market access | The product provides exposure to derivatives otherwise difficult to trade |
| Pricing inefficiency | Certain contracts might offer unusually attractive terms relative to their risks |

These are hypotheses we should distinguish carefully.

An investor can receive an attractive expected return from a fairly priced instrument, even after paying the bank a margin, provided they are willing to bear risks for which other market participants are prepared to pay.

Whether the compensation is sufficient is the interesting question.

:codex-annotation{index="7" id="cd822c5e-67e3-4f97-b72e-8a5e2535970c"}

And that is where the commercial possibilities could eventually emerge. An independent platform capable of evaluating the economic compensation for these risks could be valuable to a professional selecting between competing products.

We still need to demonstrate that existing tools leave this question inadequately answered.

---

# Where I would take our research next

I would propose the following as our first serious research question.

> **Under what market conditions, and for which contractual structures, have equity-linked autocallable notes provided superior risk-adjusted outcomes to direct investment in their underlying assets, after accounting for costs?**

Before collecting a large dataset, I would like us to understand the economics of a single autocallable more deeply.

In particular, imagine that we are sitting on opposite sides of a transaction. You are the investor, and I am the structuring desk at Van Lanschot Kempen.

You give me €1,000. I offer you a product promising a conditional annual coupon of 17%, while conventional interest rates are considerably lower.

**What exactly are you selling me that makes me willing to offer you such a high coupon?**

I think reconstructing that transaction from first principles is the most productive mathematical starting point.

---

<a id="exchange-4"></a>

## 4 · Choosing the first question and preserving the research

**19 December 2026 · 16:37**

### Zak

<a id="comment-45a23179-296b-4db9-8c27-9d1564734b3f"></a>

**Selected passage 1**

> How much disagreement should we expect between two correctly implemented pricing models calibrated to the same observable market?
> 
> That is a question about model risk, and I would very much like us to investigate it eventually.

**Zak’s comment**

I agree, this is a very interesting question to investigate eventually.

<a id="comment-55434725-df1f-478f-93db-020b853af3fd"></a>

**Selected passage 2**

> It becomes especially interesting when you consider the nonlinear structure of these investments. If your portfolio contains products with protection barriers at 60% of their starting levels, a 40% decline is approximately where you might encounter a dramatic transition in portfolio behaviour.
> 
> You deliberately investigate that region because you want to understand the consequences of crossing it.

**Zak’s comment**

Yes, excellent point. Now I understand much better the motivation behind these stress-testing decline scenarios.

<a id="comment-1f3ee071-f523-45b8-a0f9-b5ab821c65a8"></a>

**Selected passage 3**

> Where I would take our research next
> I would propose the following as our first serious research question.
> Under what market conditions, and for which contractual structures, have equity-linked autocallable notes provided superior risk-adjusted outcomes to direct investment in their underlying assets, after accounting for costs?
> 
> Before collecting a large dataset, I would like us to understand the economics of a single autocallable more deeply.
> 
> In particular, imagine that we are sitting on opposite sides of a transaction. You are the investor, and I am the structuring desk at Van Lanschot Kempen.
> 
> You give me €1,000. I offer you a product promising a conditional annual coupon of 17%, while conventional interest rates are considerably lower.
> 
> What exactly are you selling me that makes me willing to offer you such a high coupon?
> 
> I think reconstructing that transaction from first principles is the most productive mathematical starting point.

**Zak’s comment**

I completely agree, let us start with that as our first serious research question. I think it would be very valuable to also keep a log of what we are discussing and of what we are currently researching. We should have a markdown file with updates on what we are currently investigating and why. What is our goal for now, for instance. I would also like a separate markdown file with a complete transcript of this chat; in the case that I want to pick up this project from another computer an agent can just look at the files and be up-to-date. Lastly I think a more human-readable PDF/Overleaf Latex document with similar updates and findings, coupled with sources and links to those sources, similar to how you have outlined things in your answers so far would be very very useful as we move forward.

**Zak’s message**

I very much agree with this first research direction. Let us keep the broad picture in mind while we are delving into more specific sections as we go forward. Trying to not get extremely lost (somewhat lost is fine and also very interesting) into one particular research direction while losing track of why we started this can get exhausting if it happens all the time, so let us keep that in mind. I particularly like this direction and I would like to arrive to some interesting conclusion for it at the end.

### Codex · Progress update

I’ll create a research log, a separate transcript and an Overleaf-ready LaTeX report with a compiled PDF. I’ll keep the main question, the current calculation and the evidence we’d need for a conclusion visible in each update. I’ll use the PDF skill to check the finished report.

### Codex · Progress update

I recovered the conversation from the thread, including all 14 annotated selections and your comments. I’ll preserve the original wording in the transcript and keep later corrections in the research log. The LaTeX compiler is fetching its standard files now.

### Codex · Progress update

I’ll give the log a clear stopping point for each line of inquiry. For the first one, we’ll identify what the investor gives up for the coupon, then use that insight to define a fair comparison with owning the shares. I’ll keep model disagreement on the list for later.

### Codex · Progress update

The log now separates what we’ve established from what we still need to test. I also worked out a useful comparison for the report. At ASMI’s first call, the share would have needed to close at €574.14 to match the note after including the dividend. It closed at €540.20. The other two examples went the other way.

### Codex · Progress update

I’ve put the unanswered calculation at the front of the report so we can pick it up directly. I’m also keeping the confirmed first coupon separate from the unresolved maturity wording. We still need the issuer’s definitive terms to settle that second point.

### Codex · Progress update

The report now includes the Dutch and Swedish studies and a chart of the fund’s stress scenarios. One finding worth keeping in view is that the Dutch strategy’s reported Sharpe ratio beats the equal-weight basket but trails the S&P 500. That’s a reason to choose the benchmark before looking at the results.

### Codex · Progress update

I’ve checked all six rendered pages and confirmed that the PDF’s 24 source links match the LaTeX. I’m packaging the transcript and research files together for use on another computer. The separate Overleaf ZIP contains only the report source, so you can share it without the private conversation.

### Codex · Reply

**Our first goal is to find out when an autocallable has rewarded investors enough for the risk they took, compared with owning the same shares after costs.** We’ll start with what pays for the coupon. Once we can explain who gains and loses in a rally, a flat market and a sharp fall, we’ll return to the historical comparison. :codex-annotation{index="3" id="1f3ee071-f523-45b8-a0f9-b5ab821c65a8"}

I’ve recorded the stress-testing question as resolved. :codex-annotation{index="2" id="55434725-df1f-478f-93db-020b853af3fd"} I’ve also saved the question of how far two correctly implemented pricing models calibrated to the same market can disagree for a later investigation. :codex-annotation{index="1" id="45a23179-296b-4db9-8c27-9d1564734b3f"}

### Research files

- [Research log](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/RESEARCH_LOG.md) with the goal, evidence, open questions and when to move on.
- [Complete conversation transcript](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/TRANSCRIPT.md) including all 14 annotated selections and your comments.
- [Private handoff ZIP](C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/Autocallables-handoff.zip) with the log, transcript, report and source. On another computer, start with `RESEARCH_LOG.md`.
- [Overleaf ZIP](C:/Users/zakos/.codex/visualizations/2026/12/18/01a28a1c-8144-7383-8a7f-1027e72f9889/Autocallables-Overleaf.zip) and [standalone LaTeX source](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/main.tex). The six-page report includes two charts and 24 linked sources.

:codex-file-citation{path="C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/output/pdf/Autocallables.pdf" purpose="output"}

I compiled and checked the PDF locally. Nothing was uploaded or committed. The report flags one unresolved point about Triple Dutch’s maturity wording because we still lack the issuer’s definitive Final Terms.

### What pays for the 17% coupon?

The [Triple Dutch product record](https://wilgenhaegecapitalmarkets.nl/producten/triple-dutch-15/) gives us a conditional 8.5% every six months. To understand what the investor gives up in exchange, let’s isolate one feature first.

Take a simplified €1,000 note on one share. Ignore coupons, interest, default and early redemption. At maturity, the bank returns the full €1,000 if the share closes at or above 70% of its starting price. Below 70%, it returns €1,000 multiplied by the final price divided by the starting price.

**How much more principal does the bank owe you at a closing level of 70% compared with 69%?**

---

<a id="exchange-5"></a>

## 5 · Physics and mathematics lecture-note format

**19 December 2026 · 17:08**

### Zak

*Style references supplied with this message*

- [Perturbiner methods in scattering amplitudes_2607.06661v2.pdf](<C:/Users/zakos/Downloads/Perturbiner methods in scattering amplitudes_2607.06661v2.pdf>)
- [LiP-fulllecturenotes-2025 .pdf](<C:/Users/zakos/Downloads/LiP-fulllecturenotes-2025 .pdf>)
- [Lectures on twistor theory_Tim_Adamo.pdf](<C:/Users/zakos/Downloads/Lectures on twistor theory_Tim_Adamo.pdf>)

I really liked the PDF you created but I want it to be more of the style and format of what we are used to in Physics/Math lecture notes. Of course feel free to include any graphs or pictures but I want the look/aesthetics to feel more like some of the lecture note we are used to. I will attach some examples here to have as a reference. Again the content of the material should stay the same, it is more the style that I wish to change. Also include when it comes to the sources include a separate reference section in the bottom like we do in research papers with hypelinks throughout when we are referring to those sources. Again I want the style to look more scientific and academic rather that what you have made now.

### Codex · Progress update

I’ll compare the three lecture-note examples with the current report, then restyle the LaTeX and move the sources into a numbered bibliography with clickable citations. I’ll keep the text, calculations and figures intact.

### Codex · Progress update

The examples share numbered sections, restrained typography and centred page numbers. I’ll use the *Perturbiner* paper’s title, abstract and contents layout, Adamo’s equation numbering and references, and the *Lie Groups* notes’ treatment of exercises. The existing barrier question will stay open.

### Codex · Progress update

I’ve matched the 24 source links to numbered bibliography entries and checked the publication details for the Dutch and Swedish studies. The citations will take you to the relevant entry, where the title opens the original source.

### Codex · Progress update

The first proof has all 24 citations linked correctly, and the bibliography fits on one page. I spotted a page break that separates the valuation threshold from its explanation, so I’ll adjust the layout and check the figures and tables again.

### Codex · Progress update

The revised eight-page PDF keeps both figures, all six tables and the open exercise. I’ve checked every page and verified that all 24 citations point to the bibliography and that its links match the original URLs. I’ll refresh the Overleaf and private handoff archives now.

### Codex · Reply

I restyled the report as **eight pages of physics-style lecture notes**. It now has an abstract, a linked contents page, numbered sections and equations, and captioned figures and tables. I preserved the analysis, both graphs and the unanswered exercise.

:codex-file-citation{path="C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/output/pdf/Autocallables.pdf" purpose="output"}

Each numbered citation jumps to **References** on page 8. Click the title there to open the original source. I verified all 24 citation destinations and checked that the URLs match the previous edition.

[Overleaf ZIP](C:/Users/zakos/.codex/visualizations/2026/12/19/01a28ed3-ae1b-73d2-9aa4-e429e1be9a67/Autocallables-Overleaf.zip) · [LaTeX source](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/main.tex) · [Private handoff ZIP](C:/Users/zakos/.codex/visualizations/2026/12/19/01a28ed3-ae1b-73d2-9aa4-e429e1be9a67/Autocallables-handoff.zip)

The Overleaf ZIP contains only the report source. The private handoff also includes the PDF, research log and transcript. I compiled the PDF locally and haven’t uploaded it to Overleaf.

---

<a id="exchange-6"></a>

## 6 · Keeping the lecture-note style

**19 December 2026 · 17:24**

### Zak

We have made some changes to our latex documents, have a look. I really like these changes and we should keep any updates we do on the same style.

### Codex · Progress update

I’ll look at the revised LaTeX and rendered pages, then record the style in the research handoff so future updates follow it. I’ll use the PDF skill to check the layout.

### Codex · Progress update

I’ve reviewed all eight pages. The log already describes the lecture-note edition, so I’ll add a short instruction to reuse its LaTeX conventions and keep the notes themselves unchanged.

### Codex · Reply

I’ll use the current **physics lecture-note style** for future updates. I particularly like how equations (2.1) and (2.2) introduce the general rule, then apply it to Triple Dutch’s actual prices. That’s a useful pattern for our later derivations.

I reviewed all eight pages of :codex-file-citation{path="C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/output/pdf/Autocallables.pdf" purpose="source"} and recorded the preference in the [research log](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/RESEARCH_LOG.md) and [transcript](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/TRANSCRIPT.md). The LaTeX and PDF are unchanged.

---

<a id="exchange-7"></a>

## 7 · Pausing the report

**21 December 2026 · 12:06**

### Zak · Comments on the draft

The excerpts below reproduce the selected text supplied with the five page annotations. The first and fifth selections end mid-sentence in the annotation text.

**1 · Page 2**

> Exercise 1.1 Consider a simpliﬁed single-share note with €1,000 nominal. Ignore coupons, interest, default and early redemption. If the share closes at or above 70% of its initial price at maturity, the issuer returns the full €1,000. Below 70%, it returns €1,000 times the ﬁnal price divided by the initial price. How much more principal does the issuer owe at 70% than at 69%? Draw the two cash ﬂows before adding the other features of the Dutch note. The calculation isolates a risk that an invest

I don't understand what is the point of this paragraph? Delete it, these things are rather trivial.

**2 · Page 5**

> .3 A risk premium is a hypothesis The authors [13] compare a modelled knock-in probability of 15.8% with 4.2% observed in the replay. Check the probability measure ﬁrst. A risk-neutral pricing probability Q(A) weights states by their market prices. A historical frequency estimates a real-world probability P(A) under additional assumptions. A gap alone cannot establish mispricing [14].

This paragraph is so badly written. Please stop writing like an AI model and write more like a human being. Either describe things in a nice coherent way or don't describe them at all. Stringing concepts that we have discussed to try to put them inside the PDF does not make it any better or more informative.

**3 · Page 5**

> Two investments begun a day apart can share nearly their entire market history. Many contracts also experience the same crisis. The count gives the number of comparisons, while the independent evidence on severe losses is much thinner

This does not fit at all with what was said on the previous paragraph. Either provide additional context or remove it entirely.

**4 · Page 6**

> A share that starts at 100 and falls to 60 reaches a barrier at 60% of its initial price. If it is already at 80 today, only a further 25% fall reaches 60

This sentence again says something trivial. Also why would a share start at 80 today? By definition it starts at 100% at time zero.

**5 · Page 7**

> What would change our view? The practical test is whether independent analysis would change a purchase, a position size or a decision to hold. The Dutch examples identify real decisions. Demand for another commercial tool remains unveriﬁed. 6.1 What managers already do Portfolio construction. Vuurenvaart [17] describes quarterly controls. In its May 2023 report [18] three notes referenced the S&P 500. Their weights added to 59.94% of the portfolio. That tells us where to look for common risk. Th

As it stands right now I wouldn't consider this document as fit for human consumption. It offer little to no value that I couldn't get from reading our chat history. I think it would be more useful to stop updating this external document for now. Later once we have investigated much more it would be more useful to compile such a PDF research report document. So far it reads as a hastily written AI slop that tries to combine all of our few conversations so far for this project. Nonetheless, keep in mind the previous annotations/comments for future edits and compiles.

### Codex · Progress update

I’ll pause the report and leave both the LaTeX and PDF untouched. I’ll record the five comments in the project notes and remove Exercise 1.1 from the next-session instructions.

### Codex · Progress update

The research log now records what to cut and which claims need a fuller argument. I also corrected the handoff so future sessions won’t prompt you with the barrier exercise or trigger a PDF update.

### Codex · Reply

**The report is on hold.** I left the LaTeX and PDF unchanged and recorded all five comments in the [research log](C:/Users/zakos/OneDrive/Έγγραφα/GitHub/options_pricing_and_hedgings_lab/research/structured_products/RESEARCH_LOG.md). We’ll skip Exercise 1.1 and cut it when we return to the draft.

I tried to fit too much of our conversation into the paper before we had a finding worth explaining. We’ll keep working in the chat and Markdown notes until we have a conclusion we can defend.

On the 80% example, I meant the share’s level on a later valuation date. Its normalised level at issuance is 100%. I left the change of date implicit, and the example adds little to the stress analysis. I’ve marked it for removal.

---

<a id="exchange-8"></a>

## 8 · Decomposing Triple Dutch at issuance

**21 December 2026 · 12:10**

### Zak

Let us get back to our research. How would we go about decomposing Triple Dutch 15 into a bond and a portfolio of derivatives to understand where this 17% coupon comes from?

### Codex · Progress update

I’ll check the product terms against our notes, then separate the issuer’s borrowing from the risks the investor takes on. I’ll keep the report on hold.

### Codex · Progress update

The detailed schedule confirms the key distinction. If the note survives to maturity and the worst share finishes below 70%, the investor bears the entire fall from its starting price. That creates a separate option worth isolating because we can ask how much of the coupon it pays for.

### Codex · Progress update

I’ve separated the cash-flow identity from the valuation question in the log. The terms tell us exactly what the investor sells. To see whether €85 per half-year was fair, we’d need to price those claims using the market at issuance.

### Codex · Reply

I’d start by pricing **the right to get your €1,000 back**. Once we know what that promise is worth under Triple Dutch’s conditions, we can ask how much of the issue price is left to pay coupons.

The surprising part is that the investor effectively sells **two** downside options. One of them costs the investor a fixed €300 of principal if the note survives to maturity and the worst share finishes below 70%. We can price that €300 separately.

### 1. What exactly does the investor sell?

Take the investor’s perspective at issuance. For each of NN Group, Euronext and Adyen, divide its share price on observation date \(i\) by its initial price. Call the smallest of those three ratios \(W_i\). Let \(S\) denote the event that the note reaches the sixth observation without an earlier call.

Under [Wilgenhaege’s detailed payment schedule](https://wilgenhaegecapitalmarkets.nl/producten/triple-dutch-15/), the loss of principal relative to repayment at par is

\[
L=1{,}000\,\mathbf 1_S(1-W_6)\mathbf 1_{\{W_6<0.70\}}.
\]

Below the barrier, we can write \(1-W_6=0.30+(0.70-W_6)\). That gives us the two options.

\[
L=\mathbf 1_S\left[
\underbrace{1{,}000(0.70-W_6)^+}_{\text{put struck at 70\%}}
+\underbrace{300\,\mathbf 1_{\{W_6<0.70\}}}_{\text{cash-or-nothing put}}
\right].
\]

The investor is **short both options** on the worst-performing share. The first put makes the investor bear losses beyond a 30% decline. The second, a *digital put*, takes away the entire 30% cushion if the final fixing falls below the barrier. Both options disappear if the note autocalls. A temporary dip below 70% can affect a coupon if it coincides with an observation, but only the final fixing can trigger this principal loss.

### 2. Add the bond and the coupons

Start with a Van Lanschot Kempen zero-coupon bond paying €1,000 at final settlement. Add a contract that, upon an autocall, exchanges that future €1,000 for €1,000 at the earlier settlement date. This captures the timing of principal without giving the bank discretion over when to call.

The investor is also **long a strip of digital coupons with memory**. At each observation while the note is alive, \(W_i\geq0.70\) releases the current coupon and any missed coupons. Otherwise they carry forward, expiring unpaid if the final test fails. On dates 2–5, \(W_i\geq1\) also returns principal and ends the contract. That explains why the first observation paid €85 and left the note alive. [Wilgenhaege confirms the 17% annual rate fixed at issue.](https://wilgenhaegecapitalmarkets.nl/hoe-werkt-eigenlijk-zon-triple-dutch-cash-flow/)

### 3. Where does 17% come from?

Let \(B\) be the issue-date value of the bond **including** the early repayment adjustment, and \(P\) the value of the two downside claims together. Let \(A\) be the present value of the whole coupon stream per **€1 of semi-annual coupon**, including memory and early termination. Changing the coupon amount leaves the call and coupon tests unchanged, so the actual stream is worth \(85A\).

In a frictionless model with no issuer default, the semi-annual coupon \(C\) in euros that makes the note worth par satisfies

\[
1{,}000=B-P+CA
\quad\Longrightarrow\quad
C=\frac{(1{,}000-B)+P}{A}.
\]

The numerator is the coupon budget. Deferring repayment contributes \(1{,}000-B\). Selling the two puts contributes \(P\). The denominator matters just as much. An early call can cancel several coupons, so a high rate can be quite cheap to promise. We would price all three terms under the same risk-neutral model.

**Does that calculation actually give €85 per half-year?** We don’t know yet. We’d need issue-date option prices, dividends, a model of how the three shares move together, and assumptions about funding, credit and costs. The distributor’s maturity summary conflicts with its detailed coupon scenarios, so I’m using the latter provisionally until we can verify the issuer’s Final Terms.

The first comparison I’d make is to leave every other clause untouched and give the investor a genuine 30% cushion, so only the first put remains. **How many of the 17 percentage points would disappear if we removed just the €300 digital?** We can derive that difference in terms of \(A\) and the digital’s price before choosing a model.
