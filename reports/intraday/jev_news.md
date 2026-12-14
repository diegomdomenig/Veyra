# Jev news alphas: trading LLM-scored Benzinga articles

**Date:** 2026-12-13. **Window:** in-sample 2012-2019 only. The 2020-21 pseudo-holdout and the 2022+ holdout were not touched.

**What was done:**
- Every Benzinga article on a universe company from 2012 to 2021 was scored once by TypeSafe Jev 1.14 (OpenRouter), using the anonymised headline, teaser and body.
- That is 685,152 article-company units; 517,760 of them fall in 2012-2019. Total OpenRouter spend is $31.28 of the $50 key.
- Each unit has:
  - direction (up / down / unclear, against the market over the next trading day), with probabilities and a confidence;
  - sentiment;
  - surprise (0-4);
  - materiality (0-3);
  - category;
  - novelty.
- The minute-level backtester (`veyra.research.intraday.minute_events`) prices trades from 1-minute bars:
  - entry is a W-minute VWAP that starts D minutes after publication;
  - exit is a 3-minute VWAP H minutes later;
  - the trade is hedged with SPY;
  - costs follow the `CostModel` (spread at entry and exit, square-root impact at $25k, fees, and SPY hedge cost).

**Code and data:**
- Scoring: `src/veyra/news/jev.py`. Masks: `jev_aliases.py`. Backtester: `src/veyra/research/intraday/minute_events.py`, with tests in `tests/test_minute_events.py`.
- Trade logs and tables are in `data/research/intraday/jev_news/`: `sweep.parquet`, `open_sweep.parquet` and `trades_*.parquet`.
- Scratch scripts: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\jev\` (`sweep.py`, `diag.py`, `diag2.py`, `diag3.py`).
- No headline or article text is quoted anywhere in this report.

**Signal:** side = sign(P(up) − P(down)) where max(P(up), P(down)) ≥ 0.5, otherwise no trade. "conf" is Jev's own confidence in the direction answer.

## Results first

| # | candidate | trades/day | gross bp (t) | cost bp | net bp | gross by year 2012→2019 |
|---|---|---|---|---|---|---|
| J-A | **Overnight articles, traded at the open.** Published between the previous 16:00 and 09:30, conf ≥ 0.8, not earnings. Enter with a 3-min VWAP from 09:35 and exit about 15:35. One trade per name-day. | 13.1 | **11.9 (7.8)** | 12.5 | −0.7 | n/a; see J-B for yearly |
| J-B | **J-A, only when Jev agrees with an overnight gap above 2σ** (σ = trailing 63-day, point in time) | 2.1 | **25.9 (4.6)** | 12.9 | **+13.0** | 35, 17, 18, 44, 31, 34, 38, **−10** |
| J-B' | same, gap above 3σ | 1.3 | 39.7 (5.0) | 13.1 | +26.6 | |
| J-C | **Intraday articles, your design.** Enter with a 3-min VWAP 1 minute after publication and hold 60 minutes. conf ≥ 0.8; earnings, price commentary, clinical and macro dropped. One trade per name-day. | 4.5 | **9.1 (6.7)** | 9.7 | −0.6 | 11.8, 8.1, 10.2, 7.5, 6.9, 16.0, 6.8, 4.9 |
| J-C' | J-C with a 30-minute hold | 4.7 | 7.5 (6.6) | 9.7 | −2.2 | |

Gross is positive in every year for J-C (8/8). J-B is positive in 7/8 years, and **2019 is negative** for J-B and J-A.

**How to read it:**
1. **Jev's direction call carries real information at minute horizons.** Every cut in the sweep has gross t-statistics of 4-7. Gross rises with Jev's confidence:

   | threshold | gross bp at 1-min delay, 30-min hold |
   |---|---|
   | all | 2.3 |
   | p ≥ 0.7 | 3.5 |
   | p ≥ 0.8 | 4.5 |
   | conf ≥ 0.8 | 5.9 |

   It also rises with holding time, out to the close. Nothing has been fitted, apart from the category exclusions listed under the risks.
2. **Your original design, held 30 minutes, is about 3-6 bp gross against about 9.5 bp of cost.** Holding 60 minutes and dropping the weak categories lifts it to 9 bp. It is a real, steady edge, positive in 8/8 years, but it does not yet pay the spread. The levers below are aimed at that gap.
3. **Most of the value is in articles published outside market hours.**
   - 76% of scored articles arrive between the close and the open, about 72 a day against about 32 during the session.
   - Trading them at 09:35 and holding to the afternoon gives twice the gross per trade of intraday articles at the same confidence.
4. **The best version combines Jev with the price.** When Jev's direction agrees with a large overnight gap (J-B), the gap keeps going through the day: 26 bp gross, 13 bp net. When Jev disagrees with a large gap there is no edge (t 0.7).
   - This is the "follow novel-news gaps" idea from the news family (candidate C: 16.8 bp gross).
   - Jev adds a direction filter that raises it to 26 bp, though the overlap between the two has not been measured yet.
5. **Earnings articles should be left out.**
   - At the open, conf ≥ 0.8 earnings articles make −1 bp over 30 minutes and +7.6 bp to the afternoon, against +15.5 bp for non-earnings articles.
   - Intraday, earnings articles lose 6.5 bp.
   - The opening auction already prices the earnings news. The news family's earnings open book (21.9 bp) is the better way to trade earnings.
6. **Most of the edge is on the short side, as with analyst downgrades.**
   - Shorts: 23.5 bp gross at the open (J-A, before dedup) and 11.0 bp intraday.
   - Longs: 3.6 bp and 5.5 bp.
   - Analyst actions and guidance carry most of it: in J-B they are 31 bp each and make up 85% of trades.

## The sweep (intraday articles, all categories; base 271k events with p ≥ 0.5, of which 65k fall inside a tradable session window)

Gross bp (t), 3-minute VWAP entry:

| cut | d1 h15 | d1 h30 | d1 h60 | d2 h30 | d5 h30 | d10 h30 | trades/day (h30) |
|---|---|---|---|---|---|---|---|
| all, p ≥ 0.5 | | 2.3 (4.7) | | | | | 32.4 |
| p ≥ 0.6 | | 2.7 (5.6) | | | | | 26.9 |
| p ≥ 0.8 | 3.0 (4.7) | 4.5 (5.0) | 5.5 (4.7) | 4.7 (5.3) | 3.9 (4.7) | 2.9 (3.5) | 12.2 |
| conf ≥ 0.8 | 4.5 (4.8) | 5.9 (4.9) | 7.4 (4.4) | 6.0 (4.8) | 4.6 (3.9) | 3.8 (3.3) | 6.5 |
| p ≥ 0.6, not price commentary | 2.0 (5.8) | 3.0 (6.4) | 3.8 (6.2) | 3.1 (6.6) | 2.8 (6.0) | 2.2 (5.3) | 23.1 |
| \|surprise − 2\| ≥ 1 | 3.6 (3.3) | 5.2 (3.5) | 6.4 (3.6) | 5.2 (3.5) | 4.0 (2.6) | 3.5 (2.4) | 4.5 |

- **Delay:** the edge decays slowly. Going from 1 to 10 minutes costs about a third of it, so a slower live pipeline would keep most of it.
- **Entry window:** a 5-minute VWAP entry performs about the same as a 3-minute one.
- **Cost:** about 9-10 bp in every cell: spread about 4.5, impact, fees, and about 1 bp of SPY hedge.

By category (conf ≥ 0.8, d1 h60, gross bp, t):

| category | gross bp (t) |
|---|---|
| analyst | 8.0 (5.3) |
| capital | 15.5 (3.6) |
| product | 18.8 (2.4) |
| deal | 10.1 (2.2) |
| guidance | 12.6 (1.5) |
| legal | 6.4 (1.5) |
| price commentary | 2.1 |
| clinical | 0.1 |
| earnings | −6.5 |

Intraday articles by entry hour (gross bp, t):

| hour after the open | gross bp (t) |
|---|---|
| first | 9.4 (3.6) |
| second | 2.5 |
| later | 7.9-10.5 |

## Overnight articles traded at the open

187,528 articles published between the prior session's 16:00 and 09:30 had a direction call. The table shows gross bp (t) with a 3-minute VWAP entry, before dedup. Exit "h360" means 6 hours later (about 15:35).

| cut | 09:31, 30 min | 09:31, 60 min | 09:31, h360 | 09:35, 30 min | 09:35, 60 min | 09:35, h360 | 10:00, 30 min | 10:00, 60 min |
|---|---|---|---|---|---|---|---|---|
| all (72/day) | 3.9 (5.7) | 4.0 (5.0) | 7.5 (6.7) | 4.2 (6.9) | 4.7 (6.3) | 7.9 (7.7) | 0.1 | 1.1 |
| conf ≥ 0.8 (24.5/day) | 4.6 | 5.5 | 11.1 (5.7) | 5.9 | 7.2 | 12.7 (7.1) | 0.9 | 2.0 |
| conf ≥ 0.8, not earnings (15.8/day) | 7.9 (5.9) | 9.1 (5.4) | 15.5 (6.7) | 7.9 (6.5) | 9.4 (6.1) | **15.5 (7.1)** | 1.3 | 2.4 |
| conf ≥ 0.8, earnings (8.8/day) | −1.2 | −1.2 | 3.4 | 2.4 | 3.4 | 7.6 | 0.2 | 1.3 |

- **First 30 minutes:** the move is made in the opening half hour, which is gone by 10:00.
- **Rest of the day:** a separate drift then runs to the afternoon.
- **Cost:** about 12.5 bp at the open, against 9 bp at 10:00, because spreads are wider in the first half hour.

**Dedup:** several articles often name the same company on the same morning. Trading one position per name-day (the J-A row) brings 15.5 bp down to 11.9 bp gross, and t from 7.1 to 7.8. The duplicates were inflating the per-trade gross, but they were not the source of the edge.

## Why the intraday version is small: Benzinga is late

This table shows how much of the move happens before publication. It covers intraday articles with conf ≥ 0.8, one per name-day, about 12k articles. Returns are side-signed and SPY-hedged, from 1-minute VWAPs in windows around the Benzinga `published` time (`scratchpad/jev/timing.py`).

| window vs publication | all: bp (t) | not earnings / price commentary: bp (t) |
|---|---|---|
| −60 to −30 min | 6.9 (6.6) | 5.7 (4.8) |
| −30 to −5 min | 18.0 (16.4) | 15.0 (12.9) |
| −5 to 0 min | 22.3 (28.5) | 19.0 (23.3) |
| 0 to +1 min (before any entry) | 0.8 | 0.8 |
| +1 to +5 min | 1.8 (3.6) | 1.5 |
| +5 to +30 min | 5.1 (5.2) | 6.3 (6.2) |
| +30 to +60 min | 1.7 | 1.9 |
| +60 to +120 min | 3.0 | 3.8 |

**Most of the move comes before publication.** About 47 bp of the move in Jev's direction happens in the hour **before** the Benzinga timestamp; from entry onward, about 10 bp is left.
- Jev reads the direction correctly. Its call agrees with the move that already happened, at t of about 28.
- But Benzinga usually writes up news that has already reached the market through a press-release wire, an 8-K, or an analyst note sent to clients.
- Price commentary articles are 109 bp "ahead". They describe a move rather than cause it.
- Even fundamental articles are about 40 bp ahead.
- Earnings are the exception: small before publication, and little after.

**So the lever is the source, not the model.** Score the primary document (press-release wires, EDGAR 8-K filings with their acceptance timestamps, or a faster Benzinga feed) at its own release time. The other option is to use Jev the way J-B does: as confirmation that a move is news-driven and will continue.

## Do 8-K filings lead Benzinga? (2026-12-13)

I matched every Jev-scored article to the same company's 8-K and 8-K/A filings, using the EDGAR acceptance times in `data/clean/sec/filings.parquet`: 199k filings, 2011-2020. Scripts: `scratchpad/jev/eightk.py` and `eightk_timing.py`. Output: `data/research/intraday/jev_news/eightk_vs_bz.parquet`.

Share of conf ≥ 0.8 articles with an 8-K from the same company in each window:

| articles | 8-K ≤ 15 min before | 15-60 min before | 1-6 h before | within 60 min **after** |
|---|---|---|---|---|
| all conf ≥ 0.8 (171k) | 5.7% | 2.7% | 3.0% | 13.0% |
| earnings | 14.9% | 7.9% | 4.2% | **39.6%** |
| guidance | 17.4% | 7.9% | 8.2% | 32.8% |
| management | 9.1% | 2.1% | 1.9% | 19.0% |
| analyst (46k, the largest category) | 0.1% | 0.3% | 1.5% | 0.4% |
| published 09:35-15:45 (52k) | 1.0% | 0.5% | 4.4% | 1.5% |

**8-Ks are not a general fix:**
- Earnings and guidance come out on the press-release wire first. Benzinga writes them up within minutes, and the 8-K usually comes **after** the article.
- Analyst actions, the largest category, have no filing at all.
- During market hours, only 1.5% of articles have an 8-K in the hour before.
- When an 8-K does come first, the median lead is 17 minutes for earnings (item 2.02), and 25-30% lead by 5 minutes or less.

**Where an 8-K is the source, the move comes after it:**
- 9.5 8-Ks a day are accepted 09:35-15:00 on universe names.
- 520 of them (2012-2019) have a conf ≥ 0.8 article within 2 hours, whose Jev direction stands in for scoring the filing itself.
- The move before acceptance is small: about 10 bp in the hour before, against about 47 bp before Benzinga articles.
- Trading from 1 to 60 minutes after acceptance makes 18.1 bp gross (t 1.9, n = 392) against 7.7 bp of cost.
- This is promising but thin. The direction comes from a later article, so the real test is scoring the 8-K text itself.

**Other sources:** Massive's news feed carries GlobeNewswire, a primary press-release wire, but only from about 2021, so it can't be backtested on 2012-2019. Benzinga's feed is its own editorial only; it contains no wire releases.

## Intraday 8-Ks scored directly by Jev (2026-12-13)

**What was run:**
- All 24,728 (filing, security) pairs of 8-Ks accepted 09:30-15:30 on universe names, 2012-2021. That is 24,160 filings, fetched from EDGAR by `veyra.sec.eightk`.
- Each was scored by Jev on anonymised text: item text plus the start of EX-99.1, boilerplate and contact details removed, at most 4,000 characters.
- Cost: $1.66. Cache: `data/research/news_jev/v1/8k/anon`. Backtest: `scratchpad/jev/eightk_bt.py`; trade logs in `data/research/intraday/jev_8k/`.
- Evaluation covers 2012-2019 only: 21,453 name-days.

**Jev reads 8-Ks correctly.**
- It gives a direction on only 15% of filings (85% "unclear").
- Where it does, the call matches the event day's abnormal return: correlation 0.20, "up" +144 bp, "down" −188 bp.
- The next day is about 0 (correlation 0.03).

**But nothing is left to trade after acceptance:**

| cut (1-min delay, 3-min VWAP, 60-min hold) | trades | gross bp (t) | net bp |
|---|---|---|---|
| all with a direction | 1,971 | 1.6 (0.7) | −8.5 |
| same-day event | 1,431 | 4.0 (1.3) | −5.8 |
| same-day, not earnings | 491 | 7.4 (1.5) | −2.7 |
| same-day, conf ≥ 0.8 | 56 | −56.7 (−2.4) | −68.0 |

Around acceptance the price barely moves in Jev's direction: 6.8 bp in the hour before and about 0 in every window after. The event-day move happens **before** the intraday filing. Intraday 8-Ks mostly re-file a press release that went out on the wire earlier, often before the open.

The earlier proxy (18 bp after acceptance, n=392) signed trades by the direction of a later Benzinga article, which already reflects the price reaction. Scoring the filing itself does not reproduce it.

**Conclusion:** intraday 8-Ks are not a timely source. Where an 8-K carries news first, it is mostly filed overnight. That version, traded at the opening auction, is being tested in batch 3 (`r2_edgar`).

## Levers (to close the cost gap)

1. **Trade only the agreed gap (J-B / J-B').** This is already net-positive in-sample. Checking it on the 2020-21 pseudo-holdout is the first thing to decide.
2. **Hold longer.**
   - Gross keeps rising out to the afternoon (J-A: 30 min 7.9, 60 min 9.4, about 15:35 15.5).
   - The next-day horizon has not been tested at minute level. The pilot found a 1-day correlation of about 0, so the drift probably ends by the close.
   - Exiting at the closing auction would save about 2 bp of spread.
3. **Enter later at the open.** The 09:35 open spread (about 6 bp) is the largest cost item. A 10:00 entry halves the half-spread, but gives up the first-30-minute move. The 10:00-to-close leg has not been tested yet (only 30 and 60 minutes have).
4. **Shorts and analyst/guidance articles only.** Shorts carry about 85% of the gross. This needs locate and borrow checks, and is the same pattern as post-downgrade drift.
5. **Use Jev as a feature, not a rule.** Combine conf, materiality, surprise and the gap z in one score and trade the top tail. This was not fitted tonight, to avoid adding trials.
6. **Real spreads from the quote study.** Spreads around news may be wider than the model assumes; the news family found 2× on earnings mornings. Quote sampling around Jev events is the check.

## Risks and caveats

- **2019 is negative for the open variants** (J-B −10 bp, J-A about 1 bp gross over 2019 at 15:35). Intraday J-C is weaker in 2019 (4.9 bp) but still positive. The 2020-21 pseudo-holdout will show whether this is noise or decay. The news, liq and leadlag families' candidates decay in 2018-19 as well.
- **Selection:**
  - The J-C category exclusions were chosen after seeing the category table, and J-B's 2σ gap threshold and the earnings exclusion were chosen after seeing the J-A diagnostics. Discount them.
  - The sweep has 14 specs × 15 cuts, plus the open variant (8 specs × 5 cuts).
  - The broad findings do not depend on any choice: conf rising monotonically, delay decaying slowly, earnings being priced at the open.
- **Timestamps:** Benzinga `published` times are trusted at the minute level, but that cannot be verified. The edge survives a 10-minute delay (about 2/3 of the gross remains), so the timing risk is limited.
- **Anonymisation is imperfect.** A Sonnet audit re-identified 28% of masked articles. But the named-vs-anonymised pilot agreed 93% (s_dir correlation 0.973) and named was no better, so the gain from knowing the company looks small.
- **Model knowledge:** Jev 1.14 was trained on data that includes 2012-2019. Its calls could reflect remembered outcomes, not just the text. The anonymisation and the leak test above reduce this, but only the 2022+ holdout fully rules it out.
- **Capacity:** at $25k, 6-10% of trades are capped by participation (more for intraday than at the open). These are mid- and small-cap names on news days.

## Suggested next steps

- Measure J-B's overlap with news-family candidate C and with the earnings open book.
- Test a 10:00-to-close exit, an exit at the closing auction, and the next day's open.
- Fit a small score across the Jev fields: walk-forward, trained on 2012-2015 and tested on 2016-2019.
- Put J-B and J-C on the pseudo-holdout shortlist (see `reports/intraday/summary.md`).
