# Cluster brief: insider trades

*For the ideation agent covering **insider trades**: SEC Forms 3, 4 and 5. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/insider_trades.md` with ID prefix `IN`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| IN | Insider trades: Forms 3, 4 and 5 | `docs/alpha_research/ideas/insider_trades.md` | `IN` |

## What this data is good for

Insiders (officers, directors and 10% owners) know their company better than anyone, and they must report most trades in its shares within two business days. The data says who traded, in which role, what kind of transaction it was, how much they held afterwards, whether the trade was under a pre-set plan, and when the market learned of it. The trades themselves are few: about 6,700 filings a year with a purchase and 33,000 with a sale across our issuers. Most lines are grants, option exercises and tax withholding, which carry little information alone but say a lot about what is routine.

Expect:
- **event ideas** over days to two months, from the filing moment;
- **slower ideas** over one to twelve months, from accumulated behaviour: who keeps selling, who stopped, how much of the company insiders own.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Separating information from routine**
- Routine against opportunistic traders (Cohen, Malloy and Pomorski 2012): which trades break an insider's own calendar? Can the routine be learned better, e.g. from the timing of grants and vests, or from trades that follow an exercise (`M` then `S`)?
- Which transactions are non-discretionary (tax withholding `F`, plan sales, sales right after a vest) and which are a choice? Do the "forced" trades make a useful control group?
- Before 2023, plans are known only from footnotes. What about trades that are *not* flagged, plan sales that are unusually large or early, or plans that stop?

**Who trades**
- CEOs and CFOs against other officers, directors and 10% owners. Classify `officer_title` and say how.
- Insiders with a track record, using only their past trades: did their trades predict returns or earnings at this firm or at other firms where they sit (directors on several boards)?
- New insiders (Form 3) and their first trades; insiders who leave (`not_subject_sec16`, 8-K item 5.02 in another cluster).
- 10% owners are often funds. Is their selling a fund-life-cycle event rather than information?

**What and how much**
- Purchases against sales. The literature says purchases carry most of the information, yet in the old library sales clusters did better. Does that change in ranks 1,001-2,000, where small-cap purchases are classically strongest?
- Size relative to the insider's own holding (`shares_after`), to the company's market cap, and to the insider's past trades. Selling 5% of a stake is not selling 80% of it.
- Option exercises: exercising early and holding the shares, exercising and selling at once, letting in-the-money options run close to expiry. What does each say about the insider's view?
- Gifts (`G`): are they timed before price falls? Indirect holdings (trusts, family): different behaviour?

**When**
- Lateness: trades reported well after the two-day deadline. Is late reporting a sign of something to hide?
- Silence: an insider who usually trades after each earnings release and this time does not.
- Clusters: several insiders buying or selling within a few weeks.
- Trades just before a long gap, or against the price trend (buying after a fall, selling after a rise), or at the day's extremes. The price card may be used to condition.
- The filing moment: most Form 4s are accepted after the close. Does the reaction differ by time of acceptance?

**Holdings and the aggregate**
- Total insider ownership, built from `shares_after` and Form 3 holdings, as a level and a change. Does alignment predict anything, or does it condition other signals?
- Aggregated insider trading by industry: does net insider buying across an industry predict that industry's stocks (or its laggards) relative to others?
- Market-wide insider sentiment as a conditioner for other alphas.

**Conditioners**
- Insider trading intensity as a measure of information asymmetry.
- The share of insider sales made under plans.
- Recent insider buying as a reason to expect a weaker reversal after bad news.

## Pitfalls specific to this data

- **Use `known`, not `trans_date`.** Scores are computed at 15:30 and filled at the close ([decision 1](../decisions.md)). The market learns of a trade a few days after it happened; late filings are known only when filed.
- **Double counting.** Amendments re-report whole forms: filter on `amendment`. Related owners (a fund and its sponsor) can each file for the same shares. Lines are not executions: count filings or sum value.
- **`shares_after` is per account, not per insider**, and on derivative lines it counts options, not shares. Shares and prices are not split-adjusted. See the card.
- **`plan_fn` also fires on "not pursuant to a 10b5-1 plan"** (rarely: under 1% of 10b5-1 footnotes sampled). The 2023 checkbox (`aff10b5one`) is outside the pre-2023 years. Footnote text is not in the clean tables.
- **No papers from 2024 or later.** As the shared instructions say, don't open or rely on papers, working papers or articles first published in 2024 or later, even if a search shows one; they may report how insider effects did after 2023.
- **Most lines are noise for a signal.** Grants (`A`), exercises (`M`), withholding (`F`) and conversions dominate. Say which codes a thesis uses.
- **Seasonality around earnings.** Most firms let insiders trade only in a window after earnings, so grants, vests and sales cluster there. Separate an insider signal from the earnings calendar; combinations with the earnings surprise go under "Cross-source ideas".
- **Track records need history.** Data starts in 2006, so in 2012 a track record has at most six years. Say how a thesis treats insiders with little history.
- **Free-text titles and typed values.** `officer_title` needs your own mapping; prices and dates contain typos. Winsorise, and drop lines whose `trans_date` is after `filed`.
- **Two share classes** get the same insider rows. Use one line per company.
- **Small trades in small firms.** Scale by value, not share count, and say which half of the universe a thesis targets.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map, not a target.

- **Selling, not buying, carried the best signals.** Discretionary selling by several officers (`dx_insider_sell_cluster` and its versions) reached 0.87-0.96 at best (medians 0.52-0.80). The routine seller who stops (`dx_insider_silence`) reached 0.75-0.84 (medians 0.57-0.75). Short-horizon insiders reached 0.80 (median 0.69).
- **Middle:** exercising options and keeping the shares 0.63; routine against opportunistic traders 0.51 (median 0.28).
- **Purchases were weak:** purchases held for days to weeks 0.30-0.42 (medians 0.20-0.23); insiders with a record of trading before earnings 0.41; plan red flags 0.33; hedges 0.24.
- **Zero or negative:** the firm buying back while insiders sell, a new chief's first purchase, trades through family and trusts, and large gifts (−0.24).
- The strongest row, `dx_rev_pending_mask` (1.64), used insider trades as one input among several (with filings, earnings dates and links), not as the main signal.

Ranks 1,001-2,000 are new: small-cap insider purchases are where the literature finds the strongest effects, so purchases deserve another look there.

**How the old ideas were built** (`src/veyra/research/alphas/dx/_ev_insider.py` and `_ev2_insider.py`; all use original Form 4s only, non-derivative lines, dated at `known`):
- *Purchases* (`dx_insider_buy_drift`): open-market `P` lines summed per filing and owner; kept if worth at least $250,000 ($100,000 for a CEO or CFO title), not plan-flagged, and not by a pure 10% holder.
- *Sell cluster* (`dx_insider_sell_cluster`): non-plan `S` sales by officers or directors from direct holdings that sold at least 20% of the holding (shares sold / (shares sold + `shares_after`)).
- *Silence* (`dx_insider_silence`): a routine seller (or buyer) traded in calendar month M in each of the three previous years; silent if no such trade in month M is known by the fifth session of month M+1, while still active at the issuer.
- *Routine against opportunistic* (`dx_insider_opportunistic`): Cohen, Malloy and Pomorski's classification from the three previous calendar years.
- *Short-horizon insiders* (`dx_insider_horizon`): sign × (1 − |net past trading| / gross past trading), over at least three earlier filings.
- *Exercise and hold* (`dx_insider_exercise_hold`): `M` exercises of options with more than a year to expiry, net of the same owner's `S` and `F` in the next 30 days.
- *Plan red flags* (`dx_insider_plan_redflag`): plan adoption dates parsed from 10b5-1 footnotes in the raw zips; flagged when the first plan sale came within 30 days of adoption.
- *Gifts* (`dx_insider_gift_timing`): `G` dispositions by officers or directors worth at least $1M and 5% of the holding.

A new thesis may reuse these building blocks; a different construction of the same idea is welcome, an unchanged copy is not.

### The 21 old ideas that used insider trades data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_rev_pending_mask` | Reversal x pending event | Peer & link graphs, SEC filings & text, Earnings calendar & estimates | 1d | 1.64 | 1.48 | 6 |
| `dx_insider_sell_cluster_plain` | discretionary selling by several officers |  | 2m | 0.96 | 0.80 | 6 |
| `dx_insider_sell_cluster_ev` | discretionary selling by several officers |  | 2m | 0.95 | 0.62 | 6 |
| `dx_insider_sell_cluster` | discretionary selling by several officers | Daily prices & volume | 2m | 0.94 | 0.65 | 6 |
| `dx_insider_sell_cluster_redact` | discretionary selling by several officers + Redaction x short interest or insider selling | SEC filings & text | 2m | 0.90 | 0.64 | 6 |
| `dx_insider_sell_cluster_offer` | discretionary selling by several officers + Insider buys x buyback | SEC filings & text | 2m | 0.87 | 0.52 | 6 |
| `dx_insider_silence` | the routine seller who stops |  | 2m | 0.84 | 0.58 | 6 |
| `dx_insider_silence_thru_ea` | the routine seller who stops + Insider silence x earnings | Earnings calendar & estimates | 2m | 0.82 | 0.75 | 6 |
| `dx_insider_horizon` | short-horizon insiders |  | 1m | 0.80 | 0.69 | 6 |
| `dx_insider_silence_sw` | the routine seller who stops + Drop the 100 largest names from every event sleeve |  | 2m | 0.75 | 0.57 | 6 |
| `dx_insider_exercise_hold` | exercising options and keeping the shares |  | 3m | 0.63 | 0.48 | 6 |
| `dx_insider_opportunistic` | routine against opportunistic traders |  | 1m | 0.51 | 0.28 | 6 |
| `dx_insider_buy_drift_sw` | purchases, held for days to weeks + Drop the 100 largest names from every event sleeve |  | 1m | 0.42 | 0.23 | 6 |
| `dx_insider_trait` | insiders with a record of trading before earnings | Earnings calendar & estimates | 1m | 0.41 | 0.21 | 6 |
| `dx_insider_plan_redflag` | abusive trading-plan patterns |  | 4m | 0.33 | 0.04 | 6 |
| `dx_insider_buy_drift` | purchases, held for days to weeks |  | 1m | 0.30 | 0.20 | 6 |
| `dx_insider_hedge` | collars, forwards and swaps on own stock |  | 4m | 0.24 | 0.19 | 6 |
| `dx_buyback_with_insider_selling` | the firm buys while insiders sell | Financial statements | 3m | −0.00 | −0.05 | 6 |
| `dx_new_exec_first_buy` | a new chief's first purchase |  | 2m | −0.00 | −0.02 | 6 |
| `dx_insider_indirect` | trades through family, trust and foundation accounts |  | 2m | −0.19 | −0.39 | 6 |
| `dx_insider_gift_timing` | large stock gifts |  | 2m | −0.24 | −0.40 | 6 |
