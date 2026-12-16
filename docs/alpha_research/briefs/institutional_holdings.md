# Cluster brief: institutional holdings

*For the ideation agent covering **institutional holdings**: 13F, Form ADV classification, 13D/13G and N-PORT. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/institutional_holdings.md` with ID prefix `OW`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| OW | Institutional holdings: 13F, Form ADV, 13D/13G, N-PORT | `docs/alpha_research/ideas/institutional_holdings.md` | `OW` |

## What this data is good for

Ownership data tells you who holds a stock, how that changed, what kind of investor they are, and how concentrated or crowded the holder base is. It is slow (quarterly, with a 45-day lag), except at disclosure moments: filing dates, 13D/G crossings and delayed confidential holdings. So expect two families of ideas:

- **slow ideas**, over months, from holdings themselves;
- **fast ideas**, over days, around the moment information becomes public.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Following skilled managers**
- Can we identify, *using only track records known at the time*, which managers' trades predicted returns, and follow their new buys and sells?
- What makes skill persistent: concentration, turnover, holding period, size, specialisation in an industry?
- Do skilled managers' *largest* or *newest* positions matter more than their adds?

**What the crowd is doing**
- When many hedge funds sell the same stock in a quarter, does it keep falling (information, continued selling) or rebound (forced, non-informative selling, so oversold)? What tells the two apart?
- Is crowding in hedge-fund longs a risk (fire sales when funds de-lever) or a signal (smart money agreeing)?
- What does a widening or narrowing holder base (breadth of ownership) predict?

**What kind of holder**
- How do stocks held by short-horizon, high-turnover holders differ from those held by patient ones, in returns and in how they react to news?
- How do transitions between holder types matter, e.g. from hedge funds to index funds, or from active to passive?
- Treat passive holders separately. Their changes are mostly mechanical; is there anything in them?

**Disclosure moments**
- How do prices react on and after the day a large or skilled manager's 13F becomes public? What about delayed confidential positions, revealed later in NEW HOLDINGS amendments?
- What do early filers, filing well before the 45-day deadline, reveal?
- 13D/13G:
  - first crossings;
  - 13G-to-13D switches (a passive holder turning active) and the reverse, 13D-to-13G (an activist standing down);
  - stated intents (board seats, sale of the company, buybacks);
  - group formation;
  - stake build-up speed: the gap from `event_date` to filing;
  - exits below 5%.

**Fund flows (N-PORT, 2019-10 on)**
- Does trading forced by fund flows (flow-induced trading) predict price pressure and later reversal?
- Do fund concentration and fund liquidity matter?
- This source covers only four in-sample years, so mark its theses as *short history*.

**Structure of the holder base**
- What do these predict: concentration (Herfindahl), the share of the float held by 13F institutions, how stable ownership is, and the average holder's horizon?
- Common ownership: stocks held by the same managers can move together. Lead-lag and relative-value ideas within a shared-holder group belong here, but say how you'd build the group.

## Pitfalls specific to this data

- **Hindsight in choosing managers.** Picking famous managers by name (e.g. those well known today) is look-ahead. Skill must be estimated from data known at each date. The `known_activist` list is hindsight by construction.
- **Quarter-end effects.** 13F is a quarter-end snapshot, so window dressing and quarter-end rebalancing show up in it.
- **Double counting.** Affiliated filers and shared discretion can count one position twice.
- **Units and errors.** Use `value` as given, which is already in dollars and fixed per filing, and leave out `suspect` rows.
- **Filing-day timing.** Scores are computed at 15:30 and filled at the close ([decision 1](../decisions.md)). From 2013-Q2 the 13F data sets have no acceptance time, so a 13F is known only the session after its filing date, up to a day late for filing-day ideas. Text-era 13Fs and all 13D/Gs have exact acceptance times.
- **Unclassified is not "not an adviser".** About 37% of 13F filings have no ADV class: banks and insurers, but also advisers we failed to match.
- **Linking 13D/G holders to their 13Fs** by CIK works for about 89% of 13G filings but only 46% of 13D filings.
- **Text era.** 2004-2013 holdings come from parsed text and are slightly noisier. Confidential-treatment fields start in 2013-Q2, and voting authority is filled on only about half of text-era rows.
- **Options rows** (`put_call`) are positions in listed options, valued at the underlying. Never treat them as shares.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Some strong ones also used other data, shown in the "Other data" column.

The strongest old ideas were short-horizon **portfolio pressure from holders**: when a stock's large holders have their other holdings move sharply, it tends to follow, then revert. Slow "follow the holders" ideas (skill-weighted ownership, breadth, best ideas) and most event ideas were weaker, at about 0.8 or below.

### The 37 old ideas that used ownership data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_own_press_fastconc` | holder-portfolio pressure, by sign, holder type and regime |  | 1-4w | 1.72 | 1.50 | 6 |
| `rx_own_press_peer21_orth` | Common-ownership "connected stocks" (reversal) | Peer & link graphs | 1-4w | 1.70 | 1.70 | 1 |
| `dx_own_press_liqbook` | holder-portfolio pressure, by sign, holder type and regime |  | 1-4w | 1.60 | 1.32 | 6 |
| `rx_own_press_rel_peer1` | Common-ownership "connected stocks" (reversal) | Peer & link graphs | 1-5d | 1.45 | 1.45 | 1 |
| `dx_own_press_stress` | holder-portfolio pressure, by sign, holder type and regime | Macro, rates & ETFs | 1-4w | 1.40 | 1.24 | 6 |
| `rx_own_press_peer1_orth` | Common-ownership "connected stocks" (reversal) | Peer & link graphs | 1-5d | 1.28 | 1.28 | 1 |
| `dx_hf_crowding_unwind` | crowded hedge-fund longs under funding stress | Macro, rates & ETFs | 1-4w | 1.22 | 0.97 | 6 |
| `rx_own_press_hiturn_spread21` | Common-ownership "connected stocks" (reversal) | Peer & link graphs | 1-4w | 1.14 | 1.14 | 1 |
| `dx_own_press_neg` | holder-portfolio pressure, by sign, holder type and regime |  | 1-4w | 1.11 | 0.98 | 6 |
| `rx_own_press_peer21` | Common-ownership "connected stocks" (reversal) | Peer & link graphs | 1-4w | 1.02 | 1.02 | 1 |
| `rx_event_guide_combo3_63` | Lead-lag and information propagation | Peer & link graphs, News | 1-3m | 0.94 | 0.94 | 1 |
| `rx_own_press_peer1` | Common-ownership "connected stocks" (reversal) | Peer & link graphs | 1-5d | 0.89 | 0.89 | 1 |
| `dx_stake_switch_exit` | 13G to 13D switches and block exits |  | 1-6m | 0.88 | 0.86 | 6 |
| `dx_skill_weighted_own` | judging stocks by who holds them |  | 1-3m | 0.81 | 0.79 | 6 |
| `dx_filing_day_copycat` | the days after a skilled filer discloses |  | 3-10d | 0.77 | 0.61 | 6 |
| `rx_event_shock_own13f_5` | Event-conditioned propagation | Peer & link graphs, Daily prices & volume | 1-5d | 0.74 | 0.74 | 1 |
| `dx_flow_explained_return` | splitting a price move by whether holders' trading explains it |  | 1-3m | 0.72 | 0.68 | 6 |
| `dx_inst_persistence_flip` | institutional demand: with it for a quarter, against it for a year |  | 1-12m | 0.69 | 0.60 | 6 |
| `dx_qend_window_dressing` | reported holdings and the turn of the quarter | Daily prices & volume | 1-2w | 0.69 | 0.45 | 6 |
| `rx_event_ea_own13f_pre` | Earnings-announcement spillovers | Peer & link graphs, Earnings calendar & estimates | 1-10d | 0.67 | 0.67 | 1 |
| `dx_breadth_change` | change in the number of holders |  | 1-6m | 0.64 | 0.48 | 6 |
| `dx_benchmark_intensity` | changes in benchmarked ownership |  | 3-12m | 0.48 | 0.23 | 6 |
| `dx_index_share_rebal` | quarterly share-count rebalances | Dividends & index events, Financial statements | 1-3w | 0.46 | 0.32 | 6 |
| `dx_common_blockholder` | firms that share a 5% holder | Peer & link graphs | 1-4w | 0.32 | 0.13 | 6 |
| `dx_activism_threat` | peers of targets and vulnerable firms | Peer & link graphs, Financial statements | 3-12m | 0.28 | 0.04 | 6 |
| `dx_best_ideas_conviction` | managers' largest active bets |  | 1-3m | 0.28 | 0.18 | 6 |
| `dx_short_term_inst_flow` | trading by high-turnover institutions |  | 1-6m | 0.26 | 0.09 | 6 |
| `dx_hf_qend_mark` | quarter-end marking and its reversal |  | 1d (8x/yr) | 0.25 | 0.04 | 6 |
| `dx_tom_cash_reversal` | month-end cash needs |  | 1-2w | 0.25 | −0.02 | 6 |
| `dx_tax_loss_owner_calendar` | tax-loss selling by owner type | Daily prices & volume | 1-4w | 0.23 | −0.01 | 6 |
| `dx_own_13f_options` | disclosed puts and calls |  | 1-3m | 0.20 | 0.09 | 6 |
| `rx_event_rating_own13f_63` | Lead-lag and information propagation | Peer & link graphs, Analyst actions | 1-3m | 0.19 | 0.19 | 1 |
| `dx_short_utilisation` | short interest against lendable supply (thin sample) | Short selling | 1-3m | 0.08 | −0.06 | 6 |
| `dx_conf_reveal` | positions released from confidential treatment |  | 3-6m | 0.06 | −0.12 | 6 |
| `dx_feb_13g_dump` | the annual 13G amendment season |  | 1-3m | 0.05 | −0.09 | 6 |
| `dx_arb_net_position` | hedge-fund holdings minus short interest (thin sample) | Short selling | 1-3m | −0.12 | −0.20 | 6 |
| `dx_activist_13d_drift` | after an activist's first 13D |  | 3-12m | −0.16 | −0.35 | 6 |
