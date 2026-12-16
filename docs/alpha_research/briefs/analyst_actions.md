# Cluster brief: analyst actions

*For the ideation agent covering **analyst actions**: rating changes, initiations and price targets parsed from Benzinga analyst headlines. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/analyst_actions.md` with ID prefix `AN`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| AN | Analyst actions: rating changes, initiations, price targets, brokers | `docs/alpha_research/ideas/analyst_actions.md` | `AN` |

## What this data is good for

Analyst actions are discrete, dated, signed opinions from named brokers. Published studies generally find that recommendation changes move prices and that the drift after them is stronger for small firms, for downgrades and for actions that are not just echoing other news. Our version is narrower than I/B/E/S (only what Benzinga reported, and no estimates), but it has two advantages:

- **exact publication times**, so we know whether an action came before the open, during the session or after 15:30;
- **broker identity on every item**, so we can build track records, herding measures and broker networks.

Expect mostly **event ideas over days to two months**, plus slower ideas from target levels, coverage and broker consensus.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**The action itself**
- Upgrades versus downgrades: which drift, and for how long? Is the downgrade side stronger, as the literature suggests?
- Actions that are **not** prompted by news: no earnings release, no big price move, no article on the stock in the days before. Are they more informative than actions that follow events?
- Actions that go against the crowd: an upgrade when most recent actions on the name were downgrades, or against the stock's recent return.
- Initiations: at what rating, by whom, and how many brokers start covering at once (e.g. after an IPO quiet period ends)?
- Reiterations and "maintains" items: is a target change without a rating change informative?

**Price targets**
- Target changes built from a broker's own previous target: size of the change, against the stock's move since the last target.
- Target-implied upside: the mean of live targets against the price. Within an industry, as a change, or as a dispersion measure.
- Target dispersion across brokers: disagreement as a predictor, or as a conditioner.
- Stale targets: a target far below the current price that nobody has raised. Pressure to raise, or a sign of overpricing?
- Round-number targets and targets at 52-week highs or lows.

**Brokers**
- Track records known at the time: which brokers' past actions predicted returns? Follow their new actions.
- Herding: actions that follow another broker's action on the same stock within days. Is the first mover informative and the followers not?
- Broker networks: the same broker acting on several stocks on one day (sector calls). Do the other stocks in the call react later?
- Broker-level timing: actions published during the session versus before the open, by broker.

**Coverage and attention**
- Changes in the number of brokers covering a stock. Gaining coverage, losing it, and drops after a big move.
- Small-half stocks with very few brokers: are actions there slower to be priced?
- Analyst attention against news attention: a stock analysts are busy with but the news ignores, or the reverse.

**Spillovers**
- An action on one firm, and its industry or co-mentioned peers: does the read-through arrive later?
- Sector-wide waves: many downgrades across an industry in a week.

**Timing within the day**
- Items published during the session and known by 15:30: is the same-day move complete by the close?
- Items after 15:30 or after the close: what does the next day's open price in, and what is left?

## Pitfalls specific to this data

- **Old targets in headlines stop in late 2012.** Build target changes from the broker's previous `pt_new`, or specify a rule to read the teaser or body. Don't rely on `pt_old`.
- **The cache stops at 2019-12-31.** The parsed table is being rebuilt through 2023, and the rebuild adds the rating level (buy, hold, sell; [decision 6](../decisions.md)). Write theses on the fields, not on the cache.
- **Timing.** Scores are computed at 15:30 and filled at the close ([decision 1](../decisions.md)). An item published before 15:30 counts that session; the move from the open to 15:30 is usable, the close is not.
- **Field semantics.** Rows with a broker but no action are target-only changes; `pt_dir` = 0 mixes "no target" with "unchanged". See the card.
- **Naming.** Old `dx` ideas used the labels `AN1`-`AN4`. Round 2 alphas are named `r2_<id>_<name>` ([decision 7](../decisions.md)), so the IDs don't collide.
- **Mix and format shifts.** "Maintains" items dominate from 2020; the headline format changes in 2021. Normalise counts within a date or against the stock's own history, and prefer cross-sectional comparisons.
- **Duplicates.** Deduplicate on stock, broker and session.
- **Splits.** Targets are in dollars as stated; split-adjust before comparing.
- **Selection.** Benzinga reports some brokers and names more than others. Coverage counts measure Benzinga's attention as much as Wall Street's.
- **Hindsight in brokers.** Don't choose brokers by today's reputation. Estimate skill from data known at each date.
- **Licence.** Never quote or reproduce headlines.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Some strong ones also used other data, shown in the "Other data" column.

Only 9 old ideas used analyst data.
- **Best:** two peer earnings-and-outlook composites (1.17-1.20), in which analyst data was one input among several.
- **Direct analyst ideas:**
  - unprompted downgrades: 0.87, median 0.78;
  - price-target revision momentum: 0.81, median 0.60. It used the headline old target, so most of its sample was 2012;
  - an analyst co-action graph of peers: 0.57;
  - industry peers' target raises: 0.55.
- **Weak:** coverage changes (0.29), target-implied return (0.28, median −0.06), and analyst actions propagated through common ownership (0.19).

Analyst data is under-explored compared with other clusters. None of the old ideas below tested broker track records, herding or rating levels.

### The 9 old ideas that used analyst actions data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `rx_event_comp_news_noeps` | Earnings-announcement spillovers | Peer & link graphs, News | 1-3m | 1.20 | 1.20 | 1 |
| `rx_event_comp_news` | Earnings-announcement spillovers | Peer & link graphs, News, Earnings calendar & estimates | 1-3m | 1.17 | 1.17 | 1 |
| `dx_analyst_down_drift` | unprompted downgrades | Earnings calendar & estimates, Daily prices & volume | 2w | 0.87 | 0.78 | 6 |
| `dx_pt_rev_mom` | price-target revision momentum | Daily prices & volume | 1m | 0.81 | 0.60 | 6 |
| `dx_analyst_coaction_graph` | shared analysts recovered from the timing of broker actions (crossover) | Peer & link graphs | 1m | 0.57 | 0.28 | 6 |
| `rx_event_pt_sic_21` | Lead-lag and information propagation | Peer & link graphs | 1-4w | 0.55 | 0.55 | 1 |
| `dx_coverage_change` | initiations and lost coverage |  | 2m | 0.29 | 0.16 | 6 |
| `dx_pt_implied_ret` | target-implied return within industry, and target dispersion | Daily prices & volume | 2m | 0.28 | −0.06 | 6 |
| `rx_event_rating_own13f_63` | Lead-lag and information propagation | Peer & link graphs, Institutional ownership | 1-3m | 0.19 | 0.19 | 1 |
