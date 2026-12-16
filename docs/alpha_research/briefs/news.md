# Cluster brief: news

*For the ideation agent covering **news**: Benzinga articles, their channels and tickers, and Massive news. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/news.md` with ID prefix `NW`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| NW | News: Benzinga articles, channels and tickers; Massive news | `docs/alpha_research/ideas/news.md` | `NW` |

## What this data is good for

News tells you **when** something happened to a company, **how much** attention it got, **what kind** of event it was (through Benzinga's channels) and **who it was told alongside** (co-tagged tickers). This round has no language-model reads of the text, so the edge must come from structure:

- counts and timing;
- channel labels;
- the gap between news and the price move;
- co-mentions;
- simple, point-in-time text features you define yourself.

Expect mostly **fast ideas**, over days to a few weeks, around news events and news-free moves. Expect some **slow ideas**, over one to six months, from attention and coverage. The text itself (headline, teaser, body) can be read locally by code, but any rule applied to it must be fixed in advance and be point in time.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Moves with and without news**
- Do price moves on days with no article revert, while moves on news days continue? Does the answer change with:
  - the channel;
  - the time of day the article landed;
  - the number of articles;
  - whether the article named only this stock?
- Moves that arrive *before* the first article: does the market already know, and what happens next?
- News that the price ignored: an article lands but the stock barely moves. Continuation later, or nothing?

**Attention**
- Abnormal article counts against the stock's own history: what do spikes and droughts predict, by size half?
- Attention that fades: a stock that was in the news a lot and then goes quiet.
- Share of voice within an industry: which names take the attention, and do the neglected ones catch up?
- Is attention a return predictor or mainly a conditioner for reversal, momentum and earnings drift?

**Event types from channels**
- Which channels mark events whose drift persists and which mark noise? Think about:
  - m&a and rumors;
  - offerings and financing;
  - buybacks and dividends;
  - management changes;
  - contracts;
  - FDA and legal;
  - guidance;
  - short sellers and short ideas;
  - insider trades;
  - movers and trading ideas.
- Rumours that are later confirmed or never are; deal news for targets versus acquirers.
- Promotional or retail-oriented channels (penny stocks, small cap, trading ideas, long ideas): attention without information, and a likely reversal?

**Timing and the news cycle**
- Articles after the close or before the open versus during the session: does the overnight return absorb them fully?
- Friday-evening and weekend news, news on busy days (many other firms in the news), news on market-wide stress days: is it under-reacted to?
- Stale news: a repeat or follow-up of an event already known. How to spot it from structure (same channel, short gap, same tickers)?

**Co-mentions and spillovers**
- When a stock's news partners move, does it follow? Which pairings carry information: two-ticker stories, cross-industry pairs, customer-supplier-like pairs?
- Does news about a large firm spill over to the small firms it is written alongside?
- Build the graph point in time and say how; prebuilt edges exist in the Company links cluster.

**Text you can define without an LLM**
- Headline length, numbers in the headline, question marks, words like "exclusive" or "update" as flags. These must be fixed rules, written before any data is seen.
- Body length and headline-only items: is a brief with no story less informative?
- Fixed word lists for negation, uncertainty or legal terms. If you use a published dictionary, say which version and note any look-ahead in it.

**Massive news (2021-04 to 2023 only)**
- Press-release share (GlobeNewswire) versus editorial coverage: do firms that put out many releases differ?
- Coverage breadth: the number of distinct publishers writing on a stock.
- Mark all of these *short history*.

## Pitfalls specific to this data

- **No LLM scores.** The Jev reads cover only the old top-1,000 and stop in 2021. Don't build on them; list LLM ideas under "Open questions and data we lack".
- **The 15:30 rule ([decision 1](../decisions.md)).** An article at 15:45 is known the next session. For Massive, use `known` (built on the hourly batch time), never `published_utc`. Day *t*'s own price data come from the 15:30 snapshot: the open of *t* and the overnight return `r_on[t]` are usable for *t*'s score, the close of *t* is not.
- **Ticker order means nothing.** Multi-ticker articles list their tickers almost always alphabetically, so the first ticker is not the main subject.
- **Volume grows over time.** Benzinga roughly doubles its output from 2019 to 2023, and channels come and go. Raw counts trend; normalise within a date or against the stock's own history.
- **Coverage is size-driven.** Large caps almost always have news; a fifth to a third of small-half member-months have none. A news-count signal can turn into a size or liquidity bet unless you rank within size or neutralise.
- **Round-ups.** Movers lists and sector wraps tag many tickers and carry little news about any one of them.
- **Latest versions.** Benzinga rows are the latest edit. Edits after publication are rare but not zero.
- **Analyst items.** About a quarter of Benzinga articles carry an analyst channel (ratings, price targets, upgrades and so on). Using their *count* as attention is fine here; ideas built on parsed ratings and targets belong to the Analyst actions agent.
- **Licence.** Never quote or reproduce headlines or text in your output; describe the rule.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Most strong ones also used other data, shown in the "Other data" column.

**Signs.** Each result is for the alpha as it was written: a negative Sharpe means the opposite of the written score earned money. Two that matter here:
- `dx_wiki_abn_attention` scored **minus** abnormal Wikipedia views (short attention), residualised on the absolute return and the article count. Its −1.03 means high abnormal attention did better than low.
- `dx_split_announce_drift` was **long** a stock after a Benzinga `stock split` article (at most two tickers, decaying over 10-40 sessions). Its −0.65 means those stocks did worse.

**Timing.** The old library computed each score from session *t*'s close and filled at that same close. Round 2 decides at 15:30 ([decision 1](../decisions.md)), so the one-day results (`rx_news_rev1*`, `rx_news_peer1*`) overstate what is reachable.

- **Strongest, but not reproducible this round:** ideas built on the **LLM scores**. Reversal masked by materiality reached 2.41. Daily direction times materiality reached 1.30. Many articles with nothing material reached 1.22, and news the price ignored 1.13. 14 of the 39 used LLM scores; they are listed for reference only.
- **Strong without an LLM:**
  - the **news co-mention graph**: fading a stock's one-day move against its co-mentioned peers reached about 1.5-1.9; peers' one-day return as a lead-lag signal about 1.0-1.1; the 21-day version 0.5-0.7;
  - **fading takeover rumours** that no filing confirmed: 1.49;
  - peer earnings news composites: 0.85-1.20.
- **Weak or negative:**
  - slow cumulative sentiment (0.74 best, median 0.09);
  - public short theses (0.46, median −0.11);
  - conditioned buyback announcements (0.28, median −0.15);
  - shorting on news days (0.36);
  - forward-split announcements (−0.65);
  - abnormal Wikipedia views (−1.03).

The larger universe may help news ideas: the small half has sparser coverage, so news events there may be digested more slowly.

### The 39 old ideas that used news data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_rev_material_mask` | Reversal x materiality | Peer & link graphs, LLM scores, SEC filings & text | 1d | 2.41 | 2.38 | 6 |
| `rx_news_rev1_nonews` | News co-mention momentum | Peer & link graphs | 1d | 1.91 | 1.91 | 1 |
| `rx_news_rev1_attn` | News co-mention momentum | Peer & link graphs | 1d-1w | 1.89 | 1.89 | 1 |
| `dx_rev_material_mask_newsgraph` | Reversal x materiality | Peer & link graphs, LLM scores, SEC filings & text | 1d | 1.87 | 1.69 | 6 |
| `rx_news_rev1` | News co-mention momentum | Peer & link graphs | 1d | 1.82 | 1.82 | 1 |
| `rx_news_rev1_pmi` | News co-mention momentum | Peer & link graphs | 1d | 1.82 | 1.82 | 1 |
| `dx_rev_material_mask_fund` | Reversal x materiality | Peer & link graphs, Financial statements, LLM scores, SEC filings & text | 1d | 1.77 | 1.56 | 6 |
| `rx_news_rev1_xsic` | News co-mention momentum | Peer & link graphs | 1d | 1.65 | 1.65 | 1 |
| `rx_news_rev1_peerrev` | News co-mention momentum | Peer & link graphs | 1d-1w | 1.62 | 1.62 | 1 |
| `rx_news_rev1_tnic` | News co-mention momentum | Peer & link graphs | 1d | 1.62 | 1.62 | 1 |
| `rx_news_rev1_ewm2` | News co-mention momentum | Peer & link graphs | 1-3d | 1.55 | 1.55 | 1 |
| `dx_rumor_fade` | takeover rumours that go nowhere | Daily prices & volume, SEC filings & text | 2w | 1.49 | 1.42 | 6 |
| `dx_jev_news_drift` | daily direction times materiality | LLM scores | 1w | 1.30 | 0.57 | 6 |
| `dx_jev_news_drift_short` | daily direction times materiality + Short side first for news and analyst signals | LLM scores | 1w | 1.24 | 0.53 | 6 |
| `dx_attention_no_materiality` | many articles, nothing new | Alternative & government, LLM scores | 3-10d | 1.22 | 0.94 | 6 |
| `rx_event_comp_news_noeps` | Earnings-announcement spillovers | Peer & link graphs, Analyst actions | 1-3m | 1.20 | 1.20 | 1 |
| `rx_event_comp_news` | Earnings-announcement spillovers | Peer & link graphs, Earnings calendar & estimates, Analyst actions | 1-3m | 1.17 | 1.17 | 1 |
| `dx_news_price_divergence` | news the price ignored | LLM scores, Daily prices & volume | 2w | 1.13 | 1.01 | 6 |
| `dx_patent_grant_low_attn` | valuable grants that nobody noticed | Alternative & government | 1-3m | 1.10 | 1.05 | 6 |
| `rx_news_peer1_big` | News co-mention momentum | Peer & link graphs | 1d | 1.08 | 1.08 | 1 |
| `rx_news_peer1` | News co-mention momentum | Peer & link graphs | 1d | 1.01 | 1.01 | 1 |
| `rx_event_guide_combo3_63` | Lead-lag and information propagation | Peer & link graphs, Institutional ownership | 1-3m | 0.94 | 0.94 | 1 |
| `rx_event_eanewsz_newsbz_63` | Earnings-announcement spillovers | Peer & link graphs, Daily prices & volume | 1-3m | 0.90 | 0.90 | 1 |
| `rx_event_eanews_newsbz25_252` | Earnings-announcement spillovers | Peer & link graphs, Daily prices & volume | 1-3m | 0.85 | 0.85 | 1 |
| `dx_jev_mat_reversal` | fade moves without material news, follow moves with it | LLM scores, Daily prices & volume, SEC filings & text | 1w | 0.84 | 0.25 | 6 |
| `dx_news_sent_mom` | slow cumulative sentiment | LLM scores | 2m | 0.74 | 0.09 | 6 |
| `rx_news_peerrev21_skip1` | News co-mention momentum | Peer & link graphs | 1-4w | 0.73 | 0.73 | 1 |
| `dx_guide_own_drift` | the firm's own guidance changes | LLM scores | 1m | 0.62 | 0.58 | 6 |
| `rx_event_shock_newsbz_1` | Event-conditioned propagation | Peer & link graphs, Daily prices & volume | 1d | 0.54 | 0.54 | 1 |
| `rx_news_peerrev21` | News co-mention momentum | Peer & link graphs | 1-4w | 0.53 | 0.53 | 1 |
| `dx_short_report_drift` | public short theses | Daily prices & volume | 1m | 0.46 | −0.11 | 6 |
| `dx_jev_stale_fade` | reaction to old news | LLM scores, Daily prices & volume | 1w | 0.45 | 0.18 | 6 |
| `dx_legal_shock_drift` | investigations and litigation | LLM scores, Daily prices & volume | 1m | 0.43 | 0.30 | 6 |
| `dx_trial_quiet_termination` | a late-stage trial stopped without a press release | Alternative & government, LLM scores | 5-40d | 0.43 | 0.23 | 6 |
| `dx_short_news_day` | shorting on news days (crossover) | Short selling | 1-4w | 0.36 | 0.10 | 6 |
| `dx_buyback_announce_cond` | announcements, conditioned | Daily prices & volume | 1-12m | 0.28 | −0.15 | 6 |
| `dx_news_sent_mom_ev` | slow cumulative sentiment | LLM scores | 2m | 0.08 | −0.07 | 6 |
| `dx_split_announce_drift` | forward splits | Dividends & index events | 1m | −0.65 | −0.81 | 6 |
| `dx_wiki_abn_attention` | abnormal page views | Alternative & government | 1-4w | −1.03 | −1.11 | 6 |
