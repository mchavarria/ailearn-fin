# Unverified candidates

Resources considered during research (2026-11-18) that did not pass the verification standard in brief §5.1, or that were dropped for a stated reason. None of them is used in the plan. Listed by research area.

## Books

- Clenow, *Following the Trend* 2nd ed. (Wiley 2023) — product page seen, but no TOC seen for this edition. BK-03 stays Partially verified and is futures-focused.
- Clenow, *Stocks on the Move* (BK-04) — no TOC seen; self-published; the author's site followingthetrend.com is suspended; the blurb makes outperformance claims. Not for lesson use.
- Clenow, *Trading Evolved* (2019, Python-based) — named only in the Wiley bio; not checked this run.
- evidencebasedta.com (Aronson's companion site) — currently serves casino content (fetched 2026-11-18). Never link it.
- Carver, *The Art and Science of Trading* (2026) and *Advanced Futures Trading Strategies* (2023) — seen in publisher lists only; no TOC checked.
- Carver, *Leveraged Trading* new edition — a "New 2027" label appeared only in a search-result snippet, not on the fetched page. Unverified.
- Kaufman BK-08 and Aronson BK-06 section-level TOCs — O'Reilly and Wiley Online Library returned 403, so only chapter-level contents were seen. Page ranges are unknown, so neither is used for core ≤45-min reads.
- *Thinking, Fast and Slow* library lending (Open Library) — the record was seen, but loan availability was not verified.
- *Think Stats* 3e print price and publisher listing — bookshop.org was blocked (403). O'Reilly is confirmed only by the preface acknowledgement.
- *Introduction to Modern Statistics* 2e (OpenIntro, 2024) — seen in search results only; not fetched.
- Illegal or unauthorised PDF copies surfaced in search (Tharp on archive.org/github.io/IP hosts; *Market Wizards* on valueplays.net; PDA on lkhibra.ma; welib; bookreadfree) — excluded as not legal routes.
- Chan *Quantitative Trading* 1st ed. (2008/09) — superseded by BK-05; not catalogued.

## Papers

- SSRN abstract pages (IDs 219228, 529063, 3423101, 2460551, 2326253, 2156623, 2993026, 377260): SSRN returned HTTP 403 (Cloudflare) to the tool, so these URLs were not verified in this run. Use the author, NBER or RePEc URLs in the table instead.
- Bernard & Thomas 1989 (PA-11) full text: JSTOR blocked the tool, so neither the abstract nor the content was seen. Keep it Partially verified and use PA-13 instead.
- Bernard & Thomas 1990 (PA-12) Deep Blue PDF: image-only, so the text could not be extracted. Content was not verified.
- Free full text of Jegadeesh & Titman 1993 (PA-06): only JSTOR-derived copies on third-party or course sites (no extractable text; licensing unclear). Do not link them. The route is a library.
- Free copy of Kahneman & Tversky 1979 (PA-21) hosted on an MIT course page: the URL loads, but text was not extractable and licensing is unclear. Do not link it.
- Free copies of Lo 2002 (PA-19) on CiteSeerX (Wayback snapshot only) and a student-organisation site: licensing unclear. Do not link them.
- Full-text PDFs of Chague, De-Losso & Giovannetti (PA-03): the FGV repository is bot-protected and the FEA-USP PDF was empty to the tool. Only the abstract was verified.
- Barber, Lee, Liu & Odean 2009, "Just how much do individual investors lose by trading?" (RFS): seen only as a citation in PA-02 (aggregate losses above 2% of Taiwan's GDP). The paper itself was not fetched.
- Brock, Lakonishok & LeBaron 1992 (technical rules): cited in PA-18 but not fetched.
- Lehmann (PA-10) and Jegadeesh 1990 (PA-09) author affiliations: not seen on the fetched pages. Jegadeesh's UCLA affiliation comes from a search-result snippet only.

## Official & regulatory

- Cboe US equities holiday page (https://www.cboe.com/about/hours/us-equities/) — HTTP 404 on 2026-11-18. I used Nasdaq (OF-10, OF-12) as the independent 2026 cross-check instead.
- Nasdaq 2027 holiday calendar — not published on the Nasdaq pages fetched on 2026-11-18. The 2027 dates rely on NYSE/ICE (OF-09, OF-11).
- EUR-Lex Regulation (EU) 2025/2075 (CSDR T+1 amendment) PDF — the download returned an empty response. I used ESMA's press release (OF-22).
- Investor.gov "Short Sale" glossary page — no content extracted. I used FINRA OF-04 for short selling via margin.
- A Tier 1 source for the per-state church-tax rates (8 %/9 %) — not fetched. OF-29 (Tier 3) is Partially verified.

## Platforms

- Schwab thinkorswim paperMoney (international.schwab.com) — official pages returned HTTP 403 or an authorization error. A third-party source (yourtaxbase.com, Oct 2026) lists Germany among 51 countries accepted for online Schwab International applications. Search snippets suggest paperMoney needs a Schwab client login. Schwab is not EU-regulated. Not verified per §5.1.
- Webull EU paper capital/reset settings — not documented on the pages fetched. Paper KYC requirement not documented.
- Trade Republic FX cost for Direktpreis orders on NYSE/Nasdaq — the TR support pages (Direktpreis, Devisenkonvertierung) redirected to the generic support page, so not verified.
- Trade Republic current German price list (02/2026 and 07/2026 versions) — the current DE PDF returned HTTP 403. The v11.2025 list was used and is cross-checked by the July 2026 press release.
- Scalable Capital FX handling or quote currency for US stocks on EIX/gettex — not stated on the pages read.
- IBKR TWS API "Paper Trading" limitations page — returned 404/403. The funding statement survives only in a search snippet.
- IBKR FAQ "How can I open a free trial account?" (faq?id=35803518) — the page renders only via JavaScript; content not seen.
- IBKR FX minimum per order and the "0.03% FX" banner claim — not reconciled with the 0.08–0.20 bps schedule.
- Alpaca regulatory fines (2024, 2026) mentioned by PF-05 — not checked against FINRA BrokerCheck.
- QuantConnect official pricing page (live-node price) — not fetched. Prices come only from the Tier 3 PF-28.
- comdirect and flatex live fees — not researched in this run. Three brokers were already covered.
- German PFOF ban effective 1 July 2026 — seen only in PF-37 (journalism, citing a BMF 2024 press release). Needs a Tier 1 source from OfficialResearch.

## Data & tools

- Stooq CSV endpoint (`https://stooq.com/q/d/l/?s=<ticker>.us&i=d`):
  - On 2026-11-18 it returned a JavaScript browser-verification / proof-of-work page, not CSV, on both .com and .pl.
  - A community report (TL-07) says an API key has been required since March 2026.
  - It cannot be relied on as the keyless fallback in PLAN Step 3.
- Tiingo pricing page (https://www.tiingo.com/about/pricing and /pricing) is rendered client-side and showed no content to the fetcher. Limits were instead verified from Tiingo's official `llms-full.txt` (TL-08).
- WRDS "Adjusted Prices for Stock Splits and Dividends" support article — it redirected to a WRDS login wall, so the content could not be seen.
- CRSP "Calculations & Index Methodologies" PDF (crsp.org) — the fetch returned empty text, so no section could be verified.
- Brown et al. (1992) on the OUP site (academic.oup.com) — HTTP 403 (Cloudflare). Only the UMD-hosted copy was read.
- backtrader as a teaching tool — it exists, but there has been no release or commit since 2023-04-19 (F-TL-15). Not recommended for new learners.
- VectorBT PRO — a paid membership with private docs; contents not verifiable without paying. Not needed for this curriculum.

## Courses & media

- Better System Trader 026 "Trading Rules and Overfitting: Robert Carver" (2015-09-27, YouTube zfQso4-4alg) — page and content seen, but duration not fetched. Not catalogued because the Ch6 AV slot holds AV-04.
- López de Prado "The Deflated Sharpe Ratio" (YouTube jPI1oo_Ss5U, 2026-08-30, 8:01; listed on quantresearch.org) — metadata verified. Not catalogued because of the one-AV-per-chapter cap; it can replace AV-04 in Ch6 (fits L39).
- López de Prado "The False Discovery Rate in Finance" / "Why Are Most Published Investment Factors False?" (listed on quantresearch.org, 2026) — durations and dates not fetched.
- "How Overfit Is Your Backtest? Lopez de Prado on the Probability of Backtest Overfitting" (YouTube T-W0OzzoMKM, channel "Working Paper", 2026-06-04, 14:51) — channel is not linked from the author's site, so provenance is unverified.
- "Dangers of Backtest Overfitting – Marcos Lopez de Prado" (YouTube QxhxLwNbMMg, uploader "Alex Bernal", 2016-04-02, 20:41) — third-party re-upload; provenance and permission unverified.
- "The 7 Reasons Most Machine Learning Funds Fail" (QuantCon 2018, YouTube BRUlSm4gdQ4) — duration seen only in a search snippet; ML-focused and too long for this level.
- Top Traders Unplugged TTU90 "Why Diversification is Key ft. Robert Carver" (2015) — page not fetched.
- Top Traders Unplugged GM07 / Global Macro Ep 7 with Campbell Harvey (2020-08-19) — fetched, but its topics are macro, yield curve and crypto, off-topic for this curriculum.
- Chat With Traders 296 "Playing to Your Strengths w/ Dr. Brett Steenbarger" (2025-03-18; 01:06:43 per search snippet) — page not fetched. A newer alternative to AV-06.
- Flirting with Models seasons 7–8 episodes (e.g. S7E35 Maymin, S7E25 trend-following spreads) — fetched in the episode list, but they are institutional or futures-focused and do not fit a beginner equity swing curriculum.
- MIT 18.S096 Lecture 16 "Portfolio Management" notes — the PDF is a 2-page outline only, so it cannot serve as a reading. The video (1:28:37) exceeds the lesson budget.
- MIT 18.642 (Fall 2024), the newer version of 18.S096 — not checked in this run.
- MIT 18.S096 Lec 7 and Lec 9 videos both show a duration of 1:21:15 on YouTube. Each value was recorded as displayed; re-check before quoting.
- edX courses from accredited universities (finance, statistics, Python) — not researched in this run.
- Coursera Yale Financial Markets (CO-05) and HKUST Python and Statistics (CO-06) beyond Module 1 — paid. Kept as Partially verified, with CO-04 as the free route.
