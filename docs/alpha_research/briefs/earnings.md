# Cluster brief: earnings calendar and estimates

*For the ideation agent covering **earnings releases**: the Benzinga calendar (dates, times, consensus and actual EPS and revenue) and SEC 8-K item 2.02 release times. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/earnings.md` with ID prefix `EA`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| EA | Earnings releases: surprises, timing, before and after the release | `docs/alpha_research/ideas/earnings.md` | `EA` |

## What this data is good for

The earnings release is the main scheduled information event in a stock's year. It happens four times a year at a time known to the minute. This data tells you:

- **when** it happens: date, before or after the market, exact 8-K time;
- **how the numbers compared with expectations:** EPS and revenue against consensus and against the year before;
- **who is covered:** whether a consensus exists at all.

Expect three families of ideas:

- **after the release:** drift, under- and over-reaction, over days to three months;
- **before the release:** the run-up, the announcement premium, positioning, over days to weeks, using expected dates built from past releases;
- **in calendar time:** the earnings season, peers that report first, information staleness between releases.

The data is sparse in time: each stock has four events a year, bunched into a few weeks each quarter. Say how a score behaves between events: how long it is held, how it decays, and what it is when there is no recent event.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Which surprise matters**
- EPS against revenue surprise; consensus surprise against a statistical surprise (XBRL `eps_sue`). How should the surprise be scaled: by price, by the firm's past surprise volatility, by the spread of past surprises across firms?
- Where both surprises agree, and where they disagree: a revenue beat with an EPS miss, or the reverse.
- Is a beat backed by revenue and margins, or by tax, share count or one-off items? The statement data on the fundamentals card can tell.
- From 2020 we know whether the consensus is on GAAP or adjusted EPS. Does the gap between the two predict anything?

**Expectations and how firms manage them**
- Firms that beat almost every quarter: what happens when they miss, or beat by less than usual?
- Streaks and their breaks; small beats of a cent or two; firms whose consensus is persistently too low or too high.
- Year-ago values (`previous_*`) against actuals: growth as the market sees it at the release.
- Firms with no consensus at all, or with EPS but no revenue consensus: neglected stocks. Do they react more slowly?

**Reaction against news**
- Does the price move by less than the surprise implies, so that the stock drifts? Is there a residual reaction the numbers don't explain? Does the same reaction mean something different after a big or a small surprise?
- Overnight against next-day reaction; abnormal volume at the release as a measure of attention or disagreement.
- What happens when a surprise lands on a day with many other releases, or on a Friday after the close?

**Timing**
- Reporting earlier or later than the same quarter last year. Late reporting has been linked to bad news. Build the expected date from past releases only.
- Before or after the market; changes in that habit.
- The gap between the release and the 10-Q. What does a long gap, or a 10-Q filed with the release, signal?
- 8-K item 2.02 filings that are not regular releases (pre-announcements): early 2.02s, 2.02 together with 7.01 (often guidance). Late-filing notices (NT 10-Q, NT 10-K).

**Before the release**
- The announcement premium: do stocks earn more in the days before an expected release? Is it stronger for stocks with more attention, more uncertainty, or larger past reactions?
- The run-up and its reversal: pre-release drift that the release confirms or undoes.
- Peers that already reported this quarter: does their average surprise predict this firm's? Use same-industry peers or peers built from earnings co-movement, built point in time.

**Calendar and season**
- The earnings season as a market state: the share of firms that have reported, the average surprise so far, the spread of surprises. These are conditioners for many signals.
- Time since the last release: information staleness as a conditioner of reversal and momentum.

## Pitfalls specific to this data

- **Release timing.** Scores are computed at 15:30 and filled at the close ([decision 1](../decisions.md)). Use `known_best`, or the 8-K's `known`. A release after 15:30 counts from the next session; most after-close releases on day *t* are usable only at *t*+1. Before 2015 Benzinga's times are often missing or wrong. For a pre-open release on day *t*, the overnight return into *t*'s open and the move to 15:30 are usable; the close of *t* is not.
- **Smaller half before 2015.** Until the Benzinga table is rebuilt, its 8-K match is missing for most releases by ranks 1,001-2,000. Take the date from the SEC filing index for those.
- **Consensus is a single stored value, not a history, and not point in time ([decision 2](../decisions.md)).** There are no revisions, no analyst counts, no dispersion. Pre-2015 records were often edited years later, and late-edited records disagree with SEC first-reported EPS far more often. Don't build ideas that need the consensus as it stood before the release. Every consensus-based alpha will also be tested on records edited within 30 days of the release and on 2019-2023 alone, and paired with a consensus-free surprise (`eps_sue`, `revenue_sue`, the announcement reaction). Don't filter on `updated_after_days`.
- **Split-adjusted EPS.** `*_raw` values are not whole cents where a later split was undone; one- or two-cent beat ideas should use records with `split_after` = 1 or compare on the same basis (see the card).
- **No point-in-time calendar.** `date_status` and the scheduled future dates are as of the download. Expected dates must come from past releases only.
- **Splits.** Use the `*_eps_raw` columns whenever EPS is compared with a price or across time.
- **2012 is partial.** Records cover about 55-66% of member-quarters, consensus about a third. Dense from 2013.
- **Mapping.** 2-6% of records are unmapped, and Benzinga's ticker is the company's latest one. Use `security_id` as given.
- **Bunching.** Releases cluster in a few weeks each quarter, so an event-only score holds few names in between. Say what the score is off-event.
- **Licence.** Never quote Benzinga record text, including `notes`.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map, not a target.

- **Strongest: earnings timing combined with other data.**
  - reversal gated by a pending event (1.64);
  - spillovers from competitors' news (1.17);
  - the part of the reaction the numbers don't explain (0.95);
  - the cash-flow surprise when the 10-Q comes after the release (0.92);
  - drift after unprompted downgrades (0.87);
  - routine insider sellers who stop before the release (0.82).
- **Pure earnings ideas were moderate, about 0.55-0.75:**
  - which part of the reaction carries the drift (0.73, intraday data);
  - surprise on busy days (0.72);
  - surprise near the 52-week high (0.63);
  - consensus surprise alone (0.61);
  - surprise streaks (0.60);
  - nowcasting the surprise from linked firms that already reported (0.55).
- **Weak:**
  - not reported by the usual date (0.28);
  - the announcement premium on predicted dates (0.17);
  - revenue and EPS surprise agreeing (0.13);
  - past winners around earnings (0.09).
- **Negative:** upbeat release tone (−0.28), employee selling when the window reopens (−0.53).

The old tests covered only the top 1,000 and 2012-2019. Earnings drift is usually reported to be stronger in smaller, less covered stocks, so the smaller half of the new universe may change the picture.

### The 29 old ideas that used earnings calendar & estimates data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_rev_pending_mask` | Reversal x pending event | Peer & link graphs, SEC filings & text, Insider trades | 1d | 1.64 | 1.48 | 6 |
| `rx_event_comp_news` | Earnings-announcement spillovers | Peer & link graphs, News, Analyst actions | 1-3m | 1.17 | 1.17 | 1 |
| `dx_ea_resid_reaction` | the reaction the numbers do not explain | Daily prices & volume | 1m | 0.95 | 0.66 | 6 |
| `dx_cfo_surprise_late10q` | the cash-flow statement arrives later + Drift x concurrent 10-Q | Financial statements | 2m | 0.92 | 0.45 | 6 |
| `dx_analyst_down_drift` | unprompted downgrades | Analyst actions, Daily prices & volume | 2w | 0.87 | 0.78 | 6 |
| `dx_insider_silence_thru_ea` | the routine seller who stops + Insider silence x earnings | Insider trades | 2m | 0.82 | 0.75 | 6 |
| `dx_ea_reaction_split` | which part of the reaction carries the drift | Intraday bars & trades | 2w | 0.73 | 0.40 | 6 |
| `dx_ea_return_busy` | consensus surprise from the announcement + Drift x attention | SEC filings & text, Daily prices & volume | 1-3m | 0.72 | 0.69 | 6 |
| `rx_event_ea_own13f_pre` | Earnings-announcement spillovers | Peer & link graphs, Institutional ownership | 1-10d | 0.67 | 0.67 | 1 |
| `dx_ea_surprise_high` | consensus surprise from the announcement + Surprise x 52-week high | Daily prices & volume | 1m | 0.63 | 0.40 | 6 |
| `dx_ea_surprise_opacity` | consensus surprise from the announcement + Surprise x reporting opacity | Financial statements | 1m | 0.62 | 0.35 | 6 |
| `rx_event_eanews_tnic3_42` | Earnings-announcement spillovers | Peer & link graphs, Daily prices & volume | 1-4w | 0.62 | 0.62 | 1 |
| `dx_ea_concurrent_filing` | drift when the 10-K or 10-Q lands with the release | SEC filings & text | 1m | 0.61 | 0.31 | 6 |
| `dx_ea_cons_surprise` | consensus surprise from the announcement |  | 1m | 0.61 | 0.32 | 6 |
| `dx_ea_streak` | streaks of same-sign surprises |  | 1m | 0.60 | 0.49 | 6 |
| `dx_ea_nowcast_links` | predicting the surprise from linked firms that already reported | Peer & link graphs | 1m | 0.55 | 0.24 | 6 |
| `dx_wiki_pre_earnings` | attention before the announcement | Alternative & government | 1-3m | 0.47 | 0.24 | 6 |
| `dx_insider_trait` | insiders with a record of trading before earnings | Insider trades | 1m | 0.41 | 0.21 | 6 |
| `dx_nongaap_gap` | recurring exclusions | Financial statements | 3m | 0.40 | 0.18 | 6 |
| `dx_ea_overdue` | not reported by the usual date |  | 2w | 0.28 | −0.01 | 6 |
| `rx_event_eps_tnic3k25_42` | Earnings-announcement spillovers | Peer & link graphs | 1-4w | 0.23 | 0.23 | 1 |
| `dx_short_pre_ea` | abnormal shorting before earnings (crossover) | Short selling, Intraday bars & trades | 1-4w | 0.19 | 0.00 | 6 |
| `dx_ea_premium_pred` | announcement premium on predicted dates |  | 1w | 0.17 | 0.10 | 6 |
| `dx_ea_seasonality` | surprised by the unsurprising | Financial statements | 2w | 0.17 | 0.03 | 6 |
| `dx_ea_rev_eps_concord` | is the beat backed by revenue? |  | 1m | 0.13 | −0.06 | 6 |
| `dx_ea_winner_runup` | past winners around earnings | Daily prices & volume | 1w | 0.09 | 0.09 | 6 |
| `dx_penny_beat_quality` | small beats made with low-quality earnings | Financial statements | 6m | −0.02 | −0.09 | 6 |
| `dx_abtone_pr` | abnormally upbeat earnings releases | SEC filings & text | 1-3m | −0.28 | −0.36 | 6 |
| `dx_comp_window_selling` | employee selling when the window reopens (crossover) | Financial statements | 1w | −0.53 | −0.82 | 6 |
