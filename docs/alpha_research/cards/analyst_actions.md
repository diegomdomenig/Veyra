# Data card: analyst actions

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/research/intraday/alphas/r2_earnings.py`: `parse_rating`, `broker_key`, `analyst_articles`; `src/veyra/research/alphas/dx/_ev_news.py`; `src/veyra/benzinga/news.py`) and the clean tables on 2026-12-16.*

> **Licence.** This data comes from Benzinga headlines, licensed for individual use. Ideas use only the structured fields below. Never quote or reproduce a headline.

## What this data is, and what it is not

We have **no structured ratings feed** (no I/B/E/S, no consensus recommendation history, no estimate revisions by analyst). Analyst actions are **parsed from Benzinga news headlines** in its analyst channels. Benzinga's analyst headlines follow a fixed pattern of the form *broker, verb, company, rating, target*: for example a broker upgrades a company to a rating and raises its target to a dollar value. A fixed parser turns each headline into a few fields; no text is kept.

So the data shows:
- the actions **Benzinga chose to report**, by the brokers it names;
- the action's direction and the new price target, when the headline states them;
- the exact time the item was published.

It does **not** show:
- full broker coverage: smaller brokers and quiet reiterations are missing;
- EPS or revenue estimates (those are in the Earnings cluster);
- the rating level as a field, **yet**: the current parser doesn't keep it. The rebuild through 2023 adds it (buy, hold, sell; [decision 6](../decisions.md)); see "Open fields" below.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. An item counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **When an item becomes usable:** the 15:30 rule on its New York publication time. Published before 15:30 ET on a session day → that session; otherwise the next session. This equals `known` in `clean/benzinga/news_tickers.parquet` for the same article `id`. The parsed table has no `known` column; take it from `news_tickers` by `id`, or apply the rule to `ny`.
- **Securities:** mapped point in time through the article's ticker on the publication date (see the News card).
- **Research window:** 2012-2023. Earlier items (from 2010) may be used for lookbacks and broker track records. Nothing from 2024 on may be used.
- **Universe:** Benzinga covers all US tickers, so the top 2,000 is covered; filter to members yourself.

## 1. Source articles

Benzinga articles (`clean/benzinga/news.parquet`) with any of these channels: `analyst ratings`, `price target`, `upgrades`, `downgrades`, `initiation`, `reiteration`. About 504k articles in 2012-2023.
- 92% tag exactly one ticker, 8% tag two or more. The parser keeps **single-ticker articles only**.
- `analyst color` (analyst commentary, about 109k articles) is a separate channel and is **not** parsed. 21% of the analyst-channel articles also carry it.

## 2. The parsed table

**Built by** `veyra.research.intraday.alphas.r2_earnings.analyst_articles(lo, hi)`, which joins `news_tickers` (single-ticker, mapped) to the analyst-channel articles and runs `parse_rating` on each headline.

**Cache:** `data/research/intraday/r2_earnings/analyst_articles.parquet`. **Updated 2026-12-20:** the file on disk now runs 2009-08 to 2023-12-29, about 508k rows (rebuilt 2026-12-19); its columns are `id`, `security_id`, `ny`, `broker`, `action`, `pt_dir`, `pt_old`, `pt_new`, so check whether the rating level has been added before relying on it. Earlier text: 2010-01 to 2019-12-31 only, about 284k rows (232k from 2012). It is **being rebuilt through 2023**, with the rating level added ([decision 6](../decisions.md)); running the builder for 2012-2023 gives about 455k rows. Every analyst idea assumes the rebuild; until it lands, nothing after 2019 can be tested.

**Fields (one row per article):**

| Field | Meaning |
|---|---|
| `id` | Benzinga article id |
| `security_id` | our security |
| `ny` | publication time, New York, naive |
| `broker` | normalised broker key: lower-case letters of the broker's name without suffix words ("& Co", "Securities", "Capital" …), first 8 characters. "" if not found |
| `action` | +1 upgrade, −1 downgrade, 0 maintains or reiterates, 2 initiates, resumes, assumes or reinstates coverage; null if no rating verb follows the broker name (see "No-action rows" below) |
| `pt_dir` | +1 target raised, −1 lowered, 0 otherwise: **0 mixes "no target", "target unchanged" and "target stated without a direction"**. Tell them apart with `pt_new` (NaN = no target) |
| `pt_new` | the new price target, in dollars as stated (not split-adjusted); NaN if absent |
| `pt_old` | the previous price target, when the headline states it; NaN if absent. **See the break below.** |

### Coverage by year (2012-2023 rebuild; shares of rows)

| Year | Items | Broker found | Brokers | Securities | Up | Down | Maintain | Initiate | No action | `pt_new` | `pt_old` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2012 | 44k | 92% | 415 | 3,525 | 14% | 19% | 52% | 16% | 20% | 63% | 38% |
| 2013 | 39k | 94% | 477 | 3,647 | 19% | 25% | 33% | 23% | 15% | 52% | 0.5% |
| 2014 | 26k | 83% | 416 | 3,471 | 25% | 25% | 22% | 28% | 19% | 46% | 0.7% |
| 2015 | 26k | 71% | 566 | 3,615 | 28% | 33% | 5% | 34% | 31% | 36% | 1.1% |
| 2016 | 29k | 68% | 669 | 3,687 | 24% | 35% | 12% | 30% | 33% | 31% | 1.0% |
| 2017 | 17k | 77% | 310 | 3,358 | 28% | 31% | 4% | 36% | 24% | 34% | 1.3% |
| 2018 | 23k | 85% | 282 | 3,464 | 21% | 21% | 32% | 26% | 16% | 57% | 1.6% |
| 2019 | 29k | 88% | 258 | 3,562 | 15% | 20% | 43% | 22% | 13% | 68% | 1.0% |
| 2020 | 43k | 94% | 225 | 3,907 | 11% | 11% | 66% | 12% | 6% | 87% | 0.4% |
| 2021 | 42k | 81% | 217 | 4,263 | 11% | 11% | 57% | 21% | 19% | 76% | 0.3% |
| 2022 | 60k | 75% | 237 | 4,335 | 6% | 11% | 71% | 12% | 25% | 70% | 0.06% |
| 2023 | 78k | 78% | 292 | 4,406 | 5% | 7% | 80% | 8% | 23% | 74% | 0.02% |

The action shares are of rows with an action; "No action" is the share of all rows with none. "Securities" counts all mapped securities, not only universe members. "Brokers" counts distinct broker keys; the high 2015-2016 counts likely include parsing noise.

**No-action rows.** `action` is null when the headline doesn't start with a broker name followed by a rating verb. Two kinds (2012-2019 cache, where 21% of rows have no action):
- **Target-only items** (22% of no-action rows): a broker is found because the verb after its name is a target verb ("raises", "lowers", "cuts" …), not a rating verb. 93% of these have `pt_dir` = ±1. They are price-target changes with the rating unchanged or unstated; treat them like "maintains" items with a target change.
- **No broker found** (78%): headlines that don't follow the pattern. `broker` is "" and the row carries at most a target.

**`pt_dir` = 0** on 66% of rows; 30% of those have a `pt_new` (a target stated without "raises" or "lowers", or from = to), 70% have no target at all.

### The break: old price targets

- The previous target (`pt_old`) appears in the headline for 28-55% of items a month from **February to November 2012**, then for about 1% from December 2012, and almost never from 2022.
- **The data still holds it:** the "from $A to $B" pattern appears in the article **body** of about 20-60% of analyst items a year (2013, 2016, 2019, 2022 and 2023 checked) and in the **teaser** of about 50-60% from 2022. The parser reads the headline only.
- **So a target change must be built one of two ways:**
  - from the same broker's previous `pt_new` on the same stock, split-adjusted;
  - by extending the parser to the teaser or body (a fixed rule, written in advance).

  Say which in each thesis. The old idea `dx_pt_rev_mom` used the headline `pt_old`, so most of its sample was 2012.

### Other shifts over time

- **Mix:** "maintains" items rise from about 4-32% of actions in 2014-2018 to 57-80% in 2020-2023, as Benzinga reported more target changes. Upgrades and downgrades fall to 5-11%. Raw counts are not comparable across years; normalise within a date or within the stock's history.
- **Headline format change in 2021-Q2:** the broker is found for about 94% of items in 2020 and 72-80% from 2021-Q3, and the share with no action rises from about 6% to about 25%.
- **Price targets** are thinnest in 2014-2017 (`pt_new` on 31-46% of items), matching the low volume of Benzinga's `price target` channel then.

### Universe coverage

Share of member-months with at least one parsed item:

| | Ranks 1-1,000 | Ranks 1,001-2,000 |
|---|---|---|
| Any item, 2012-2019 | 40-60% | 18-30% |
| Any item, 2020-2023 | 59-74% | 30-47% |
| An upgrade or downgrade, 2012-2023 | 22-31% | 10-15% |

Distinct brokers with an item on a stock within a calendar year (December members, 2012-2023): median 8 for ranks 1-1,000 and 3 for ranks 1,001-2,000. 13% of small-half names have none in a year.

### Timing

Analyst items, New York time, 2012-2023:

| Window | Share |
|---|---|
| Before 09:30 | 61% |
| 09:30-15:30 | 35% |
| 15:30-16:00 | about 1% (next session) |
| After 16:00 | 3% |
| Weekends | 0.2% |

Most items are known at the open of their session, so the open-to-15:30 move is already in the price when the signal trades.

## 3. Caveats

- **Duplicates.** About 17% of broker-tagged rows share a stock, broker and day with another row (updates, repeat items). Deduplicate on (security, broker, session), keeping the latest.
- **Broker key collisions.** The key is the first 8 letters, so two brokers with the same first letters merge. Treat broker identity as approximate.
- **Split adjustment.** `pt_new` is in dollars as stated at the time. The price card's `split` is new shares per old share, taking effect on that session (2.0 for a 2-for-1). To compare an old target with a later price or target, divide the old target by the product of the `split` values of every session after the target's date up to the comparison date (a $100 target before a 2-for-1 becomes $50).
- **Outliers.** Parsed targets can be wrong (a number from elsewhere in the headline). Clip target-to-price ratios, e.g. to −90%…+300% as the old code did.
- **The parser was written after seeing the headline formats.** It is a fixed rule, but its coverage drifts with Benzinga's style (above). Prefer signals that compare a stock with others on the same date.
- **Selection by Benzinga.** An item exists because Benzinga wrote it. Large, well-known brokers and actions on popular names are over-represented.

## 4. Open fields: what a thesis may ask to extract

The headlines also carry the **rating level** (Buy, Overweight, Neutral …), and initiations state it. The current parser doesn't keep it. **The rebuild through 2023 adds it, mapped to buy, hold or sell** ([decision 6](../decisions.md)). Theses that need the rating level can be implemented after that rebuild; a finer 5-point map would need a fixed rule stated in the thesis.

A thesis may still specify a fixed extraction rule for the old target from the teaser or body. Say so clearly; it is extra build work, not a field that exists today.

## 5. Naming

Old library ideas used labels `AN1`-`AN4` in the `dx` code (`ev_news.py`, `ev_analyst.py`). Round 2 alphas are named `r2_<id>_<name>` from the catalogue ID, lower-cased ([decision 7](../decisions.md)), so the catalogue's `AN1` becomes `r2_an1_<name>` and doesn't collide with old names.

## 6. Also available to this cluster

From the price card:
- daily returns, the overnight/intraday split, dollar volume;
- 2-digit SIC industry;
- point-in-time market cap;
- split factors.

Benzinga news counts (News card) may be used as attention conditioners. Earnings dates and surprises are in the Earnings calendar cluster; ideas that need them go under "Cross-source ideas".

## Open questions

- **The rebuild.** Coverage figures for 2020-2023 above come from running the builder; the rating-level field and its buy/hold/sell map arrive with the rebuild and are not yet checked.
- **Pre-2012 history** (2010-2011) is in the cache and may be used for broker track records, but its coverage by year is not measured here.
