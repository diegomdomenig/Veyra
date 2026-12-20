# Intraday round 3 — ideation, lens: cross-sectional and cross-asset information flow (`LL`)

*Written 2026-12-20 from the shared instructions, the intraday data card and the lead-lag brief, with no sight of earlier ideas or results. No return or price statistics were computed. Papers are cited from memory unless marked otherwise (none were re-read for this file), and none dates from 2024 or later.*

**118 theses survive the sceptical pass** (A: 31, B: 64, C: 23). Nothing was cut for doubt alone; near-duplicates were merged into variants; ideas that need data we do not hold are in section 3 or carry the build they need inside the block.

| By type | Count | | By holding horizon | Count |
|---|---|---|---|---|
| lead-lag | 52 | | (M) up to 30 minutes | 16 |
| event | 16 | | (H) 30 minutes to a few hours | 25 |
| relative value | 13 | | (C) to the close | 37 |
| momentum | 11 | | (O) overnight, to the next open or close | 24 |
| reversal | 11 | | (D) more than one session | 16 |
| flow | 7 | | | |
| other | 5 | | **By shape** | |
| liquidity provision | 2 | | event- or calendar-triggered | 59 |
| calendar | 1 | | cross-sectional at a stated time | 35 |
| **Total** | **118** | | time series (one instrument, pair or basket) 21; mixed or regime rule 3 | 24 |

**How the file is organised.**

| Section | Theses | Question it attacks |
|---|---|---|
| A. Leaders and followers | LL1-LL22 | Do small, slow or unwatched names follow large names, ETFs and the index with a delay, and where is the delay longest? |
| B. Linked firms | LL23-LL50 | Can one firm's event be traded through its peers, customers, suppliers, co-owned and co-mentioned firms, and with which sign? |
| C. Relative value inside the day | LL51-LL77 | When a stock is out of line with its group, is that noise to fade or information to follow, and what is the right group? |
| D. Dispersion, correlation, breadth | LL78-LL84 | What does the state of the whole cross-section say about which rule to run? |
| E. Cross-asset | LL85-LL103 | How fast do rates, credit, oil, gold and bank moves reach the equities tied to them? |
| F. Order flow and volume | LL104-LL112 | Does peers' and ETFs' trading activity travel across names before prices do? |
| G. Further ideas | LL113-LL118 | Overnight completion of late moves, pauses, LLM-built links, same-day earnings sequences. |

**Three threads run through the list.**

1. **Follow or fade.** Almost every trigger here (a leader's shock, a peer's gap, a residual move) has two readings. The file states both as separate theses on the same events, with a named discriminator: news and its content (LL2, LL51/LL52), volume (LL53, LL73), the state of the cross-section (LL78, LL107), co-jumps (LL83), learned pair signs (LL32), auction volume (LL8/LL58).
2. **Is small-cap lead-lag real money?** Minute bars show last trades, not quotes. LL7 and LL110 exist to measure how much of any apparent catch-up in thin names could have been traded; they should be run early because their answer rescales sections A and E.
3. **Cost-smart forms.** Where a mechanism can be traded auction to auction (LL20, LL25, LL59, LL62, LL72, LL113, LL114), through ETFs (LL16, LL67, LL85, LL96, LL102) or with resting orders (LL56, LL77), that form is given, since a 5 bp edge is useless at 15 bp of cost and valuable at 3.

## Conventions used in every block

To keep the blocks short, these definitions apply throughout unless a block says otherwise.

- **Clock.** A decision at time `T` uses only minute bars with `ts <= T - 1 min` (complete at `T`), 5-minute buckets that ended at or before `T`, news with `published < T`, and EDGAR filings with `accepted + 1 min <= T`. Daily inputs (betas, graphs, market cap, volatility, fundamentals) are the values known at the previous session. A missing minute bar means "no trade", never "zero return"; returns are measured between last traded prices, and a name with no trade in the signal window is flagged `stale` rather than given a return of 0.
- **Sector ETF** of a stock: the sector SPDR (or the finer ETF where it clearly fits: KRE/KBE banks, SMH semis, XBI/IBB biotech, XOP/OIH energy, ITB/XHB homebuilders, XRT retail, GDX gold miners) mapped from its point-in-time SIC code.
- **Industry**: 2-digit SIC (`sic` graph) unless another graph is named. **Peers**: neighbours in the named graph, weights as stored.
- **Beta** `b_i`: slope of the stock's 5-minute returns on its sector ETF's (or SPY's) 5-minute returns over the trailing 60 sessions, known the previous session. **Residual return** over a window: `r_i - b_i * r_ETF`.
- **sigma**: the stock's (or ETF's) trailing 20-session standard deviation of the same-length return at the same time of day (a 15-minute move at 09:45 is scaled by the 09:30-09:45 history). `z` = move / sigma. `z_daily` = move scaled by the trailing 60-session daily residual volatility.
- **No news**: no Benzinga article tags the ticker with `published` between the previous close and `T`, and no 8-K accepted in that span. **News**: at least one.
- **Execution defaults.** `V2`: a 2-minute VWAP starting at `T` (measured from the minute bars `T` and `T+1`, hlc3-weighted where bar VWAP is missing). `MOC` / `MOO`: closing / opening auction at the official auction price (decision before the exchange cut-off: 15:44 is safe on all dates for MOC, 09:25 for MOO). `LMT`: a passive limit at the last trade price at `T`; counted as filled only if a later trade prints strictly through the limit (at least one tick better) within the stated wait, else no trade.
- **Cost shorthand.** Round trip crossing the spread twice mid-session: about 3-4 bp for ranks 1-300, 5-8 bp for ranks 300-1,000, unmeasured but probably 15-30 bp for ranks 1,001-2,000; SPY/QQQ/IWM under 1 bp, sector SPDRs 1-3 bp, thinner ETFs (KBE, OIH, XHB, ITB) 3-6 bp. "Needs X bp" below means gross per round trip.
- **Horizon tag** in the type line: (M) up to 30 minutes, (H) 30 minutes to a few hours, (C) to the close, (O) overnight to the next open or close, (D) more than one session.
- **Liquid subsets.** `L1000` = ranks 1-1,000; `L300` = ranks 1-300; `S` = ranks 1,001-2,000.
- **Shortfall rule.** A follower "has not moved" when its own residual move over the trigger window is below a stated fraction of its beta-implied move (beta to the leader or ETF × the leader's move).

---

## A. Leaders and followers: size, sectors, the index

#### LL1 · `sector_leader_shock_followers` — small names follow a sector leader's sharp move
- **Thesis:** When one of the largest firms in an industry makes a sharp idiosyncratic move inside the day, part of it is news about the whole industry. Market makers in the leader reprice in seconds; smaller, less watched names in the same industry reprice over minutes to an hour because nobody is quoting them against the leader.
- **Origin:** adapted from Lo and MacKinlay (1990) and Hou (2007), both from memory; the intraday, event-triggered form is the owner's own example.
- **Type · shape · horizon:** lead-lag · event-triggered · 15-90 min (H)
- **Instruments and universe:** long or short an equal-weighted basket of followers (same SIC2, market cap below the industry median, not `stale`), hedged with the sector ETF. Leaders: the 5 largest caps per SIC2 with at least 15 members.
- **Inputs and timing:** leader's 15-minute residual return versus SPY at `T` (5-minute grid); followers' residual returns over the same window; market cap and betas from the previous session.
- **Rule:** trigger at `T` (10:00-15:00) when a leader's 15-minute SPY-residual `|z| >= 4`. Followers = industry names whose own residual move over the window is under 25% of `b_i,leader × leader move` (beta to the leader from 60 sessions of 5-minute returns). Enter `V2` at `T` in the leader's direction, exit `V2` at `T+60 min` or at 15:55, hedge sector ETF by beta, equal weight, one trigger per industry per 2 hours.
- **Variants:** (a) exit 15, 30, 60, 120 min, close; (b) threshold z 3, 4, 6; (c) followers = `tnic3` peers instead of SIC2; (d) follower weight proportional to trailing beta to the leader; (e) trigger window 5 min instead of 15. Expect (d) with a 30-60 min exit strongest: the catch-up should be proportional and mostly done within the hour.
- **Costs:** 1-3 triggers a day, 5-15 names each. Followers are mid and small caps: needs 10-20 bp. Lever: restrict followers to ranks 300-1,200 and enter with `LMT` for 2 minutes before crossing.
- **Predictions:** positive, 10-25 bp of catch-up per trade before costs for a 1.5-2% leader shock; stronger for small followers, low-news followers, midday, and leader shocks on high leader volume. Doubt it if followers that have already moved show the same subsequent drift as those that haven't (then it is sector momentum, not catch-up).
- **Closest known effect:** daily and weekly large-to-small lead-lag within industries. New: minute resolution, an explicit "has not moved yet" filter, and a leader shock that is idiosyncratic to the market.
- **Priority:** A — the cleanest statement of the lens; plentiful events; a direct test of the diffusion story.

#### LL2 · `leader_shock_news_content_split` — follow industry news, fade firm-specific sympathy
- **Thesis:** A leader's shock helps peers only if its cause is shared (demand, pricing, regulation, input costs). If the cause is firm-specific (accounting, management, a lawsuit, share loss to rivals), peers should not move, or should move the opposite way. Traders reacting in the first minutes cannot tell, so peers move the same way in both cases; the firm-specific cases then reverse and the shared cases continue.
- **Origin:** new (the information-transfer literature, Foster 1981 and Thomas and Zhang 2008, from memory, gives the daily background).
- **Type · shape · horizon:** event · event-triggered · 30 min to close (C)
- **Instruments and universe:** basket of the leader's 10 heaviest `tnic3` peers in `L1000`, sector-ETF hedged.
- **Inputs and timing:** LL1's trigger; the Benzinga article(s) tagging the leader with `published` in `[T-60 min, T)`, scored by a language model before `T` (questions: "Is the cause specific to this company or shared by its industry? If shared, same sign for competitors or opposite? Materiality 1-5"). The stored article is its latest version: drop articles whose `last_updated` is more than 30 minutes after `published`.
- **Rule:** at `T` (leader's 30-minute residual `|z| >= 4` with a qualifying article): class S (shared, same sign) → trade peers in the leader's direction; class F (firm-specific) → trade peers against the move they have already made, if their own residual `|z| >= 1.5` in the leader's direction; class R (rival gains) → trade peers opposite to the leader. Enter `V2` at `T+5 min`, exit `MOC`.
- **Variants:** (a) exit 60 min, close, next open; (b) LLM on title and teaser only versus the full body; (c) Benzinga channels as a free substitute for the LLM (`guidance`, `earnings` lean shared; `management`, `rumors` lean firm-specific); (d) no article at all as a fourth class (expect a weak follow). Expect the class F fade to the close strongest: the peer move there has no information behind it.
- **Costs:** under 1 trigger a day per class; needs 8-12 bp in `L1000`. Lever: only materiality 3 and above.
- **Predictions:** S: +10-20 bp continuation; F: 10-30 bp reversal of the peers' sympathy move; R: small. Stronger when the leader's move is large and peers reacted within 5 minutes. Doubt it if S and F show the same sign of subsequent peer return.
- **Closest known effect:** intra-industry information transfers around earnings (daily). New: intraday, any news, and a text-based split of contagion versus competition.
- **Priority:** A — the split between information and noise is the central question of the brief, and the LLM gives a handle no paper had.

#### LL3 · `size_tier_diffusion` — large-cap industry return predicts the small-cap tier
- **Thesis:** Without waiting for a shock: at every half hour, the return of an industry's large-cap tier over the last 30 minutes predicts the small-cap tier's return over the next 30, because small names incorporate common industry information more slowly.
- **Origin:** Lo and MacKinlay (1990), Hou (2007), from memory; intraday form new.
- **Type · shape · horizon:** lead-lag · cross-sectional (industries) · 30 min (M)
- **Instruments and universe:** for each SIC2 with at least 20 members, the bottom-half-by-cap basket; long the industries whose gap is largest, short the smallest; market-neutral by construction.
- **Inputs and timing:** 30-minute returns of cap tiers ending at `T`, each minus the SPY return.
- **Rule:** at `T` in {10:00, 10:30, ..., 15:00}: signal_k = top-quintile-cap tier residual return minus bottom-half tier residual return of industry k over the last 30 minutes (the gap not yet closed). Long the small tier of the top 20% of industries by signal, short the bottom 20%, `V2` at `T`, exit `V2` at `T+30`; keep positions whose signal persists.
- **Variants:** (a) horizon 15, 30, 60 min; (b) signal = large-tier return alone versus the gap; (c) only 2 rebalances a day (10:30 and 14:00) with a 90-minute hold; (d) tiers by dollar volume instead of cap. Expect (c) with the gap signal to survive costs best.
- **Costs:** up to 11 rebalances a day in several hundred small names if run naively; needs 15-25 bp per round trip; the lever is (c) and trading only the 5 extreme industries.
- **Predictions:** positive, 3-8 bp per 30 minutes gross (too small for naive trading; 10-20 bp over 90 minutes at sparse rebalancing if the effect accumulates). Stronger on high-dispersion days and in industries with many small names (banks, biotech, software, energy). Doubt it if the small tier's own lagged return predicts as well as the large tier's.
- **Closest known effect:** weekly cross-autocorrelation between size portfolios. New: within industry, at 30 minutes, with 2,000 names.
- **Priority:** B — sound, but the per-trade edge is thin against small-cap spreads.

#### LL4 · `price_delay_followers` — trade only the names that are measurably slow
- **Thesis:** Slowness is a persistent stock characteristic (few market makers, low institutional attention, wide spread). Estimate each stock's intraday price delay and trade sector and market moves only through the slow names, where the remaining drift is concentrated.
- **Origin:** adapted from Hou and Moskowitz (2005), from memory: delay measured at 5 minutes instead of weeks.
- **Type · shape · horizon:** lead-lag · cross-sectional · 30-60 min (H)
- **Instruments and universe:** all 2,000; long-short within sector, sector-ETF neutral.
- **Inputs and timing:** delay_i = 1 - R2(contemporaneous only) / R2(contemporaneous + 6 lags) from regressing the stock's 5-minute returns on its sector ETF's, trailing 60 sessions, known the previous session; plus the lag coefficients themselves.
- **Rule:** at `T` every 30 minutes 10:00-15:00: predicted catch-up_i = sum over lags of `lagbeta_i,l × r_ETF,(T-l)`. Rank within sector among the top tercile of delay; long the top decile of predicted catch-up, short the bottom decile, `V2`, hold 30 minutes; only enter if `|predicted| >= 10 bp`.
- **Variants:** (a) delay versus SPY, the sector ETF, or the industry's large-cap tier; (b) hold 30, 60, 120 min; (c) only when the ETF's lagged move `|z| >= 2`; (d) delay re-estimated by time of day (open hour versus midday). Expect (c): large moves leave more undone.
- **Costs:** 20-60 names a day with the band; needs 15-25 bp (slow names are illiquid by construction). Lever: threshold on predicted size; `LMT` entries.
- **Predictions:** positive; predicted-catch-up decile spread 10-20 bp per hour in the slowest tercile, near zero in the fastest. Doubt it if delay is not persistent out of sample (rank correlation of delay across non-overlapping 60-session windows below 0.3).
- **Closest known effect:** price-delay premium (monthly). New: used as a selector for intraday catch-up, not as a risk characteristic.
- **Priority:** A — turns a diffuse effect into a targeted one; the delay estimate is cheap.

#### LL5 · `turnover_lead` — high-turnover names lead low-turnover names of the same size
- **Thesis:** Holding size fixed, stocks that trade more incorporate common news faster. So within a size bucket and sector, the recent return of the high-turnover half predicts the low-turnover half.
- **Origin:** Chordia and Swaminathan (2000), from memory; intraday form new.
- **Type · shape · horizon:** lead-lag · cross-sectional · 30-60 min (H)
- **Instruments and universe:** all 2,000 in 3 size buckets × sector; trade the low-turnover half.
- **Inputs and timing:** trailing 21-session turnover (previous session); 60-minute returns to `T`.
- **Rule:** at 10:30, 12:00, 13:30, 15:00: for each sector × size cell with at least 16 names, signal = equal-weighted return of the high-turnover half minus the low-turnover half over the last 60 minutes. Long the low-turnover half of the top-quintile cells, short the bottom quintile, `V2`, hold 60 min.
- **Variants:** (a) turnover today so far (relative volume) instead of trailing; (b) hold 30, 60 min, close; (c) leader = top turnover quintile only. Expect (a) weaker (today's volume marks names with news of their own).
- **Costs:** 4 rebalances a day; needs 12-20 bp; lever: 2 rebalances, largest cells only.
- **Predictions:** positive, 5-12 bp per hour; stronger in small-cap cells. Doubt it if the effect disappears once LL3's size tiering is controlled for.
- **Closest known effect:** as cited; new at intraday frequency.
- **Priority:** B — overlaps LL3 and LL4 but isolates volume from size.

#### LL6 · `attention_lag_followers` — the lag is longest where attention is lowest today
- **Thesis:** A follower's catch-up speed depends on who is looking at it right now. Followers with no news today, a low trade count so far, and a market busy with other firms' earnings are repriced last.
- **Origin:** new (limited-attention literature: Hirshleifer, Lim and Teoh 2009, from memory).
- **Type · shape · horizon:** lead-lag · event-triggered · 30 min to close (C)
- **Instruments and universe:** followers from LL1 or LL13 triggers; all 2,000.
- **Inputs and timing:** the LL1 trigger; follower's `trades` count today to `T` relative to its 20-session average for the same window; Benzinga article count for the follower in the last 5 sessions; number of earnings releases in the universe today (item 2.02 8-Ks accepted since the previous close).
- **Rule:** on an LL1 trigger, split followers into attention terciles by (relative trade count, 5-session article count). Trade only the low-attention tercile in the leader's direction, `V2` at `T`, exit `MOC`.
- **Variants:** (a) exit 60 min versus close; (b) attention by article count only, or trade count only; (c) only on days with more than 100 earnings releases (distraction). Expect the close exit: inattentive names converge slowly.
- **Costs:** 3-8 names per trigger; needs 15-25 bp; lever: `LMT` (low-attention names carry little adverse selection in the next minutes).
- **Predictions:** low-attention tercile catch-up at least twice the high-attention tercile's. Doubt it if the terciles do not differ.
- **Closest known effect:** investor distraction and delayed response to earnings. New: attention measured intraday from trade counts and applied to spillovers.
- **Priority:** B — a sharpening of LL1; also a conditioner.

#### LL7 · `stale_trade_catchup` — names that have not traded through an index shock
- **Thesis:** After a fast index move, a stock with no prints for several minutes still shows its old last price; its next trades occur at the beta-adjusted level. The "return" is only capturable if the quote is stale too, which happens when the liquidity provider is slow or the resting orders are retail limit orders.
- **Origin:** new (non-synchronous trading: Scholes and Williams 1977; Lo and MacKinlay 1990, from memory).
- **Type · shape · horizon:** lead-lag · event-triggered · 1-10 min (M)
- **Instruments and universe:** ranks 500-2,000 (minutes without trades are rare above); unhedged or SPY-hedged.
- **Inputs and timing:** SPY 5-minute return `|z| >= 4` ending at `T`; per stock, minutes since the last bar; beta to SPY. **Needs an NBBO build for the sample of triggers** (the follower's quotes in `[T-5 min, T+10 min]`) to know whether the stale price was tradable.
- **Rule:** at `T`: stocks with no bar in `[T-5, T)` and beta of at least 0.8. Fair move = beta × SPY move since the stock's last trade. Send `LMT` at the last trade price adjusted by 25% of the fair move, wait 3 minutes; exit `V2` 10 minutes after the fill. With quotes: take the stale ask (bid) directly if it is better than fair value by more than the spread.
- **Variants:** (a) minute-bar-only version judged by the next trade price (an upper bound); (b) quote-based version (the truth); (c) sector ETF shock instead of SPY; (d) staleness 3, 5, 10 minutes. Expect the bar-only version to look large and the quote version small but positive.
- **Costs:** a handful a day; the edge must exceed the full spread (10-30 bp in these names); lever: only large shocks.
- **Predictions:** bar-based 20-50 bp of "catch-up", most of it not capturable; quote-based 3-10 bp net when stale quotes exist. Doubt it if quotes always move with the index — then it is an accounting artefact, which itself warns every other small-cap lead-lag test here.
- **Closest known effect:** non-synchronous trading bias. New: used both as a strategy and as the control that tells real lead-lag from stale prices.
- **Priority:** B — modest as a strategy, essential as a diagnostic for the whole lens.

#### LL8 · `open_gap_beta_catchup` — opening gaps that under-reflect the sector's overnight move
- **Thesis:** Overnight, index and sector ETFs trade actively pre-market while most single stocks do not. A stock's opening print can under-reflect the sector gap when the opening auction is thin; the remainder arrives in the first hour.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional at 09:35 · 30-90 min (H)
- **Instruments and universe:** `L1000` and, separately, `S`; long-short within sector, sector-neutral.
- **Inputs and timing:** stock's gap = opening auction price / previous adjusted close (dividends and splits are known at the open); sector ETF gap measured the same way; daily beta; `open_auction_volume` relative to its 20-session median; no-news flag.
- **Rule:** at 09:35, on days when the sector ETF's gap `|z| >= 1.5`: shortfall_i = `b_i × gap_ETF - gap_i` (no-news names only). Long the top decile of shortfall, short the bottom decile within sector; enter `V2` at 09:35, exit `V2` at 10:30.
- **Variants:** (a) exit 10:00, 10:30, 12:00, close; (b) enter 09:31, 09:35, 09:45 (spreads fall fast after the first minutes); (c) thin-auction names only (auction volume below median); (d) gap versus SPY instead of the sector. Expect (c) with a 10:30 exit.
- **Costs:** 20-40 names on about a third of days; spreads at 09:35 are roughly twice midday: needs 10-15 bp in `L1000`. Lever: 09:45 entry, liquid subset.
- **Predictions:** positive, 8-15 bp; stronger for thin auctions, large sector gaps and high-beta names. Doubt it if the shortfall predicts continuation *away* from the sector (then the shortfall is information about the stock; LL58 takes the other side for gaps on heavy auction volume).
- **Closest known effect:** opening price noise and gap fills. New: the gap is judged against the sector's own gap, and auction volume separates noise from information.
- **Priority:** A — frequent, simple, and the sign question (catch-up or information) has a concrete discriminator.

#### LL9 · `lasso_sparse_leadlag` — a rolling sparse regression finds today's leaders
- **Thesis:** Which stocks lead which changes hour by hour (whoever has news). A LASSO of each stock's 1-minute return on every other stock's lagged returns over the last 30 minutes picks those short-lived predictors without anyone naming them.
- **Origin:** Chinco, Clark-Joseph and Ye (2019), "Sparse signals in the cross-section of returns", from memory.
- **Type · shape · horizon:** lead-lag · time series per stock · 1-5 min (M)
- **Instruments and universe:** `L300` as targets (cost); all `L1000` plus the 33 ETFs as candidate predictors.
- **Inputs and timing:** 1-minute returns for the trailing 30 minutes (3 lags). Bid-ask bounce must be handled: use bar-VWAP-to-bar-VWAP returns where bar VWAP exists.
- **Rule:** every minute 10:00-15:45 fit the LASSO (penalty chosen on the previous day) for each target; forecast the next 1-minute return; trade only when `|forecast|` exceeds 1.5 × the half-spread estimate; `LMT` at the near touch for 1 minute, exit after 5 minutes or on a forecast sign flip.
- **Variants:** (a) forecast horizon 1, 3, 5 min; (b) predictors restricted to peers plus ETFs (denser, more stable); (c) aggregate: buy the 20 highest forecasts, short the 20 lowest every 5 minutes; (d) use only the *identity* of selected predictors (names selected for many targets are "today's leaders") to feed LL1. Expect (d) to be the most useful after costs.
- **Costs:** hundreds of trades a day; the paper's edge is about 1-2 bp per minute forecast: it needs passive fills. This is the frequent-trading idea of the list; it needs limit-order fill modelling from quotes to be believable.
- **Predictions:** out-of-sample 1-minute R2 gain of 1-3%; gross 0.5-1.5 bp per trade; not profitable crossing the spread; possibly useful as execution timing. Doubt it if selected predictors are not tied to news arrival.
- **Closest known effect:** as cited (their sample: NYSE names, 2005-2012). New: later period, ETF predictors, and use of the selected set as a leader detector.
- **Priority:** C — likely real but too small to trade at $1M with marketable orders; kept for (d) and for execution timing.

#### LL10 · `asymmetric_leadlag_graph` — a slow-moving graph of who leads whom at 5 minutes
- **Thesis:** Beyond size, some pairs have stable lead-lag (a bellwether and its satellites, a dominant customer, the most liquid name of a niche). Estimate the asymmetry of cross-correlations at 5-minute lags over the past month and trade followers on their leaders' last move.
- **Origin:** adapted from Huth and Abergel (2014) and Bennett, Cucuringu and Reinert (2022), from memory.
- **Type · shape · horizon:** lead-lag · cross-sectional · 15-60 min (H)
- **Instruments and universe:** all 2,000; leader-follower edges restricted to pairs in the same SIC2 or connected in any economic graph (to limit false discoveries).
- **Inputs and timing:** trailing 20 sessions of 5-minute sector-residual returns (previous session); asymmetry `A_ij = sum over lags 1-3 of corr(r_i,t-l, r_j,t) - corr(r_j,t-l, r_i,t)`; keep each follower's 5 strongest leaders with `A > 0` and a t-statistic above 3.
- **Rule:** every 15 minutes 10:00-15:15: predicted_j = weighted sum of leaders' last 15-minute residual returns × estimated lag betas. Long the top 5%, short the bottom 5% of predicted across the universe when `|predicted| >= 8 bp`; `V2`; hold 30 min; sector-neutral.
- **Variants:** (a) estimation window 5, 20, 60 sessions; (b) candidate pairs: any pair versus economically linked only; (c) hold 15, 30, 60 min; (d) Hayashi-Yoshida estimator on 1-minute data for `L300`. Expect the economically linked, 20-session version to be the most stable.
- **Costs:** 30-80 trades a day; needs 8-15 bp; lever: the prediction threshold.
- **Predictions:** positive, 3-8 bp per 30 minutes before thresholds, 10-15 bp in the thresholded tail. Doubt it if edge identity does not persist month to month (overlap of leader sets below 20%).
- **Closest known effect:** daily lead-lag graphs (the price-learned graph in our library is daily). New: intraday estimation with an economic prior on edges.
- **Priority:** B — data-mined by nature; the economic prior and the persistence check make it testable.

#### LL11 · `leadingness_sorted_portfolios` — global leaders versus global followers
- **Thesis:** Rank every stock by how much it tends to lead the rest (row sums of LL10's asymmetry matrix). The leader portfolio's recent market-residual return then forecasts the follower portfolio's next return: a timing signal for a basket.
- **Origin:** adapted from Bennett, Cucuringu and Reinert (2022), from memory.
- **Type · shape · horizon:** lead-lag · time series on a basket · 30 min (M)
- **Instruments and universe:** follower basket (bottom quintile of leadingness, `L1000`) against SPY.
- **Inputs and timing:** leadingness from the trailing 20 sessions; the leader basket's 30-minute return minus beta × SPY, ending at `T`.
- **Rule:** at each half hour, if the leader basket's residual 30-minute `|z| >= 2`, go long (short) the follower basket against SPY in that direction, `V2`, exit after 30 min.
- **Variants:** (a) within sector; (b) hold 30, 60 min; (c) leadingness from 1-minute data. Expect within-sector to be stronger.
- **Costs:** 2-4 signals a day in a 200-name basket is expensive; needs 10 bp; lever: the 30 most extreme followers only.
- **Predictions:** positive but small (3-6 bp); doubt it if leadingness is just liquidity (then LL5 subsumes it).
- **Closest known effect:** as cited (daily). New: intraday.
- **Priority:** C — elegant, probably subsumed by LL4 and LL5.

#### LL12 · `intraday_industry_momentum_laggards` — the morning's winning industries, bought through their laggards
- **Thesis:** Industry-level information arriving in the morning is absorbed over the whole day. Industries that lead by noon keep outperforming, and the cheapest way to own the remainder is through members that have moved least relative to their beta.
- **Origin:** adapted from Moskowitz and Grinblatt (1999) industry momentum and Gao, Han, Li and Zhou (2018) intraday momentum, both from memory.
- **Type · shape · horizon:** momentum · cross-sectional (industries, then stocks) · noon to close (C)
- **Instruments and universe:** SIC2 industries with at least 15 members; trade the laggard half of each selected industry; long-short, market-neutral.
- **Inputs and timing:** industry equal-weighted return from the previous close to 12:00 minus SPY; member returns over the same span.
- **Rule:** at 12:00 rank industries by residual return since the previous close. Long the laggard half (by residual versus `b_i` × industry) of the top 3 industries, short the laggard half of the bottom 3 (no-news names only). Enter `V2` at 12:00, exit `MOC`.
- **Variants:** (a) rank at 10:30, 12:00, 14:00; (b) from the open instead of the previous close; (c) all members versus laggards; (d) exit next open; (e) industries = the sector ETFs' member lists only. Expect the 12:00 rank, laggards, `MOC` exit.
- **Costs:** about 60-100 names once a day; the `MOC` exit halves the cost: needs 6-10 bp.
- **Predictions:** positive, 5-15 bp; stronger on high sector-dispersion days. Doubt it if leaders within the winning industries do better than laggards (momentum without catch-up) — still tradable, but a different thesis.
- **Closest known effect:** monthly industry momentum; index-level intraday momentum. New: industry level inside the day, expressed through laggards.
- **Priority:** A — one trade a day, closing-auction exit, clear story.

#### LL13 · `etf_jump_member_catchup` — a sector ETF jumps, slow members follow
- **Thesis:** Sector views are increasingly expressed through the ETF first (it is the cheapest instrument). An ETF jump on volume is then passed to members by arbitrageurs, heaviest and most liquid members first; small or lightly weighted members follow last.
- **Origin:** new (background: Ben-David, Franzoni and Moussawi 2018; Glosten, Nallareddy and Zou 2021, from memory).
- **Type · shape · horizon:** lead-lag · event-triggered · 5-45 min (H)
- **Instruments and universe:** members of the 22 sector and industry ETFs (by SIC mapping), ranks 300-2,000 as followers.
- **Inputs and timing:** ETF 5-minute return and volume to `T`; SPY's return in the same window; members' returns.
- **Rule:** trigger when the ETF's 5-minute SPY-residual `|z| >= 4` and its 5-minute volume is at least 3× its time-of-day norm. Followers = mapped members whose move over the window is under 30% of `b_i` × ETF move. Enter `V2` at `T`, exit `V2` at `T+30`; hedge with the ETF itself.
- **Variants:** (a) with versus without the volume condition; (b) exit 10, 30, 60 min; (c) industry ETFs (KRE, XBI, XOP, SMH) versus broad SPDRs; (d) trigger measured on 1-minute bars. Expect the narrower ETFs to work better (more homogeneous members, more small names).
- **Costs:** 1-2 triggers a day; needs 12-20 bp; lever: `LMT` entry.
- **Predictions:** positive, 8-20 bp. Doubt it if the ETF itself reverts after such jumps (then the ETF move was a liquidity shock and members were right not to follow: see LL107).
- **Closest known effect:** ETF-to-constituent price discovery. New: an explicit laggard trade with a volume-confirmed trigger.
- **Priority:** A — many events, clean mechanism, and it pairs with LL107 for the sign.

#### LL14 · `heavyweight_drag_fade` — unrelated members dragged by a heavyweight's own news
- **Thesis:** When a top holding of a sector ETF moves on its own news (earnings, a lawsuit), the ETF moves mechanically, and ETF arbitrage and sector-basket hedging push every member the same way, including members whose business is unrelated. That pressure is non-fundamental and reverses.
- **Origin:** adapted from Ben-David, Franzoni and Moussawi (2018) (ETF arbitrage propagates non-fundamental shocks), from memory; the event form is new.
- **Type · shape · horizon:** reversal · event-triggered · hours to next close (O)
- **Instruments and universe:** members of the same sector SPDR that are *not* economic peers of the heavyweight (different SIC2 and not among its 100 `tnic3` peers), `L1000`; hedged with SPY (not the sector ETF, which carries the heavyweight).
- **Inputs and timing:** heavyweight = a member with an estimated ETF weight of at least 5% (cap share among estimated S&P 500 members of that sector; previous session) with a news-day move of `|z_daily| >= 4` from the previous close to `T`; non-peers' residual returns versus SPY to `T`.
- **Rule:** at 11:00 on a trigger day: among non-peers with no news, rank by the residual move in the heavyweight's direction; fade the top quintile (those dragged most). Enter `V2` at 11:00, exit next day's `MOC`.
- **Variants:** (a) entry 10:00, 11:00, 15:44 (`MOC`); (b) exit same close, next open, next close; (c) weight threshold 3%, 5%, 10%; (d) only sectors that one or two names dominate (XLY, XLC, XLK, XLE). Expect (d), `MOC` entry, exit next close — the pressure lasts through the day's ETF flows.
- **Costs:** about 50-100 trigger days a year across sectors, 5-15 names each; needs 6-10 bp; auction entry cuts it to 4-6.
- **Predictions:** reversal of 10-25 bp over the next session. Stronger on days of high ETF volume. Doubt it if non-peers do not co-move abnormally in the first place.
- **Closest known effect:** ETF-driven excess comovement. New: a specific, datable source of the non-fundamental shock.
- **Priority:** A — a novel, testable consequence of basket trading; all inputs exist (weights approximated).

#### LL15 · `heavyweight_true_peer_follow` — the same event, for real peers
- **Thesis:** The mirror of LL14: true peers of the heavyweight deserve to move, yet their first reaction is dominated by the mechanical ETF beta (too uniform across members). Peers with high economic similarity should move more than their ETF beta implies, and that excess arrives later.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · to close (C)
- **Instruments and universe:** the heavyweight's 10 closest `tnic3` peers in `L1000`, hedged with the sector ETF.
- **Inputs and timing:** as LL14; `tnic3` weights (known from 1 July of the following year).
- **Rule:** at 10:30 on a trigger day, long (short) the peers in the heavyweight's direction if their residual to the sector ETF is still within ±0.5 sigma; exit `MOC`.
- **Variants:** (a) peers by `tnic3`, by named competitors (`comp` graph), by co-mention; (b) entry 09:45, 10:30, 12:00; (c) exit close versus next close; (d) LL2's LLM filter for a shared cause. Expect (d).
- **Costs:** as LL14; needs 6-10 bp.
- **Predictions:** +8-15 bp. Doubt it if peers' residual versus the ETF is unpredictable after the heavyweight's news.
- **Closest known effect:** industry information transfer. New: measured as the excess over the mechanical ETF move.
- **Priority:** B — complements LL14; smaller expected effect.

#### LL16 · `index_etf_leadlag` — SPY, QQQ, IWM, DIA and MDY against each other
- **Thesis:** The index ETFs stand in for futures. Common shocks reach SPY and QQQ first; IWM and MDY, whose baskets are slower and whose arbitrage is costlier, complete the move over the next minutes.
- **Origin:** adapted from the futures-cash lead-lag literature (Chan 1992; Hasbrouck 2003), from memory.
- **Type · shape · horizon:** lead-lag · time series · 5-30 min (M)
- **Instruments and universe:** IWM and MDY, hedged with SPY.
- **Inputs and timing:** 1-minute and 5-minute returns of SPY, QQQ, IWM, MDY; rolling 60-session lag betas by time of day.
- **Rule:** every 5 minutes: gap = `beta_IWM,SPY × r_SPY(15 min) - r_IWM(15 min)`; if `|gap|` is at least 2.5 sigma of its history, buy (sell) IWM against SPY, `V2`, exit when the gap closes by half or after 30 minutes.
- **Variants:** (a) MDY instead of IWM; (b) 5, 15, 30-minute windows; (c) only after SPY moves of `|z| >= 3`; (d) exit at the close. Expect (c) with IWM.
- **Costs:** an IWM/SPY pair round trip costs about 1.5-2 bp: needs 3 bp, the cheapest test in this list.
- **Predictions:** the gap closes: 2-5 bp per trade, a few trades a day. This is heavily arbitraged; expect it to work mainly in stressed hours and around macro releases. Doubt it if the gap's half-life is under one minute (then nothing is left at bar resolution).
- **Closest known effect:** futures lead cash. New: little; it is the benchmark for how fast the fastest link is.
- **Priority:** B — low cost and a useful yardstick, but competitive.

#### LL17 · `etf_fresher_than_basket` — small-cap members lag their own ETF
- **Thesis:** IWM (and KRE, XBI) reprices instantly; the hundreds of small members reprice as they trade. After an ETF-specific move (ETF versus SPY), the basket of its least liquid members should drift toward the ETF's level.
- **Origin:** new (see Box, Davis, Evans and Lynch 2021 on ETF-basket arbitrage, from memory).
- **Type · shape · horizon:** lead-lag · event-triggered · 15-60 min (H)
- **Instruments and universe:** estimated Russell 2000 members within our ranks 800-2,000; KRE and XBI members by SIC; hedged with the ETF.
- **Inputs and timing:** ETF minus beta × SPY return over 15 minutes; basket return (members that traded in the window) over the same span.
- **Rule:** trigger when the ETF's SPY-residual 15-minute `|z| >= 3`; trade the 30 members with the largest shortfall versus `b_i` × ETF move; `V2`; exit at +45 min.
- **Variants:** (a) IWM, KRE, XBI, XOP; (b) exit 15, 45, 90 min; (c) shortfall measured against the member's SPY beta too. Expect KRE and XBI.
- **Costs:** needs 15-25 bp; lever: `LMT`.
- **Predictions:** 10-20 bp of catch-up in bar data; the real test is LL7's stale-quote check. Doubt it if the basket leads the ETF as often as it lags.
- **Closest known effect:** ETF-NAV staleness in illiquid baskets (documented for bond ETFs). New: an equity small-cap version at minute level.
- **Priority:** B — plausible; the tradable part depends on quotes.

#### LL18 · `macro_release_stock_lag` — 10:00 releases reach single stocks after the index
- **Thesis:** At a scheduled 10:00 release (ISM, consumer sentiment, home sales, JOLTS) the index and rate ETFs react within seconds. Stocks with high sensitivity to that kind of news (cyclicals to ISM, homebuilders to home sales, banks and utilities to the rate reaction) complete their relative move over 5-30 minutes because the cross-sectional mapping takes analysis.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · calendar-triggered · 5-60 min (H)
- **Instruments and universe:** `L1000`; long-short by sensitivity; SPY-neutral.
- **Inputs and timing:** release calendar (times known in advance); the reaction of SPY, TLT and the relevant sector ETF in `[10:00, 10:03)`; each stock's "release beta": slope of its SPY-residual return on TLT's and the sector ETF's residual return in the 30 minutes after past releases of the same kind (prior 3 years).
- **Rule:** at 10:03 on release days with TLT's or SPY's 3-minute move `|z| >= 3`: predicted relative move_i = release beta × the ETFs' reaction; long the top decile, short the bottom decile of (predicted - realised since 10:00); `V2` at 10:03; exit 10:45.
- **Variants:** (a) exit 10:20, 10:45, 12:00, close; (b) betas from all days versus release days only; (c) FOMC 14:00 and minutes (see LL19); (d) trade sector ETFs only. Expect the 10:45 exit.
- **Costs:** about 40 qualifying days a year, 100 names: needs 6-10 bp.
- **Predictions:** 5-15 bp. Stronger for surprise-sized reactions. Doubt it if the 3-minute ETF reaction itself reverses on average (overshoot).
- **Closest known effect:** post-macro-announcement drift in index futures. New: the cross-sectional completion.
- **Priority:** B — few days, but clean timing and liquid names.

#### LL19 · `fomc_rate_sensitive_lag` — after 14:00, the cross-section sorts itself slowly
- **Thesis:** On FOMC days the first 30 minutes are index-level noise (statement, then press conference at 14:30). The rates reaction (TLT, KRE) is cleaner than the equity index reaction; rate-sensitive stocks follow TLT's net move with a lag of tens of minutes and into the next day.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · calendar-triggered · 15:00 to next close (O)
- **Instruments and universe:** `L1000` sorted on the trailing 252-session beta of SPY-residual daily returns to TLT returns; XLU, XLRE, KRE, ITB as the ETF version.
- **Inputs and timing:** TLT return 13:55-15:00 (covers the statement and most of the press conference); stock residual returns over the same span.
- **Rule:** at 15:00 on statement days when TLT's move `|z| >= 1.5`: expected_i = rate beta × TLT move; trade the top and bottom decile of (expected - realised), `V2` at 15:00, exit next `MOC`.
- **Variants:** (a) decide 14:30, 15:00, 15:44 (`MOC` entry); (b) exit same close, next open, next close; (c) ETFs only; (d) minutes days. Expect the 15:44 entry via `MOC`, exit next close.
- **Costs:** 8 days a year (plus 8 minutes days): a tiny sample; needs 6 bp.
- **Predictions:** 15-30 bp; with fewer than 100 events, treat as a case study feeding the general LL85.
- **Closest known effect:** post-FOMC drift. New: cross-sectional via rate betas.
- **Priority:** C — too few events to judge alone.

#### LL20 · `late_day_leader_shock_overnight` — leader shocks near the close finish overnight
- **Thesis:** When a leader's shock comes after 15:15, followers have no time to adjust before the close, and closing-auction flows are price-insensitive. The followers' catch-up shows up in the overnight gap.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · close to next open (O)
- **Instruments and universe:** followers as in LL1 (small same-industry names and `tnic3` peers); hedged with the sector ETF at the same auctions.
- **Inputs and timing:** leader's residual move over 15:15-15:44; followers' moves in the same window. Decision at 15:44.
- **Rule:** at 15:44, leader's 30-minute residual `|z| >= 4`: followers with a shortfall trade `MOC` in the leader's direction; exit `MOO` next session.
- **Variants:** (a) exit `MOO`, 10:00, next `MOC`; (b) leader window 15:00-15:44 versus 15:30-15:44; (c) the leader's after-hours confirmation as a conditioner for the exit (hold to 10:00 if the leader's 16:00-20:00 move extends). Expect the `MOO` exit.
- **Costs:** both legs in auctions: about 2-3 bp round trip plus auction impact; needs 5 bp. The cheapest lead-lag expression in this list.
- **Predictions:** 8-15 bp overnight. Doubt it if followers' closing prints already incorporate the move (auction price discovery is good).
- **Closest known effect:** none specific. New: uses the close as the moment when catch-up is mechanically interrupted.
- **Priority:** A — auction-to-auction costs make even a small edge viable.

#### LL21 · `afterhours_leader_move_peer_open` — large after-hours moves of big names and their peers' next day
- **Thesis:** A big name's after-hours move (earnings, guidance, a deal) is seen by everyone, but peers barely trade after hours. Peers' opening auction absorbs the news in one print set by overnight orders; if those orders under-react (inattention) peers drift from the open, if they over-react (sympathy) peers fade.
- **Origin:** new (uses the after-hours bars, which daily studies lack).
- **Type · shape · horizon:** event · event-triggered · open to close (C)
- **Instruments and universe:** peers (`tnic3` top 10 and the SIC2 small tier) of any `L300` name with an after-hours move; sector-ETF hedged.
- **Inputs and timing:** mover's return from the official close to its last after-hours trade before 20:00 (bars with `regular = false`), requiring at least 30 after-hours bars; its pre-market move 04:00-09:25; peers' opening gap.
- **Rule:** trigger: mover's after-hours `|return| >= 4%`. At 09:25 compute the peer's expected gap = peer's 60-session beta to the mover × mover's close-to-09:25 move. Base case: enter `V2` at 09:35 in the mover's direction for peers whose gap is under half of expected; exit `MOC`.
- **Variants:** (a) the opposite side for peers whose gap exceeds 1.5× expected (fade); (b) exit 10:30, close, next close; (c) movers with versus without an item 2.02 8-K (earnings versus other news); (d) enter `MOO` blind (before seeing the gap) to test whether the opening print itself under-reacts. Expect the close exit on under-reactors.
- **Costs:** about 1 trigger per session in season, 5-10 peers; open-hour spread: needs 10-15 bp.
- **Predictions:** under-reactors +10-25 bp to the close; over-reactors -10-20 bp. Doubt it if the peer's gap size carries no information about the subsequent sign.
- **Closest known effect:** earnings information transfer (LL25 is the earnings-specific version). New: the after-hours price as the signal, and a gap-conditional sign.
- **Priority:** A — the after-hours bars give the size of the news before the peers can react.

#### LL22 · `premarket_leader_move_open_drift` — pre-market discovery in liquid names, opening drift in the rest
- **Thesis:** Between 08:00 and 09:25 only the most liquid names and the ETFs trade. Their pre-market moves relative to SPY reveal the sector and factor news of the day; names with no pre-market trading open on stale order books and adjust in the first 30-60 minutes.
- **Origin:** new (pre-market price discovery: Barclay and Hendershott 2003, from memory).
- **Type · shape · horizon:** lead-lag · cross-sectional at 09:35 · 30-60 min (H)
- **Instruments and universe:** followers = names with fewer than 5 pre-market bars today; leaders = sector ETFs and each industry's names with at least 30 pre-market bars.
- **Inputs and timing:** leaders' return from the previous close to their last trade before 09:25, minus beta × SPY's; follower's opening gap; the follower's no-news flag.
- **Rule:** at 09:35: expected_i = `b_i,industry` × the industry's pre-market residual move (liquid members and ETF); shortfall = expected - follower's SPY-residual gap. Trade the top and bottom decile of shortfall when the industry move `|z| >= 2`; `V2` at 09:35; exit 10:30.
- **Variants:** (a) exit 10:00, 10:30, close; (b) leaders = ETF only versus liquid members only; (c) entry 09:31, 09:35, 09:45. Expect the 10:30 exit.
- **Costs:** needs 12-20 bp (small names at the open); lever: 09:45 entry.
- **Predictions:** +8-15 bp; differs from LL8 by using the pre-market information of liquid *peers*, which catches industry news that the sector ETF dilutes. Doubt it if LL8's ETF gap subsumes it.
- **Closest known effect:** pre-market price discovery. New: cross-stock use.
- **Priority:** B — a close cousin of LL8; worth testing which leader set is better.

---

## B. Linked firms: events and moves travelling along economic links

#### LL23 · `preopen_earnings_peer_drift` — peers of a pre-open reporter drift through the day
- **Thesis:** 38% of earnings releases arrive before 09:30. The reporter's own reaction is immediate; peers' opening prices reflect only part of the read-across, since analysts publish the industry implications during the morning and the conference call (usually 08:30-11:00) adds detail. Peers then drift in the direction of the reporter's reaction.
- **Origin:** adapted from Foster (1981) and Ramnath (2002) (intra-industry information transfer), from memory; intraday timing new.
- **Type · shape · horizon:** event · event-triggered · 09:45 to close (C)
- **Instruments and universe:** top 10 `tnic3` peers (SIC3 where TNIC is missing) of each reporter, excluding peers that report within ±1 session; hedged with the sector ETF.
- **Inputs and timing:** item 2.02 8-K `accepted` between the previous 16:00 and 09:25 (plus the Benzinga calendar for releases whose 8-K comes later); reporter's return from the previous close to 09:45 minus beta × sector ETF; peer's residual over the same span.
- **Rule:** at 09:45: for each reporter with residual reaction `|z_daily| >= 2`, signal for peer j = sum over reporters of `w_ij × reaction_i`. Long peers with a signal in the top quintile, short the bottom quintile, restricted to peers whose own residual so far is under half of `beta_ji × reaction_i` (60-session daily beta of j on i). Enter `V2` at 09:45, exit `MOC`.
- **Variants:** (a) entry 09:35, 09:45, 10:30, 12:00 (after most calls); (b) exit close, next close, 3 sessions; (c) reporter larger than the peer only; (d) peers by `tnic3`, SIC, named competitors, co-mention; (e) all peers regardless of how much they have already moved. Expect (c) with a 09:45 entry and close exit: a larger reporter carries the most read-across.
- **Costs:** 5-40 peer trades a day in season, none out of season; needs 8-12 bp in `L1000`; lever: `MOC` exit, liquid peers.
- **Predictions:** +10-20 bp to the close, more over 2-3 days for small peers. Stronger early in the earnings season (less is already known), for larger reporters and for low-attention peers. Doubt it if peers that already moved fully show the same drift (then it is plain momentum).
- **Closest known effect:** daily information transfer. New: timed to the minute, with an explicit under-reaction filter.
- **Priority:** A — a large event count (tens of thousands of peer-events) and a mechanism documented at daily frequency.

#### LL24 · `insession_earnings_peer_minutes` — releases during the session, traded through peers within minutes
- **Thesis:** About 7.5% of releases (roughly 10,000 in 2012-2023) arrive during the session, when peers are trading and can be bought seconds later. The reporter is often paused or gapping; peers are liquid and their response takes minutes because the release must be read.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · 2-60 min (H)
- **Instruments and universe:** top 5 `tnic3` peers and the industry's small tier; sector-ETF hedged.
- **Inputs and timing:** item 2.02 8-K `accepted` in 09:30-15:30 (+1 min); the Benzinga `earnings` channel article time as an alternative timestamp (use the earlier of the two); the reporter's price move from the minute before the earliest timestamp to `T`.
- **Rule:** `T` = the first minute, at least 3 minutes after the timestamp, at which the reporter's residual move since the timestamp reaches 5 sigma of its 15-minute moves (checked for up to 20 minutes). Enter peers `V2` at `T` in the same direction; exit at `T+45`, or `MOC` if later than 15:15.
- **Variants:** (a) wait 3, 5, 10 minutes; (b) exit 15, 45 min, close; (c) peers smaller than the reporter only; (d) sign by LL32's co-jump memory. Expect a 5-minute wait and a 45-minute exit.
- **Costs:** 2-4 events a session in season; needs 8-12 bp.
- **Predictions:** +8-15 bp; stronger when the reporter is large relative to its peers. A check: the reporter's price move must *follow* our timestamp; if most of its move precedes it, the press release went out earlier on a wire we lack and the test measures stale information — report the share of such cases.
- **Closest known effect:** as LL23. New: within-session, minute-level.
- **Priority:** B — fewer events and timestamp uncertainty, but the purest "trade the peer immediately" test.

#### LL25 · `afterclose_earnings_peer_open` — after-close reporters, peers traded from the next open
- **Thesis:** 54% of releases come after 16:00. By the next open the reporter's after-hours and pre-market trading has priced its own news; peers' opening prints under-react when the peer has little pre-market trading, and continue during the day.
- **Origin:** adapted from the information-transfer literature; uses after-hours bars.
- **Type · shape · horizon:** event · event-triggered · open to close (C)
- **Instruments and universe:** as LL23.
- **Inputs and timing:** item 2.02 8-K accepted 16:00-20:00 on `t-1` (or the Benzinga calendar time); reporter's return from the `t-1` close to its last trade before 09:25 on `t`; peers' opening gap (opening auction price).
- **Rule:** at 09:25 compute signal_j as in LL23 from reporters' close-to-09:25 reactions. Main: enter `MOO` on `t` (order placed 09:25, blind to the peer's gap), exit `MOC` on `t`. Second: enter `V2` at 09:35 only where the peer's gap is under half of expected.
- **Variants:** (a) `MOO` blind versus 09:35 conditional; (b) exit 10:30, close, next close; (c) reaction measured at 20:00 the evening before versus 09:25 (does the pre-market add?); (d) reporter larger than the peer only. Expect the 09:35 conditional entry to have the higher edge per trade and the `MOO` version the better cost.
- **Costs:** 10-60 peer trades a morning in season; `MOO` + `MOC` about 2-3 bp; needs 5 bp (auction version), 10-15 bp (09:35 version).
- **Predictions:** +5-12 bp open-to-close (auction version). Doubt it if the peer's open-to-close return is unrelated to the reporter's overnight reaction after controlling for the peer's own gap.
- **Closest known effect:** as LL23; this is the overnight-arrival half.
- **Priority:** A — the largest event set in the list, tradable entirely in auctions.

#### LL26 · `sympathy_gap_fade` — peers that gap too much on someone else's firm-specific news
- **Thesis:** Retail and momentum traders buy or dump "sympathy plays" at the open. When the trigger firm's news is firm-specific, or the peer link is superficial (same theme, different economics), the peer's gap is noise and fades during the session.
- **Origin:** new (Thomas and Zhang 2008 find daily overreaction to peers' earnings that corrects at the firm's own announcement, from memory).
- **Type · shape · horizon:** reversal · event-triggered · 09:35 to close (C)
- **Instruments and universe:** `L1000` no-news names with a gap, hedged with the sector ETF.
- **Inputs and timing:** peer j's SPY- and sector-residual opening gap `|z_daily| >= 2.5` with no news of its own; an identified trigger: some linked firm i (any graph) with news and a same-direction gap at least twice as large; link strength; optionally the LLM class of i's news (LL2).
- **Rule:** at 09:35 fade j's gap (`V2`), exit `MOC`, when the expected gap (beta of j on i × i's move) is less than half of j's actual gap, or the LLM says firm-specific.
- **Variants:** (a) no LLM, the link-strength rule only; (b) exit 10:30, close; (c) only when j's opening auction volume is below 2× normal (no real demand); (d) retail-heavy names only (high trailing `retail_volume_share`). Expect (d): sympathy gaps are a retail phenomenon.
- **Costs:** 3-10 a day; needs 12-18 bp at the open; lever: 09:45 entry.
- **Predictions:** reversal of 15-30 bp. Doubt it if large no-news gaps continue on average (information the news feed missed).
- **Closest known effect:** overreaction to peer earnings; gap fades. New: an explicit link-implied "fair" gap.
- **Priority:** A — the natural opposite of LL21 and LL25; together they answer "follow or fade" for peers.

#### LL27 · `pending_reporter_peer_signal` — firms yet to report, priced off those that have
- **Thesis:** In the days before a firm's own release, the cumulative reactions of its already-reported peers are the best public forecast of its surprise. If the market under-uses them, the firm drifts in that direction into its own release; if it over-uses them (Thomas and Zhang), the firm's own announcement reverses the borrowed move.
- **Origin:** Thomas and Zhang (2008) and Savor and Wilson (2016), from memory; the trade construction is new.
- **Type · shape · horizon:** event · event-triggered · 1-5 sessions (D)
- **Instruments and universe:** firms whose expected report date (same quarter last year + 364 days; the scheduled date is not point in time) is within 5 sessions; sector-ETF hedged.
- **Inputs and timing:** peers' announcement-window residual returns (close before to close after) for releases in the past 20 sessions, `tnic3`-weighted; the firm's own residual return on those days.
- **Rule:** daily at 15:44: borrowed_j = the firm's summed residual return on its peers' announcement days; peer_signal_j = weighted peers' reactions. Version U (under-reaction): long firms with a high peer_signal and low borrowed, `MOC`, exit at the last close before the expected date. Version O (overreaction): short high borrowed, entered `MOC` on the last session before the expected date, exit at the close after the announcement.
- **Variants:** (a) U versus O; (b) U held through the announcement; (c) late reporters only (last third of the season); (d) intraday entry right after each peer's release rather than daily. Expect O through the announcement and U up to the day before: both can hold at different horizons.
- **Costs:** a few names a day in season, in auctions: needs 5 bp plus event risk.
- **Predictions:** U: +15-30 bp pre-announcement; O: -20-40 bp at the announcement for high-borrowed names. Doubt both if the borrowed return has no relation to the firm's own announcement return.
- **Closest known effect:** as cited. New: uses expected dates and separates the two legs.
- **Priority:** B — multi-day and well motivated; expected-date estimation adds noise.

#### LL28 · `early_announcer_sector_etf` — the morning's reporters move their sector ETF all day
- **Thesis:** When several members of a sector report before the open with reactions of the same sign, the sector's cash-flow news is positive, but the sector ETF at 09:35 mainly reflects the reporters' own weights. The non-reporting members and the ETF drift the same way during the day.
- **Origin:** adapted from Savor and Wilson (2016) (announcers carry aggregate news) and Patton and Verardo (2012), from memory.
- **Type · shape · horizon:** event · time series on ETFs · 09:45 to close (C)
- **Instruments and universe:** the 22 sector and industry ETFs against SPY; also the equal-weighted non-reporting members.
- **Inputs and timing:** reporters since the previous close (item 2.02 8-Ks); their residual reactions to 09:45; estimated cap weights.
- **Rule:** at 09:45: score_s = sum over the sector's reporters of `sqrt(cap weight) × sign × min(|z_daily|, 5)`; require at least 3 reporters or one with a weight above 5%. If the score is in the top or bottom decile of its history, long or short the ETF versus SPY, `V2`, exit `MOC`.
- **Variants:** (a) trade the ETF versus the non-reporting members' basket; (b) exit close, next close; (c) breadth (share positive) versus the cap-weighted score; (d) the first two weeks of the season only (banks lead: KBE, KRE, XLF). Expect the non-reporting basket early in the season.
- **Costs:** ETF version needs 3-5 bp, about 100 trades a year; basket version 8-12 bp.
- **Predictions:** +5-10 bp ETF, +10-15 bp basket. Doubt it if ETF residual returns after 09:45 are unrelated to the score.
- **Closest known effect:** as cited (daily, market level). New: sector level, intraday.
- **Priority:** B — cheap to trade, modest sample.

#### LL29 · `customer_shock_supplier_intraday` — a customer's shock reaches its suppliers late
- **Thesis:** Customer-supplier links are less visible than industry membership; in monthly data suppliers respond to their customers' news with a delay. With intraday timestamps we can enter minutes after the customer's news instead of at the month end, capturing the whole drift.
- **Origin:** Cohen and Frazzini (2008); Menzly and Ozbas (2010), from memory; intraday entry new.
- **Type · shape · horizon:** lead-lag · event-triggered · same day to 5 sessions (D)
- **Instruments and universe:** suppliers from the `customer` graph (57-89 member suppliers a day: sparse but precise, weight = % of revenue) and the text `sc` graph (broader, noisier); hedged with the supplier's own sector ETF.
- **Inputs and timing:** customer event = an earnings release (LL23-LL25 timing) or a news-day residual move `|z_daily| >= 3`, measured at `T` in {09:45, 12:00, 15:44}; supplier's own residual move so far.
- **Rule:** on a customer event at `T`: long or short each supplier in the customer's direction, sized by revenue share × customer move, if the supplier has no news and has moved less than a quarter of (share × customer move). Enter `V2` at `T` (or `MOC` at 15:44); exit after 3 sessions at `MOC`.
- **Variants:** (a) exit same close, 1, 3, 5, 10 sessions; (b) `customer` graph only versus the `sc` text graph; (c) cross-industry pairs only (`x` suffix), where the link is least obvious; (d) customer earnings only. Expect cross-industry pairs from 10-K disclosures with a 3-session exit.
- **Costs:** 1-3 trades a day; a multi-day hold makes the spread minor: needs 8-10 bp.
- **Predictions:** +20-50 bp over 3 sessions for high revenue shares. Stronger for small, low-attention suppliers. Doubt it if the drift is complete by the first close (then only the same-day variant matters).
- **Closest known effect:** customer momentum (monthly). New: event-timed entry and a horizon scan from minutes to days.
- **Priority:** A — the best-documented economic-link effect, with a much better entry than the literature had.

#### LL30 · `supplier_shock_customer` — supply news flows downstream too
- **Thesis:** A supplier's guidance or shock (a chip maker's outlook, a parts shortage) carries news about its customers' volumes and costs. Customers are usually larger and more efficiently priced, so the effect should be weaker and faster than LL29 — but sign and speed are empirical.
- **Origin:** Menzly and Ozbas (2010), from memory.
- **Type · shape · horizon:** lead-lag · event-triggered · same day to 3 sessions (D)
- **Instruments and universe:** customers via the reversed `customer` graph and the `cs` text graph; sector-ETF hedged.
- **Inputs and timing:** as LL29 with roles reversed; the supplier's share of the customer's costs is unknown, so weight by the number of suppliers moving the same way.
- **Rule:** at `T` in {09:45, 15:44}: customer signal = mean residual reaction of its suppliers with events today; trade if at least 2 suppliers agree or one supplier's move `|z_daily| >= 4`. Enter `V2` or `MOC`, exit next `MOC`.
- **Variants:** (a) exit same close, 1, 3 sessions; (b) semiconductors → hardware and autos only (SMH members as suppliers); (c) sign flipped for cost shocks (supplier up on pricing power = customer margin down) using the LLM class. Expect (b).
- **Costs:** needs 6-8 bp (customers are liquid).
- **Predictions:** +5-15 bp; doubt it if the sign is unstable across industries (then only (c) can rescue it).
- **Closest known effect:** supplier-industry momentum (monthly).
- **Priority:** B — a weaker prior than LL29.

#### LL31 · `second_order_supply_links` — co-suppliers and co-customers
- **Thesis:** Two suppliers of the same customer share a demand source without being industry peers. When one moves on news about that demand, the other — in a different industry, covered by different analysts — reacts slowly.
- **Origin:** new (the `sib` and `cocust` graphs exist in our library).
- **Type · shape · horizon:** lead-lag · event-triggered · close to 3 sessions (D)
- **Instruments and universe:** `sib` (co-supplier) and `cocust` neighbours in different SIC2; sector-ETF hedged.
- **Inputs and timing:** event firm's news-day residual `|z_daily| >= 3` at 15:44; neighbour's residual so far.
- **Rule:** at 15:44, neighbours with no news and a small own move: trade `MOC` in the event firm's direction weighted by graph weight; exit after 3 sessions.
- **Variants:** (a) `sib` versus `cocust`; (b) hold 1, 3, 5 sessions; (c) only when the common hub also moved the same way; (d) intraday entry at 12:00. Expect `sib` with hub confirmation.
- **Costs:** needs 6-8 bp with auctions.
- **Predictions:** +10-25 bp over 3 sessions. Doubt it if co-suppliers' residual returns are uncorrelated on the hub's news days.
- **Closest known effect:** customer momentum; complicated-firm effects. New: second-degree links.
- **Priority:** B — an unpublished link type; coverage of the text graphs outside the top 1,000 is thin.

#### LL32 · `competitor_cojump_sign_memory` — learn each pair's sign from its own history
- **Thesis:** For some rival pairs bad news for one is good for the other (duopolies, market-share fights); for others it is contagion. The sign is stable per pair. Learn it from past co-movement on the event firm's news days and trade the peer immediately with that sign.
- **Origin:** new (contagion versus competitive effects: Lang and Stulz 1992, from memory).
- **Type · shape · horizon:** event · event-triggered · 15 min to close (C)
- **Instruments and universe:** named competitors (`comp` graph, the `mut` subset first) and `tnic3` top 5; sector-ETF hedged.
- **Inputs and timing:** for each ordered pair (i, j): the average of `sign(res_i) × res_j` on i's past news-shock days (`|z_daily| >= 3` with news, last 5 years, at least 6 events), known the day before. Today's trigger on i at `T`.
- **Rule:** when i has a news shock at `T` (30-minute residual `|z| >= 4` with news, or an earnings gap at 09:45): for each j whose pair-sign t-statistic is at least 2 in absolute value, trade j with the learned sign if j has not yet moved that way by half the historical ratio. `V2` at `T`; exit `MOC`.
- **Variants:** (a) exit 30 min, close, next close; (b) negative-sign pairs only (the unusual trade: buy the rival on bad news); (c) memory from daily versus intraday co-moves; (d) shrink pair estimates toward the industry-level sign. Expect (d); negative-sign pairs will be few but interesting.
- **Costs:** 1-3 a day; needs 8-12 bp.
- **Predictions:** +10-20 bp in the learned direction; negative-sign pairs +15-30 bp because the market's first reflex is contagion. Doubt it if learned signs do not persist out of sample.
- **Closest known effect:** competitive versus contagion effects in bankruptcies and earnings. New: pair-level, learned, intraday.
- **Priority:** A — a data-driven answer to the sign problem that LL2 answers with text; the two can be compared.

#### LL33 · `analyst_action_peer_spillover` — a rating change moves the industry next
- **Thesis:** When a broker downgrades or upgrades one firm, the reasoning is often about the industry, and the same analyst covers the peers. Peers under-react on the day because the note is about someone else.
- **Origin:** new at intraday; daily background in the recommendation-spillover literature (from memory).
- **Type · shape · horizon:** event · event-triggered · 09:45 to close, and 2 sessions (C)
- **Instruments and universe:** `tnic3` top 10 peers of the rated firm in `L1000`; sector-ETF hedged.
- **Inputs and timing:** Benzinga analyst action (`action` = ±1) with its publication time (most are pre-open, some intraday); the rated firm's residual reaction to `T`.
- **Rule:** `T` = 09:45 for pre-open actions, publication + 15 minutes for intraday ones. Trigger: the rated firm's residual reaction `|z_daily| >= 1.5` in the action's direction. Trade peers in that direction if their residual is within ±0.5 sigma; `V2`; exit `MOC`.
- **Variants:** (a) exit close, 2 sessions; (b) several brokers acting on the same industry within 5 sessions (a wave); (c) peers covered by the same broker (firms that broker has had items on in the last 2 years); (d) downgrades only (bad news travels slower). Expect (c): the same analyst will revise the peer next.
- **Costs:** 5-15 a day; needs 8-10 bp.
- **Predictions:** +5-12 bp same day, more over 2 sessions for (c). Doubt it if peer returns are unrelated to the rated firm's reaction beyond contemporaneous sector beta.
- **Closest known effect:** recommendation spillovers. New: timestamped, with a broker-coverage-based peer set.
- **Priority:** B — many events, modest expected effect; Benzinga's selection of reported actions is a caveat.

#### LL34 · `guidance_and_preannouncement_peer` — off-season guidance changes hit peers unprepared
- **Thesis:** A guidance cut or raise outside the earnings season arrives when nobody is modelling the industry; it is the most informative kind of peer news and the least anticipated. Peers should under-react more than to scheduled earnings.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · minutes to 2 sessions (D)
- **Instruments and universe:** `tnic3` peers; sector-ETF hedged.
- **Inputs and timing:** a Benzinga `guidance` channel article (time `published`) or an item 2.02 8-K outside the firm's usual window (more than 15 sessions from the expected date); the reporter's reaction.
- **Rule:** at `T` = publication + 10 min (or 09:45 if pre-open), reporter's residual `|z_daily| >= 3`: trade peers with no news in the same direction, `V2`, exit next `MOC`.
- **Variants:** (a) exit same close, next close, 3 sessions; (b) negative guidance only; (c) LLM: "does the stated reason apply to competitors?"; (d) peers ranked by similarity. Expect negative guidance with the LLM filter.
- **Costs:** under 1 a day; needs 8-10 bp.
- **Predictions:** +20-40 bp over one session for negative shared-cause cases. Doubt it if the effect merely equals LL23's (no off-season premium).
- **Closest known effect:** pre-announcement information transfer. New: off-season emphasis, intraday.
- **Priority:** B — a strong prior, a small sample.

#### LL35 · `takeover_rival_targets` — a bid re-rates the remaining targets
- **Thesis:** When a firm receives a bid at a large premium, small peers in the same niche are re-rated as potential next targets. The first-day peer reaction is partial because the buyer universe and the deal logic take time to analyse.
- **Origin:** Song and Walkling (2000) (rivals' abnormal returns around acquisitions), from memory; intraday entry new.
- **Type · shape · horizon:** event · event-triggered · same day to 5 sessions (D)
- **Instruments and universe:** the target's 10 closest `tnic3` peers with market cap between 0.3× and 3× the target's; sector-ETF hedged; long only.
- **Inputs and timing:** target identified by a jump of at least 15% versus the previous close with a Benzinga `m&a` article, an 8-K item 1.01 or a `merger_terms` row; `T` = max(article time + 5 min, 09:45).
- **Rule:** at `T`, buy peers whose own residual gain is under 2%; `V2`; exit after 5 sessions at `MOC`.
- **Variants:** (a) exit close, 2, 5, 10 sessions; (b) cash deals only; (c) industries with repeated deals in the last 2 years; (d) peers held by the same activists (shared-blockholder graph). Expect 5 sessions in consolidating industries (biotech, software, regional banks, energy).
- **Costs:** about 100-150 deals a year in the universe; needs 8 bp.
- **Predictions:** +30-60 bp over 5 sessions. Doubt it if peers' day-0 move fully reverses.
- **Closest known effect:** the acquisition-probability hypothesis. New: text-similarity peers and a timed entry.
- **Priority:** B — clear story, moderate sample.

#### LL36 · `biotech_readout_competitors` — trial and FDA news for one drug, traded in its competitors
- **Thesis:** A trial failure helps direct competitors in the indication (less competition) and hurts firms using the same mechanism (shared scientific risk). The market's first reflex moves the whole biotech group one way; sorting peers into "same mechanism" and "competing mechanism" gives a long-short that the reflex misprices.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · hours to 3 sessions (D)
- **Instruments and universe:** biotech and pharma (SIC 2834, 2836; XBI and IBB members) in the universe.
- **Inputs and timing:** the event firm's move of at least ±20% with a Benzinga article in the biotech or FDA channels; a language model reads the article and each candidate peer's latest 10-K business section (public long before): "Which indication and mechanism? Does this peer's lead programme (a) share the mechanism or target, (b) compete in the indication with a different mechanism, (c) neither?"
- **Rule:** at `T` = article + 15 min (or 09:45): on a failure, long class (b) and short class (a); on a success, the reverse; equal weight, XBI-hedged; exit after 2 sessions.
- **Variants:** (a) LLM classes versus plain `tnic3` similarity (which cannot sign the trade); (b) exit close, 2, 5 sessions; (c) large events only (±40%). Expect the LLM classes to matter.
- **Costs:** perhaps 50-100 events a year; biotech small caps are costly: needs 20-30 bp; the multi-day hold makes that acceptable.
- **Predictions:** +50-150 bp long-short over 2 sessions on large events. Doubt it if both classes move with the event firm equally.
- **Closest known effect:** none published in this form that I know of.
- **Priority:** B — ambitious and LLM-dependent; a high payoff if it works.

#### LL37 · `news_comention_spillover` — news about one firm, drift in the firms the press pairs it with
- **Thesis:** Firms repeatedly named together in articles are linked in readers' minds and often in economics (partners, rivals, holdings) even when no database links them. A news shock at one predicts the other's return over the following hours.
- **Origin:** Scherbina and Schlusche (2015) (co-mention links and cross-predictability), from memory.
- **Type · shape · horizon:** lead-lag · event-triggered · 30 min to next close (O)
- **Instruments and universe:** `news_bz` neighbours (trailing 12 months, `known` the session after the month end); sector-ETF hedged.
- **Inputs and timing:** the event firm's news-driven residual `|z| >= 4` over 30 minutes at `T`, where today's article does **not** tag the neighbour (if it does, the neighbour has news of its own).
- **Rule:** trade neighbours by PMI-weighted exposure in the event direction, `V2` at `T`, exit next `MOC`.
- **Variants:** (a) exit 60 min, close, next close; (b) cross-industry pairs only; (c) weight by `pmi` versus `share`; (d) neighbours tagged in today's article versus not (tagged ones should react at once, untagged later). Expect cross-industry pairs with a next-close exit.
- **Costs:** needs 8-10 bp.
- **Predictions:** +8-20 bp. Doubt it if the cross-industry subset shows nothing (then the graph is industry in disguise).
- **Closest known effect:** as cited (monthly and daily). New: intraday, with the tagged versus untagged split.
- **Priority:** B — good coverage (6-9 peers a name), unknown intraday speed.

#### LL38 · `shared_broker_coverage_graph` — peers defined by who covers them
- **Thesis:** Firms covered by the same analysts are linked by a common information channel; shared-coverage momentum subsumes many other link effects at monthly frequency. An approximate coverage graph can be built from the broker names in Benzinga's analyst items.
- **Origin:** Ali and Hirshleifer (2020), from memory; building the graph from news items is new.
- **Type · shape · horizon:** lead-lag · cross-sectional at 15:44 · to next close (O)
- **Instruments and universe:** `L1000` (coverage in Benzinga items is thin for small names).
- **Inputs and timing:** graph: for each pair, the number of brokers with an item on both firms in the trailing 24 months (known the previous session), normalised per firm. Signal: weighted residual return of connected firms from the previous close to 15:44.
- **Rule:** at 15:44 rank names by connected-firm residual return minus own residual return; long the top decile, short the bottom, `MOC`; exit next `MOC`.
- **Variants:** (a) connected-firm return alone versus minus own; (b) event form: on a connected firm's earnings gap, trade at 09:45; (c) hold 1, 3, 5 sessions; (d) exclude same-SIC3 pairs. Expect (b).
- **Costs:** a daily rebalance of about 200 names through auctions: needs 4-6 bp.
- **Predictions:** +3-8 bp a day in the daily form; larger in event form. Doubt it if the graph is too noisy: check that it overlaps `tnic3` by at least 30% in top-10 sets.
- **Closest known effect:** shared-analyst momentum (monthly). New: a home-made graph and a daily or intraday horizon.
- **Priority:** C — the graph is only a proxy (Benzinga reports a selection of brokers); the 2021 headline-format change adds noise.

#### LL39 · `common_owner_crash_contagion` — a holder's wounded position spills into its other positions
- **Thesis:** When a stock held in concentrated size by active funds collapses, those funds cut risk the same day, selling their other positions; those stocks dip for non-fundamental reasons and recover over the next days.
- **Origin:** adapted from Antón and Polk (2014) and Coval and Stafford (2007), from memory; intraday entry new.
- **Type · shape · horizon:** reversal · event-triggered · close to 3 sessions (D)
- **Instruments and universe:** stocks most connected to the crashed name through the `press` matrix (holder-portfolio exposure) among concentrated active filers; `L1000`; sector-ETF hedged.
- **Inputs and timing:** crash = a fall of at least 15% from the previous close at 14:00 in a stock where concentrated active filers held at least 10% of the shares at the last 13F known (47 or more days old); connected names' residual returns for the day to 15:44.
- **Rule:** at 15:44: among the 20 most connected names (no news), those with a day residual below -1 sigma are bought `MOC`; exit after 3 sessions. Optional first leg: short the connected names at 10:30 on a crash already visible at the open, cover `MOC` (the pressure leg).
- **Variants:** (a) reversal leg only versus pressure + reversal; (b) hold 1, 3, 5 sessions; (c) crash threshold 10%, 15%, 25%; (d) connection through shared 13D/G blockholders (fresher than 13F). Expect the reversal leg with a 3-session hold.
- **Costs:** perhaps 100-200 crash events a year, 3-8 trades each; needs 6-8 bp.
- **Predictions:** pressure leg -10-20 bp on the day; reversal +20-40 bp over 3 sessions. Doubt it if connected names do not underperform on the crash day (no pressure to reverse).
- **Closest known effect:** fire-sale contagion (quarterly), connected-stock comovement. New: a daily event with intraday timing; the famous single-fund blow-ups are the extreme case.
- **Priority:** B — a strong story; stale holdings data is the weak point.

#### LL40 · `activist_filing_sibling_drift` — a new 13D lifts the activist's other holdings
- **Thesis:** A new activist stake that jumps on filing raises the market's assessment of the activist's skill and resources; its other disclosed positions get attention and small inflows over the next sessions.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · same day to 5 sessions (D)
- **Instruments and universe:** other live 5% blocks of the same filer (holders with at most 100 live blocks); sector-ETF hedged; long only.
- **Inputs and timing:** `stake_13d` filing `accepted` (+1 min) during the session or since the previous close; target's residual jump of at least 5% at `T`; sibling list from the shared-blockholder table (known the previous session).
- **Rule:** at `T` = max(accepted + 15 min, 09:45) (or 15:44 for late filings, entering `MOC`): buy the siblings, weighted by the filer's stake percentage; exit after 5 sessions.
- **Variants:** (a) hold 1, 5, 10 sessions; (b) only filers with at least 3 earlier 13Ds (serial activists); (c) include 13D amendments with a jump. Expect serial activists.
- **Costs:** tens of events a year: needs 8 bp.
- **Predictions:** +20-50 bp over 5 sessions; honestly speculative. Doubt it if siblings' abnormal volume does not rise (no attention effect).
- **Closest known effect:** activism announcement returns (target only). New: siblings.
- **Priority:** C — small sample, speculative.

#### LL41 · `pseudo_conglomerate_intraday_lag` — multi-industry firms update last
- **Thesis:** A firm that behaves like a mix of industries is harder to value from any one industry's news; its price lags the mix of its component industries' moves.
- **Origin:** Cohen and Lou (2012) "Complicated firms", from memory; the daily and intraday form with return-based industry weights is new.
- **Type · shape · horizon:** lead-lag · cross-sectional at 15:44 · to next close (O)
- **Instruments and universe:** names whose pseudo-conglomerate weights (non-negative regression on SIC2 portfolios, rebuilt every 21 sessions) put less than 60% on any one industry; SPY-hedged.
- **Inputs and timing:** industry portfolio residual returns from the previous close to `T` (leave-one-out, pure-play members only); the firm's own residual return.
- **Rule:** at 15:44: implied_i = sum of weights × industry residual returns; gap = implied - own. Long the top decile of gap, short the bottom, `MOC`, exit next `MOC`.
- **Variants:** (a) decide at 12:00 and exit `MOC` (intraday catch-up) versus overnight; (b) hold 1, 3, 5 sessions; (c) only days when the component industries diverge strongly (dispersion of industry returns in the top third). Expect (c) with a 1-3 session hold.
- **Costs:** about 60 names a day through auctions: needs 4-6 bp.
- **Predictions:** +4-10 bp a day. Doubt it if pure-play firms show the same gap-closing (then it is industry reversal or momentum, not complexity).
- **Closest known effect:** as cited (monthly). New: daily and intraday, no segment data needed.
- **Priority:** B — a published effect at a horizon where it has not been tested.

#### LL42 · `technology_link_lag` — firms sharing technology, not products
- **Thesis:** Firms whose R&D text is similar share technology shocks even when they sell into different markets; investors organised by product industry miss the link.
- **Origin:** Lee, Sun, Wang and Zhang (2019) "Technological links and predictable returns", from memory (they use patents; we use the `rd` text graph).
- **Type · shape · horizon:** lead-lag · event-triggered · close to 3 sessions (D)
- **Instruments and universe:** `rx_sim` `rd` neighbours outside the source's SIC2; `L1000`; sector-ETF hedged.
- **Inputs and timing:** event firm's news-day residual `|z_daily| >= 3` at 15:44; neighbour's residual.
- **Rule:** at 15:44 trade the 10 nearest out-of-industry technology neighbours in the event direction, `MOC`; exit after 3 sessions.
- **Variants:** (a) hold 1, 3, 5 sessions; (b) `rd` versus `bus` out-of-industry; (c) earnings events only. Expect `rd`, 3 sessions.
- **Costs:** needs 5-6 bp.
- **Predictions:** +10-20 bp over 3 sessions. Doubt it if `rd` neighbours add nothing beyond `bus` neighbours.
- **Closest known effect:** as cited (monthly, patents).
- **Priority:** C — a proxy graph and a slow horizon; included for breadth of link types.

#### LL43 · `peer_group_horse_race` — which group definition makes the best residual
- **Thesis:** Every relative-value rule in this file needs a "group". The same residual-fade and residual-follow rules, run with different groups, tell us which definition captures common information best intraday: the best group leaves residuals that revert most cleanly when there is no news.
- **Origin:** new (a methodological thesis; Hoberg and Phillips 2016 show text industries beat SIC for monthly comparisons, from memory).
- **Type · shape · horizon:** relative value · cross-sectional · 60 min to close (C)
- **Instruments and universe:** `L1000`; long-short residual baskets.
- **Inputs and timing:** the group return for each name at `T` under: (1) SIC2, (2) SIC3/4, (3) sector ETF with beta, (4) `tnic3` top 10, (5) `rx_sim` `bus` top 10 (monthly), (6) the 10 most correlated names over the trailing 252 sessions, (7) the 10 most correlated on 5-minute residuals over the trailing 5 sessions, (8) the blend `graph.combined`.
- **Rule:** at 11:00 and 14:00: residual_i,g = own return since the open minus group g's weighted return; for no-news names with `|z| >= 2.5`, fade to the close (`V2` in, `MOC` out). Compare across g on the identical event set and on each g's own event set.
- **Variants:** (a) fade no-news versus follow news; (b) horizons 60 min, close, next close; (c) equal versus weight-proportional group returns. Expect (7) and (8) to give the cleanest reversal and (1) the worst.
- **Costs:** as LL51: needs 6-10 bp.
- **Predictions:** reversal per trade rises by 30-50% from SIC2 to the best group. Doubt the premise if all groups perform alike (then the residual is dominated by idiosyncratic noise whatever the group).
- **Closest known effect:** industry-relative reversal. New: an explicit comparison of intraday group definitions.
- **Priority:** A — cheap once LL51 exists, and its answer improves every other thesis here.

#### LL44 · `fast_cluster_leader` — today's cluster and today's leader
- **Thesis:** Themes come and go (reopening trades, rate-sensitive growth, a commodity squeeze). Clusters estimated from the last few days of 5-minute returns capture the grouping the market is using *now*; within such a cluster the name with the most volume and news today leads the rest.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · 15-60 min (H)
- **Instruments and universe:** `L1000`; clusters of 5-25 names from hierarchical clustering of trailing 5-session 5-minute SPY-residual correlations (previous session).
- **Inputs and timing:** today's leader per cluster at `T` = the member with the highest relative volume since the open among those with news, else the highest relative volume; its 15-minute residual move.
- **Rule:** when the leader's 15-minute SPY-residual `|z| >= 3.5`, trade the other members that have not moved (LL1's shortfall rule) in its direction, `V2`, exit +45 min; SPY-hedged.
- **Variants:** (a) cluster window 3, 5, 20 sessions; (b) cross-industry clusters only (those SIC cannot see); (c) exit 15, 45 min, close. Expect cross-industry clusters to add most beyond LL1.
- **Costs:** needs 8-12 bp.
- **Predictions:** +8-15 bp; stronger in thematic periods (2020-2021). Doubt it if cluster membership is unstable day to day (under 50% persistence).
- **Closest known effect:** statistical clustering for pairs. New: short-memory clusters with a leader defined by news and volume.
- **Priority:** B — addresses the brief's question on fast-updating groups directly.

#### LL45 · `retail_theme_leader_spillover` — the attention leader of a retail theme pulls its cluster
- **Thesis:** In retail-driven themes (electric vehicles, cannabis, crypto-linked, SPAC, "meme" names), buying spreads from the name in the headlines to related tickers as traders look for the "next one". The spillover takes tens of minutes and then reverses by the next day.
- **Origin:** new (attention-driven buying: Barber and Odean 2008, from memory).
- **Type · shape · horizon:** momentum · event-triggered · 15 min to close, then overnight reversal (C)
- **Instruments and universe:** retail-heavy names (trailing `retail_volume_share` in the top quintile), grouped by Benzinga co-mention among retail-heavy names and by channel (`cannabis` and similar thematic labels where present).
- **Inputs and timing:** leader = a group member up at least 8% since the open with relative volume of at least 5× at `T` (10:00-14:00); followers' moves; optionally per-5-minute retail order imbalance from a trades rebuild.
- **Rule:** at `T` buy followers up less than a quarter of the leader's move, `V2`, exit `MOC`; second leg: short at `MOC` the followers that rose at least 4% after `T`, cover next `MOC`.
- **Variants:** (a) follow leg only; (b) fade leg only; (c) up-moves only versus both signs; (d) confirm with retail net buying in the follower. Expect up-moves only, both legs, mostly 2020-2021.
- **Costs:** retail names have wide spreads and can be hard to borrow (fade leg): needs 20-30 bp.
- **Predictions:** follow +30-60 bp to the close; fade +30-50 bp to the next close. Doubt it if the effect exists only in 2021.
- **Closest known effect:** attention spillovers, retail herding. New: a cluster built from retail share and co-mentions.
- **Priority:** B — regime-dependent but large when present.

#### LL46 · `parent_subsidiary_stub_pairs` — listed parents and their listed stakes
- **Thesis:** When a listed company owns a large stake in another listed company (or two tracking stocks share assets), their prices are tied by arithmetic. Intraday the tie loosens: the larger, more liquid leg moves first, and the stub reverts.
- **Origin:** adapted from Mitchell, Pulvino and Stafford (2002) (negative stubs) and Lamont and Thaler (2003), from memory; intraday form new.
- **Type · shape · horizon:** relative value · time series on pairs · 30 min to 2 sessions (H)
- **Instruments and universe:** pairs found by (1) 13D/13G filings where the filer is itself a universe company holding at least 20%, (2) `tnic3` edges flagged `shared_text`, (3) two securities with different CIKs whose 60-session daily return correlation exceeds 0.9. Expect a few dozen pairs over the window.
- **Inputs and timing:** 5-minute log-price spread with the hedge ratio from stake value / parent cap (or a 60-session regression); spread z-score on a trailing 5-session window.
- **Rule:** enter when `|z| >= 2.5` and neither leg has news; long the cheap leg, short the rich one, `LMT` on the less liquid leg then `V2` on the other; exit at `|z| <= 0.5` or after 2 sessions.
- **Variants:** (a) lead-lag form: trade the stub leg on the liquid leg's last 15-minute move; (b) window 2, 5, 20 sessions; (c) divergences with news followed instead. Expect the lead-lag form in the less liquid leg.
- **Costs:** two legs: needs 8-12 bp.
- **Predictions:** +10-20 bp per round trip; a few trades a week. Doubt it if divergences mostly coincide with corporate actions we do not see.
- **Closest known effect:** stub arbitrage (weeks to months). New: intraday, with systematic pair discovery from filings.
- **Priority:** B — few pairs, but structural ties are the most reliable kind of relative value.

#### LL47 · `stock_merger_spread_intraday` — target versus acquirer × exchange ratio inside the day
- **Thesis:** In a stock-for-stock deal the target should track ratio × acquirer. Arbitrageurs keep the spread in line at the close; intraday, when the acquirer moves fast, the target lags by minutes.
- **Origin:** new (merger arbitrage: Mitchell and Pulvino 2001, from memory).
- **Type · shape · horizon:** lead-lag · time series on pairs · 5-60 min (H)
- **Instruments and universe:** deals in `merger_terms` (about 900 rows; the stock deals with a parsed exchange ratio), from the session after the 8-K until completion or break.
- **Inputs and timing:** the exchange ratio from the 8-K (public at `accepted`); 5-minute spread = target - ratio × acquirer (plus cash); trailing 5-session mean and deviation of the spread.
- **Rule:** when the acquirer's 15-minute move `|z| >= 3` and the spread deviates by at least 2.5 sigma from its 5-session mean without deal news: trade the target toward the mean (`LMT`), hedge with the acquirer; exit at the mean or +60 min.
- **Variants:** (a) fade any spread deviation versus only acquirer-led ones; (b) exit 30, 60 min, close; (c) exclude sessions with news on either party. Expect acquirer-led.
- **Costs:** needs 6-10 bp; borrow on acquirers in crowded deals can be dear.
- **Predictions:** +5-12 bp. Doubt it if deviations are mostly deal-news jumps (never fade those).
- **Closest known effect:** merger-arbitrage spread dynamics. New: the intraday lag.
- **Priority:** C — a narrow set of pairs; depends on parsed deal terms.

#### LL48 · `ticker_confusion_fade` — the wrong ticker moves
- **Thesis:** Big news on a famous company sometimes moves a small company with a similar ticker or name, as inattentive traders buy the wrong symbol. The move has no information and reverses within hours.
- **Origin:** Rashes (2001), from memory.
- **Type · shape · horizon:** reversal · event-triggered · 30 min to next close (O)
- **Instruments and universe:** small names (`S`) whose ticker differs by one character from, or whose name's first word equals that of, a name with a news shock; unhedged.
- **Inputs and timing:** confusable-pair list from the point-in-time ticker and name tables (previous session); the famous firm's shock at `T`; the small firm's same-direction abnormal move (`|z| >= 4`) and volume (5×) with no news of its own.
- **Rule:** at `T` fade the small firm's move, `LMT` then `V2`; exit next `MOC`.
- **Variants:** (a) exit close, next close; (b) ticker-distance versus name-prefix pairs; (c) only when the retail share of the small firm's volume spikes (needs intraday retail flow). Expect the next-close exit.
- **Costs:** a handful of events a year: needs 30 bp; irrelevant to capacity, relevant as a curiosity with a large per-trade edge.
- **Predictions:** reversal of 100-300 bp when it triggers. Doubt it if fewer than 30 events appear in 12 years.
- **Closest known effect:** as cited.
- **Priority:** C — a tiny sample; kept because each event is large and the test is cheap.

#### LL49 · `offering_window_peer_pressure` — one firm's offering warns of the neighbours'
- **Thesis:** In capital-hungry industries (biotech, small-cap energy, early-stage technology) an equity offering by one firm after a sector rally signals that the financing window is open; peers with short cash runways are likely to follow within days, and their prices weaken in anticipation and under the supply.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · 1-5 sessions (D)
- **Instruments and universe:** same-SIC3 peers with cash below 4 quarters of trailing burn (point-in-time fundamentals) and a shelf registration in the last 3 years; XBI- or sector-hedged; short only.
- **Inputs and timing:** an `offering` event (424B5 `accepted`; 58% arrive after the close) by a peer in the last 2 sessions; the sector ETF's 20-session return (a window-open proxy).
- **Rule:** at 15:44 on the first session that can see the filing: short qualifying peers `MOC` if the sector ETF's 20-session return is positive; cover after 5 sessions.
- **Variants:** (a) hold 2, 5, 10 sessions; (b) at least 2 offerings in the industry within 5 sessions; (c) without the cash filter. Expect (b) with the cash filter.
- **Costs:** small-cap shorts: borrow and spread, needs 20 bp over 5 sessions.
- **Predictions:** -30-60 bp over 5 sessions. Doubt it if peers' own offering probability does not rise after a neighbour's offering.
- **Closest known effect:** clustering of seasoned offerings and their announcement effects. New: a cross-firm anticipation trade.
- **Priority:** C — slow and short-side only; included for range.

#### LL50 · `short_squeeze_contagion` — a squeeze in one heavily shorted name spreads to the others
- **Thesis:** Short sellers run books of many crowded shorts. A violent squeeze in one forces risk reduction across the book: other high-short-interest names in the same sector are bought to cover in the following hours, then give the move back.
- **Origin:** new (January 2021 is the extreme case; smaller ones recur).
- **Type · shape · horizon:** momentum · event-triggered · 30 min to close, then 1-3 sessions of reversal (C)
- **Instruments and universe:** names in the top decile of short interest / shares outstanding (2018 on; before 2018 use the trailing 20-session short-volume share as a proxy), same sector as the squeezed name; SPY-hedged.
- **Inputs and timing:** squeeze trigger at `T`: a top-decile-short-interest name up at least 10% since the previous close with relative volume of at least 4×; peers' moves.
- **Rule:** at `T` (10:00-14:30) buy same-sector high-short-interest names up less than 2%, `V2`, exit `MOC`; second leg: short at `MOC` those that gained at least 3% after `T`, cover after 2 sessions.
- **Variants:** (a) cross-sector (all high-short names); (b) follow leg versus fade leg; (c) trigger 10%, 20%; (d) breadth trigger: the equal-weighted high-short basket outperforming SPY by 2 sigma by 11:00. Expect (d): breadth marks a real covering wave.
- **Costs:** crowded shorts are volatile, spreads 5-15 bp, borrow costly for the fade leg: needs 20 bp.
- **Predictions:** follow +20-40 bp, fade +20-40 bp. Doubt it if high-short names show no excess co-movement on trigger days.
- **Closest known effect:** short-squeeze episodes; crowded-trade unwinds. New: an intraday contagion trigger.
- **Priority:** B — concentrated in a few episodes, but those episodes are large.

---

## C. Relative value inside the day: residuals, pairs, baskets, rankings at chosen times

#### LL51 · `residual_reversal_no_news` — fade a no-news move away from the group
- **Thesis:** A stock that departs sharply from its sector within the hour with no news and ordinary volume has most likely been pushed by one large order. Liquidity providers who absorb it are paid by the reversion once the order ends.
- **Origin:** adapted from Lehmann (1990), Nagel (2012) and Da, Liu and Schaumburg (2014) (industry-relative reversal as the return to liquidity provision), from memory; the intraday event form is new.
- **Type · shape · horizon:** reversal · event-triggered · 30 min to close (C)
- **Instruments and universe:** `L1000`, sector-ETF hedged (or hedged with the best group from LL43).
- **Inputs and timing:** 30-minute residual return ending at `T`; relative volume over the window (versus the same window's 20-session median); no-news flag; no earnings within ±1 session.
- **Rule:** every 5 minutes 10:00-15:00: if residual `|z| >= 3.5`, relative volume under 3 and no news: fade. Enter `LMT` at the last price for 3 minutes, else `V2`; exit when half the move is retraced, or `MOC`; stop if the residual extends by another 2 sigma.
- **Variants:** (a) window 15, 30, 60 min; (b) exit 30 min, 60 min, close, next close; (c) z threshold 3, 3.5, 5; (d) with a stop versus without; (e) only names with a spread below 3 bp. Expect a 30-minute window, exit at the close, no stop (stops hurt mean-reversion rules).
- **Costs:** 20-60 events a day in `L1000`; needs 6-10 bp; lever: passive entry (the fade provides liquidity, so limit fills are natural) and the threshold.
- **Predictions:** +8-15 bp per trade; stronger at high VIX, in less liquid names, after the first hour. Doubt it if no-news moves continue as often as they revert (news we cannot see).
- **Closest known effect:** short-term reversal. New: intraday, residual to the sector, with timestamped news exclusion.
- **Priority:** A — the baseline relative-value rule; every other residual thesis is measured against it.

#### LL52 · `residual_continuation_on_news` — follow a residual move that has a reason
- **Thesis:** The same residual move with a fresh article or filing behind it is information being absorbed; news takes longer than a few minutes to be priced, more so for complex news and inattentive hours.
- **Origin:** adapted from Jiang, Li and Wang (2021) "Pervasive underreaction: evidence from high-frequency data" and Tetlock (2011), from memory.
- **Type · shape · horizon:** momentum · event-triggered · 30 min to next close (O)
- **Instruments and universe:** `L1000`, sector-ETF hedged.
- **Inputs and timing:** as LL51 plus a Benzinga article or 8-K timestamp inside `[T-30 min, T)`; article novelty (no article with the same channels for this ticker in the previous 5 sessions).
- **Rule:** residual `|z| >= 3.5` with news in the window: enter `V2` at `T` in the move's direction; exit `MOC` (or next `MOC`).
- **Variants:** (a) exit 60 min, close, next close; (b) novel versus repeat news; (c) an article arriving *after* the move started (the article explains a move: stale, expect reversal) versus before; (d) channel classes: `guidance`, `m&a`, `contracts` versus `movers` and `trading ideas` (the latter are written *because* the stock moved, so they mark attention, not news). Expect novel news published before the move, with exit at the close.
- **Costs:** 10-30 events a day; needs 6-10 bp.
- **Predictions:** +10-20 bp to the close. The `movers`-channel subset should show zero or negative continuation: a built-in falsification. Doubt it if continuation is the same with and without news.
- **Closest known effect:** intraday post-news drift. New: paired with LL51 on identical triggers, with the reverse-causality channel used as a control.
- **Priority:** A — the other half of the information-or-noise split.

#### LL53 · `volume_conditioned_residual` — volume tells whether a residual move is information
- **Thesis:** With no news feed at all, volume does the same sorting: a residual move on heavy volume reflects informed trading and continues; the same move on light volume is a liquidity gap and reverts.
- **Origin:** Llorente, Michaely, Saar and Wang (2002), from memory; intraday form new.
- **Type · shape · horizon:** other · cross-sectional at fixed times · 60 min to close (C)
- **Instruments and universe:** all 2,000 in two liquidity halves; sector-neutral long-short.
- **Inputs and timing:** residual return since the open and relative volume since the open, both at `T` in {11:00, 13:00, 14:30}.
- **Rule:** signal = `z_residual × (relative-volume rank - 0.5)` within sector (positive for big-volume movers, negative for low-volume movers); long the top decile, short the bottom; `V2`; exit `MOC`.
- **Variants:** (a) the two legs separately (follow high volume, fade low volume); (b) volume measured by trade count versus shares; (c) add the block-volume share (needs intraday trade features): blocks = institutions = information. Expect the fade-low-volume leg to be the more reliable.
- **Costs:** 3 rebalances a day at most; needs 6-10 bp (`L1000`), 15-25 bp (`S`).
- **Predictions:** +5-10 bp. Doubt it if the interaction term adds nothing beyond the residual alone.
- **Closest known effect:** volume-return dynamics (daily). New: intraday residuals.
- **Priority:** B — a robust secondary sort; extends LL51 and LL52 to the whole universe, where news coverage is thin.

#### LL54 · `intraday_sscore_vs_sector_etf` — Avellaneda-Lee at 5 minutes
- **Thesis:** A stock's cumulative residual against its sector ETF behaves like a mean-reverting process with a half-life of hours. Trading its standardised deviation (the s-score) at 5-minute resolution harvests reversion systematically, not only after large shocks.
- **Origin:** adapted from Avellaneda and Lee (2010), from memory (daily there).
- **Type · shape · horizon:** relative value · time series per stock · hours to 2 sessions (H)
- **Instruments and universe:** `L300` (frequent trading), each stock against its sector ETF.
- **Inputs and timing:** trailing 3 sessions of 5-minute returns (overnight gaps as one step, from adjusted daily returns across sessions); regression on the ETF; an Ornstein-Uhlenbeck fit on cumulative residuals; refit every 30 minutes.
- **Rule:** enter long at `s <= -2`, short at `s >= +2`, if the fitted half-life is under 1 session and there is no news today; exit at `|s| <= 0.5`; hard exit after 2 sessions. `V2` both ways; ETF hedge netted across names.
- **Variants:** (a) estimation window 1, 3, 10 sessions; (b) entry 1.5, 2, 2.5; (c) with drift adjustment (their "modified s-score"); (d) flat overnight (exit `MOC`); (e) volume-time instead of clock-time bars, as in their paper. Expect 3 sessions, entry 2.5, volume-time.
- **Costs:** about 100-200 round trips a day across 300 names; needs 4-5 bp; lever: a higher entry threshold, netting of ETF hedges, `LMT` entries.
- **Predictions:** +4-8 bp per round trip gross — marginal after costs unless entries are passive. Stronger at high VIX. Doubt it if fitted half-lives are unstable between consecutive windows.
- **Closest known effect:** as cited. New: intraday bars and news exclusion.
- **Priority:** B — a classic that must be on the list; the cost question decides it.

#### LL55 · `pca_residual_intraday` — statistical factors from 5-minute returns
- **Thesis:** Sector ETFs miss factors that move stocks intraday (momentum unwinds, rate sensitivity, retail themes). Residuals to the top principal components of recent 5-minute returns are purer idiosyncratic noise and should revert better.
- **Origin:** adapted from Avellaneda and Lee (2010) (PCA version), from memory.
- **Type · shape · horizon:** relative value · cross-sectional at fixed times · 60 min to close (C)
- **Instruments and universe:** `L1000`; dollar- and factor-neutral long-short.
- **Inputs and timing:** PCA (15 components) of the trailing 10 sessions of 5-minute returns (previous session); today's factor returns to `T` from the eigenportfolios; residual since the open.
- **Rule:** at 11:00, 13:00, 14:30: long the bottom decile of residual z, short the top decile, no-news names, `V2`, exit at the next rebalance or `MOC`.
- **Variants:** (a) 5, 15, 30 components; (b) PCA window 5, 10, 60 sessions; (c) residual over the last 60 minutes instead of since the open; (d) a risk-model alternative: sector plus style exposures. Expect 15 components with the 60-minute residual.
- **Costs:** 200 names × 3 a day: needs 6-10 bp; lever: one rebalance (14:30 → `MOC`).
- **Predictions:** +4-8 bp per trade. Doubt it if PCA residuals revert no better than sector-ETF residuals (LL51 at fixed times).
- **Closest known effect:** as cited.
- **Priority:** B — tests whether statistical groups beat economic ones (pairs with LL43).

#### LL56 · `dual_class_share_pairs` — two share classes of one company
- **Thesis:** Two classes of the same company (the universe keeps both) have near-identical cash flows; their intraday spread moves only on liquidity. One class is usually far more liquid and leads; the spread reverts within minutes to hours.
- **Origin:** new as an intraday rule (dual-class spreads are well known).
- **Type · shape · horizon:** relative value · time series on pairs · minutes to hours (H)
- **Instruments and universe:** all same-CIK pairs in the universe on the day (a few dozen: companies with voting and non-voting classes); market-neutral by construction.
- **Inputs and timing:** 1-minute last prices of both classes (both must have traded in the last 2 minutes); spread = log price ratio minus its trailing 5-session median; deviation scaled by its trailing 5-session median absolute deviation (MAD).
- **Rule:** when `|deviation| >= max(4 MAD, combined half-spreads + 2 bp)`: buy the cheap class and sell the rich one; `LMT` in the less liquid class at its last price for 2 minutes, then `V2` the other on a fill; exit at the median or `MOC`.
- **Variants:** (a) lead-lag only: trade the illiquid class toward the liquid class's last 1-minute move; (b) thresholds 3, 4, 6 MAD; (c) hold overnight when not converged; (d) exclude days around votes, conversions or buybacks that target one class (news flag). Expect (a), passive in the illiquid class.
- **Costs:** two legs; liquid classes cost about 2 bp a round trip, illiquid ones 5-15 bp: needs 6-15 bp depending on the pair.
- **Predictions:** +3-8 bp net per trade, several trades a day across pairs; small capacity but high reliability. Doubt it if minute-bar deviations are bid-ask bounce (check with quotes on a sample).
- **Closest known effect:** dual-class premium studies (slow). New: intraday reversion with passive entry.
- **Priority:** A — the most certain convergence in the list; a good first use of limit-order fill modelling.

#### LL57 · `cointegrated_pairs_intraday_entry` — daily pairs, intraday divergence
- **Thesis:** Pairs that are cointegrated on daily closes diverge and converge within the day far more often than across days. Entering on an intraday divergence that the daily relationship says is extreme gives more trades with shorter holds.
- **Origin:** adapted from Gatev, Goetzmann and Rouwenhorst (2006), from memory; intraday entry new.
- **Type · shape · horizon:** relative value · time series on pairs · hours to 3 sessions (H)
- **Instruments and universe:** within-SIC2 Engle-Granger pairs from the price-learned graph (rebuilt every 21 sessions, up to 5 per stock), both legs in `L1000`.
- **Inputs and timing:** hedge ratio and spread volatility from daily closes (previous session); today's spread at 5-minute resolution; no-news flags for both legs.
- **Rule:** enter when today's change in the spread since the previous close exceeds 2 daily spread sigmas and the level is beyond 1.5 sigma from its mean in the same direction, with no news on either leg; `V2`; exit at half reversion of today's change, else `MOC` on day 3.
- **Variants:** (a) exit same close only (pure intraday); (b) entry at fixed times (10:30, 14:00) versus any time; (c) news on one leg → skip, versus → trade the *other* leg as a follower (links to LL1); (d) pairs chosen by `tnic3` similarity plus correlation rather than cointegration tests. Expect (d), entry at any time, a 3-session cap.
- **Costs:** 10-30 pair trades a day; needs 8-12 bp per pair round trip.
- **Predictions:** +10-20 bp per pair trade. Doubt it if no-news divergences of this size are rare (most are news) — then the count collapses.
- **Closest known effect:** pairs trading (daily, weeks). New: an intraday trigger with news exclusion.
- **Priority:** B — standard, but the news filter and intraday timing are real improvements.

#### LL58 · `opening_dislocation_fade` — no-news opening prints out of line with the sector
- **Thesis:** The opening auction clears overnight retail and index orders in one print with little competition; a no-news stock that opens far from its sector-implied price has been moved by order imbalance, and the dislocation decays in the first 30-60 minutes.
- **Origin:** adapted from Berkman, Koch, Tuttle and Zhang (2012) (retail attention inflates opening prices), from memory; sector-relative form new.
- **Type · shape · horizon:** reversal · cross-sectional at 09:35 · 30-90 min (H)
- **Instruments and universe:** `L1000` no-news names; sector-ETF hedged.
- **Inputs and timing:** residual gap = opening auction price / previous close - `b_i` × sector ETF gap; `open_auction_volume` relative to its median; first-5-minute return.
- **Rule:** at 09:35: residual gap `|z_daily| >= 2.5`, no news, auction volume above 1.5× median (an imbalance really printed): fade; `V2` at 09:35; exit 10:30.
- **Variants:** (a) exit 10:00, 10:30, 12:00, close; (b) entry 09:31 versus 09:35; (c) only if the first 5 minutes already retrace (confirmation); (d) up-gaps only (retail buys at the open; a short-side fade). Expect up-gaps with a 10:30 exit.
- **Costs:** 10-30 a day; opening spreads: needs 10-14 bp.
- **Predictions:** +10-20 bp. Relation to LL8: LL8 follows *shortfalls* on thin auctions when the sector gapped; LL58 fades *excess* on heavy auctions. Doubt it if excess gaps on heavy auctions continue (institutional information).
- **Closest known effect:** overnight-return reversal at the open. New: sector-relative, with auction volume.
- **Priority:** A — frequent, simple, liquid names.

#### LL59 · `day_residual_moc_reversal` — the day's residual, traded at the close
- **Thesis:** The classic one-day industry-relative reversal, executed properly: decide at 15:44 on the day's residual, trade in the closing auction (no spread), hold overnight or one day. Splitting by news turns the news half into continuation.
- **Origin:** Da, Liu and Schaumburg (2014); Hameed and Mian (2015), from memory; the 15:44 decision with auction execution is ours.
- **Type · shape · horizon:** reversal · cross-sectional at 15:44 · overnight to 1 session (O)
- **Instruments and universe:** all 2,000 (auctions make small names affordable); industry-neutral.
- **Inputs and timing:** return from the previous close to 15:44 minus the industry's (SIC3, or the best LL43 group); today's news flag; relative volume to 15:44.
- **Rule:** at 15:44 rank the residual within industry; no-news names: long the bottom decile, short the top decile; news names: the opposite. `MOC` in; exit next `MOO` or next `MOC`.
- **Variants:** (a) exit `MOO` versus next `MOC` (is reversal an overnight or an intraday phenomenon?); (b) residual over the last 2 hours only versus the full day; (c) no-news leg only; (d) weight by 1/volatility; (e) residual versus statistical peers. Expect no-news names, the last-2-hours residual, next-`MOC` exit.
- **Costs:** about 400 names a day, auctions on both sides (2-3 bp) plus auction impact for small names: needs 4-6 bp.
- **Predictions:** +5-10 bp per name-day on the no-news leg, larger in `S`; the news leg +3-6 bp the other way. Doubt it if the effect is concentrated at the next open (bid-ask bounce in the closing prices of `S` names).
- **Closest known effect:** as cited. New: a timestamped news split and an intraday sub-window.
- **Priority:** A — high breadth, the cheapest execution, a known effect made cleaner.

#### LL60 · `stock_first_last_halfhour` — the first half hour predicts the last, relative to the industry
- **Thesis:** Institutions that start a large order at the open finish it into the close; day traders and option hedgers trade in the direction of the day's move near the end. So a stock's first-half-hour return relative to its industry predicts its last-half-hour relative return.
- **Origin:** Gao, Han, Li and Zhou (2018) (index level), from memory; the cross-sectional, industry-relative form is new.
- **Type · shape · horizon:** momentum · cross-sectional at 15:30 · 30 min (M)
- **Instruments and universe:** `L1000`; industry-neutral long-short.
- **Inputs and timing:** r1 = previous close to 10:00, residual to industry (includes the overnight gap, as in the paper); r12 = 15:00-15:30 residual; `ofi_tick_first30` (known at 10:00) as confirmation.
- **Rule:** at 15:30: long the top decile of r1, short the bottom decile; `V2` at 15:30; exit `MOC`.
- **Variants:** (a) r1 from the open instead of the previous close; (b) combine r1 with r12 (the paper's second predictor); (c) only when r1 and first-30-minute order flow agree; (d) only names with high first-half-hour volume; (e) enter at 15:00. Expect (c).
- **Costs:** 200 names once a day, exit in the auction, late-day spreads are the lowest: needs 3-5 bp.
- **Predictions:** +2-5 bp; small, but so is the cost. Doubt it if the cross-sectional slope is zero once the day's full residual to 15:30 is controlled.
- **Closest known effect:** intraday market momentum. New: in the cross-section.
- **Priority:** B — a thin edge that is very cheap to trade; a good ingredient for a combined model.

#### LL61 · `same_halfhour_periodicity` — yesterday's winners at 13:00 win again at 13:00
- **Thesis:** Stocks have persistent return patterns at fixed times of day, driven by institutions that trade the same names at the same clock times on successive days. A stock's relative return in a given half hour over past days predicts its relative return in that half hour today.
- **Origin:** Heston, Korajczyk and Sadka (2010), from memory.
- **Type · shape · horizon:** flow · cross-sectional every half hour · 30 min (M)
- **Instruments and universe:** `L300` (it must be cheap); market-neutral long-short.
- **Inputs and timing:** for half hour k: the mean market-residual return in the same half hour over the previous 1, 5, 20 sessions.
- **Rule:** just before each half hour, long the top decile and short the bottom decile of the 5-session same-interval mean; hold the half hour. Practical version: trade only the first interval (enter at the opening auction, exit 10:00) and the last (15:30 to `MOC`).
- **Variants:** (a) lookback 1, 5, 20, 40 sessions; (b) all 13 intervals versus the first and last only; (c) use it only to time entries of other signals (an execution overlay). Expect the last interval with a `MOC` exit, and (c).
- **Costs:** 13 rebalances a day is far too many: the paper's edge is about 1-3 bp per interval; it needs under 2 bp — only viable as an overlay or in auctions.
- **Predictions:** +1-3 bp per interval. Doubt it if absent after 2012 (execution algorithms randomise more now).
- **Closest known effect:** as cited (2001-2005 sample). New: a later sample; use as execution timing.
- **Priority:** C — real but tiny; valuable mainly as an overlay.

#### LL62 · `overnight_intraday_tug_of_war` — names that rise at night and fall by day
- **Thesis:** Different clienteles trade overnight and intraday. Stocks whose recent returns came overnight (retail and momentum demand at the open) keep earning overnight and losing intraday, and the reverse. The persistence is in the *components*, tradable through auctions.
- **Origin:** Lou, Polk and Skouras (2019), from memory.
- **Type · shape · horizon:** flow · cross-sectional daily · close-to-open and open-to-close (O)
- **Instruments and universe:** all 2,000; industry-neutral.
- **Inputs and timing:** trailing 20-session sums of overnight (close to opening auction) and intraday (open to close) residual returns, known at the previous close; decisions at 15:44 for the overnight leg and 09:25 for the intraday leg.
- **Rule:** overnight leg: `MOC` long the top decile of trailing overnight return, short the bottom; exit `MOO`. Intraday leg: `MOO` short the top decile of trailing overnight-minus-intraday, long the bottom; exit `MOC`.
- **Variants:** (a) lookback 5, 20, 60 sessions; (b) legs separately; (c) exclude earnings days; (d) retail-heavy names only. Expect 20 sessions, both legs, stronger in retail-heavy names.
- **Costs:** full turnover twice a day in auctions: about 2-3 bp per leg round trip plus impact; needs 4-5 bp.
- **Predictions:** +3-6 bp per leg per day gross, about break-even net in `L1000`, better where the component spreads are larger. Doubt it if the auction impact of our own orders exceeds 2 bp in small names.
- **Closest known effect:** as cited (monthly lookback). New: a short lookback and an auction-only implementation.
- **Priority:** B — strong published persistence; net viability depends on auction costs.

#### LL63 · `peer_relative_vwap_gap` — distance from VWAP, judged against peers
- **Thesis:** A stock trading well above its day VWAP while its peers sit at theirs has had buyers who are now in profit on average, and a VWAP-benchmarked seller who will lean on it; the peer-relative gap closes by the close.
- **Origin:** new.
- **Type · shape · horizon:** reversal · cross-sectional at 14:30 · to close (C)
- **Instruments and universe:** `L1000`; industry-neutral.
- **Inputs and timing:** VWAP from 09:30 to 14:30 (exact bar VWAP where available, the hlc3 approximation elsewhere — test on the exact subset first); gap = last price / VWAP - 1; peer median gap (SIC3); the gap residual z-scored by the stock's own history at 14:30.
- **Rule:** at 14:30: long the bottom decile, short the top decile of peer-relative gap among no-news names; `V2`; exit `MOC`.
- **Variants:** (a) time 13:00, 14:30, 15:30; (b) anchored at the open versus VWAP (is VWAP special?); (c) follow instead of fade for names with news; (d) exit next `MOO`. Expect 14:30 with a `MOC` exit.
- **Costs:** 200 names once a day: needs 4-6 bp.
- **Predictions:** +3-8 bp. Doubt it if the VWAP anchor does no better than the plain residual return since the open (LL51 at a fixed time).
- **Closest known effect:** VWAP reversion folklore; no paper I can cite.
- **Priority:** C — likely subsumed by LL51 and LL59; kept as a variant with a distinct anchor.

#### LL64 · `market_shock_beta_gap` — who over- and under-shot their beta in a fast market move
- **Thesis:** In a fast index move, liquid high-beta names overshoot (they are the hedging instruments and the stop-loss targets), while illiquid names undershoot (they have not traded). In the following hour the overshoot retraces and the undershoot completes.
- **Origin:** new.
- **Type · shape · horizon:** relative value · event-triggered · 30-90 min (H)
- **Instruments and universe:** all 2,000 by liquidity half; SPY-neutral.
- **Inputs and timing:** trigger: SPY 30-minute `|z| >= 3.5` ending at `T`; gap_i = the stock's move - beta × SPY move over the window; relative volume in the window.
- **Rule:** at `T`: within `L300`, fade the top and bottom decile of gap (overshooters) with relative volume above 2; within ranks 600-2,000, follow the beta-implied move for names in the lowest quintile of `|move| / |beta × SPY move|`. `V2`; exit +60 min.
- **Variants:** (a) the two legs separately; (b) down-shocks versus up-shocks (overshoot should be larger on the downside); (c) exit 30, 60 min, close; (d) betas estimated on shock windows only (tail betas). Expect the down-shock overshoot fade.
- **Costs:** 1-2 shocks a week; needs 6-10 bp (liquid leg), 15-25 bp (illiquid leg).
- **Predictions:** overshoot leg +8-15 bp; undershoot leg +10-20 bp gross. Doubt it if SPY itself keeps trending (then the "overshooters" were simply early) — condition on SPY's next-hour move when reading results.
- **Closest known effect:** intraday beta instability; liquidity-driven overreaction.
- **Priority:** B — a sparse trigger with a clear two-sided prediction.

#### LL65 · `etf_vs_member_basket` — a sector ETF against a synthetic basket of its members
- **Thesis:** A sector ETF and its basket are tied by arbitrage, but at minute level the ETF can lead (index-level flow) or lag (stock-level news in a heavyweight). The deviation between the ETF and a cap-weighted basket of its liquid members predicts which side moves next.
- **Origin:** adapted from Box, Davis, Evans and Lynch (2021) and Hasbrouck (2003), from memory.
- **Type · shape · horizon:** relative value · time series per ETF · 5-30 min (M)
- **Instruments and universe:** the 11 sector SPDRs plus SMH, KRE, XBI, XOP; trade the ETF (cheap) against SPY, not the basket.
- **Inputs and timing:** basket = estimated S&P 500 members in the sector with market-cap weights (previous session); basket return over 5 and 15 minutes from last trades; ETF return over the same window. **True holdings and weights are not in our data**: check the approximation by regressing ETF daily returns on the basket's (expect R2 above 0.98 for the SPDRs; equal-weighted ETFs such as XBI and XOP need equal weights).
- **Rule:** deviation = ETF return - basket return over 15 minutes, scaled by its history. If `|z| >= 3`: (i) if the deviation came from the basket side (one or two heavy members with news moved), trade the ETF toward the basket; (ii) if from the ETF side with volume, trade the laggard members toward the ETF (this is LL13). Exit when z < 1 or after 30 minutes.
- **Variants:** (a) ETF leg only; (b) top-10 holdings basket versus full; (c) 5-minute versus 15-minute window; (d) equal-weighted ETFs, whose baskets are the hardest to arbitrage. Expect (d).
- **Costs:** ETF legs 1-3 bp; needs 3-5 bp.
- **Predictions:** +2-5 bp per trade; the gap closes within minutes for SPDRs, more slowly for XBI, XOP, KRE. Doubt it if deviations at 1-minute bars are all stale-price artefacts in the basket.
- **Closest known effect:** ETF premium and discount arbitrage (needs NAV; we build a proxy).
- **Priority:** B — cheap instruments, but competitive and dependent on approximate weights.

#### LL66 · `etf_sibling_pairs` — near-duplicate ETFs against each other
- **Thesis:** Several of our ETFs hold overlapping baskets (KBE/KRE/XLF, XBI/IBB, XOP/XLE/OIH, SMH/XLK/QQQ, ITB/XHB, SPY/DIA, HYG/LQD). Flows hit one of a pair at a time; the spread reverts as arbitrageurs transmit them, and the more liquid one leads.
- **Origin:** new as a rule set (ETF pair trading is common practice).
- **Type · shape · horizon:** relative value · time series on pairs · 15 min to close (C)
- **Instruments and universe:** the ETF pairs above.
- **Inputs and timing:** hedge ratio from 60 sessions of 5-minute returns; intraday spread change since the previous close and over the last 30 minutes; z versus history.
- **Rule:** at any 5-minute mark 10:00-15:30: last-30-minute spread change `|z| >= 3`: fade; `V2` both legs; exit at half reversion or `MOC`.
- **Variants:** (a) fade versus lead-lag (trade the less liquid ETF toward the more liquid one's last move); (b) the 30-minute versus the since-close spread; (c) overnight hold; (d) skip days when a holdings difference explains the spread (a mega-cap in one but not the other has news). Expect the lead-lag form in KBE, OIH, XHB (the thin siblings) with skip rule (d).
- **Costs:** 3-8 bp per pair round trip; needs 6-10 bp.
- **Predictions:** +4-8 bp per trade, a few trades a week per pair. Doubt it if spread changes persist (composition differences carrying real information, e.g. regional versus money-centre banks).
- **Closest known effect:** ETF pairs.
- **Priority:** B — easy to test on 33 instruments with full history.

#### LL67 · `sector_residual_trend_intraday` — sector rotation persists through the day
- **Thesis:** Rotation between sectors is executed by large allocators over hours through ETFs and baskets. A sector ETF's residual to SPY by late morning tends to continue to the close.
- **Origin:** new at sector level (Gao et al. 2018 for the index; Baltussen, Da, Lammers and Martens 2021 on hedging-driven intraday momentum, from memory).
- **Type · shape · horizon:** momentum · cross-sectional (ETFs) at 11:30 · to close (C)
- **Instruments and universe:** the 11 SPDRs plus SMH, KRE, XBI, XOP, XRT, ITB, GDX, IYR; long-short, SPY-beta-neutral.
- **Inputs and timing:** each ETF's return from the previous close to 11:30 minus beta × SPY; its 20-session residual volatility for scaling.
- **Rule:** at 11:30: long the 3 highest z, short the 3 lowest; `V2`; exit `MOC`.
- **Variants:** (a) decide 10:00, 11:30, 13:00, 15:00; (b) from the open versus the previous close; (c) only when sector dispersion is in the top half; (d) a reversal variant at 15:44 → next open; (e) exit next `MOC`. Expect a 13:00 decision on high-dispersion days.
- **Costs:** 6 ETFs once a day, exit in the auction: needs 2-3 bp. Very cheap.
- **Predictions:** +3-6 bp per ETF-day. Doubt it if the sign flips between the first and second half of the sample.
- **Closest known effect:** index intraday momentum. New: the cross-section of sectors.
- **Priority:** A — almost free to trade, 12 years × 250 days of observations, and it underlies LL12.

#### LL68 · `sector_first_last_halfhour` — Gao et al. sector by sector
- **Thesis:** The index-level first-to-last half-hour effect should be stronger in sectors with heavy option and leveraged-product hedging (technology, financials, energy, biotech, gold miners) and absent in others.
- **Origin:** Gao, Han, Li and Zhou (2018) (who report some ETFs), from memory.
- **Type · shape · horizon:** momentum · time series per ETF · 15:30 to close (M)
- **Instruments and universe:** all 33 ETFs, each alone; and SPY-residual versions.
- **Inputs and timing:** r1 = previous close to 10:00; r12 = 15:00-15:30; both known at 15:30.
- **Rule:** at 15:30: position = sign(r1) if `|r1|` exceeds its 20-session median (optionally requiring sign(r12) to agree); `V2`; exit `MOC`.
- **Variants:** (a) raw versus SPY-residual; (b) with r12 agreement; (c) only on high-volume or high-volatility days; (d) TLT, HYG, GLD, USO (does it exist outside equities?). Expect raw, with agreement, on volatile days.
- **Costs:** under 2 bp for SPY, QQQ, IWM; 2-4 bp for others.
- **Predictions:** +3-8 bp per trade on signal days in SPY, QQQ, IWM; uncertain for sectors. Doubt it if absent after 2018.
- **Closest known effect:** as cited (sample to 2013).
- **Priority:** B — overlaps the timeseries lens; the sector cross-section is the new part.

#### LL69 · `relative_strength_on_market_down_days` — who holds up when everything falls
- **Thesis:** A stock that stays green, on volume, while its sector and the index fall hard is being accumulated by a buyer who does not care about the tape. That buyer is usually not finished at the close.
- **Origin:** new (practitioner lore on relative strength; no paper I can cite).
- **Type · shape · horizon:** momentum · cross-sectional at 15:44 on trigger days · 1-3 sessions (D)
- **Instruments and universe:** `L1000`; sector-neutral.
- **Inputs and timing:** trigger day: SPY down at least 1.5 daily sigmas at 15:44. Residual return (to the sector ETF, beta-adjusted) from the open to 15:44; relative volume; news flag; `ofi_tick_1530`.
- **Rule:** at 15:44 on trigger days: long no-news names with residual z in the top 5%, relative volume above 1.5 and a positive raw return; `MOC`; exit after 2 sessions. Mirror: short names that are red on strong up days.
- **Variants:** (a) no-news versus all; (b) hold 1, 2, 5 sessions; (c) require `ofi_tick_1530` positive (buying confirmed by signed flow); (d) the mirror only. Expect (c).
- **Costs:** about 20-40 trigger days a year, 20-50 names: needs 5-6 bp.
- **Predictions:** +15-30 bp over 2 sessions. This contradicts LL59's reversal on the same names: the flow confirmation and the market-shock condition are what should flip the sign. Doubt it if these names revert like any other residual winner.
- **Closest known effect:** residual momentum; institutional order persistence.
- **Priority:** B — a deliberate counter-hypothesis to reversal, on a narrow, interpretable set.

#### LL70 · `intraday_factor_momentum` — style factors trend within the day
- **Thesis:** Style rotations (value versus growth, momentum, low volatility, size) are executed as baskets over hours. A factor's return by midday predicts its return to the close; factors also have characteristic overnight and end-of-day signs.
- **Origin:** adapted from Lou, Polk and Skouras (2019) and Bogousslavsky (2021) "The cross-section of intraday and overnight returns", from memory.
- **Type · shape · horizon:** momentum · time series on factor baskets · midday to close (C)
- **Instruments and universe:** long-short decile baskets within `L1000` on 12-1 momentum, book-to-market, size, beta, idiosyncratic volatility, 1-month reversal and profitability (all known the previous session); sector-neutral.
- **Inputs and timing:** each factor basket's return from the previous close to 12:30, scaled by its 60-session half-day volatility.
- **Rule:** at 12:30: for factors with `|z| >= 1.5`, hold the factor basket in the direction of its morning move; `V2`; exit `MOC`. Net trades across factors before sending.
- **Variants:** (a) decide 11:00, 12:30, 14:00; (b) trade only the 30 names with the largest net target; (c) an unconditional end-of-day leg at 15:30 (Bogousslavsky: mispricing factors earn early in the day and give back in the last half hour); (d) exit next `MOO`. Expect (b) at 12:30.
- **Costs:** hundreds of names if run in full: needs 6-8 bp; lever (b).
- **Predictions:** +3-6 bp per basket-day when triggered. Doubt it if factor morning returns show no autocorrelation into the afternoon.
- **Closest known effect:** as cited; factor momentum (monthly). New: an intraday factor trend.
- **Priority:** B — also feeds the conditioner list (which factor is "in play" today).

#### LL71 · `crowded_factor_unwind_day` — detect a deleveraging by 11:00
- **Thesis:** When quantitative long-short books are cut (August 2007, and smaller episodes since), the standard factors lose together in the morning with unusually high cross-factor correlation, selling continues through the day and the next, then reverses sharply. Detecting the day early lets us trade with the unwind first and against it after.
- **Origin:** adapted from Khandani and Lo (2007, 2011), from memory.
- **Type · shape · horizon:** other · event-triggered (market-wide) · same day, then 2-5 sessions (D)
- **Instruments and universe:** a composite "consensus quant book": long-short on momentum, value, quality, low volatility and one-week reversal within `L1000`.
- **Inputs and timing:** the composite's return from the previous close to 11:00 versus its 250-session history at 11:00; the number of component factors with negative returns; SPY's move.
- **Rule:** trigger at 11:00 when the composite is below -3 sigma and at least 4 of 5 components are negative while SPY's move is under 1 sigma (not a market event). Leg 1: short the composite from 11:00 to `MOC`. Leg 2: at the first 15:44 at which the composite shows a positive day after the trigger, go long the composite `MOC` for 5 sessions.
- **Variants:** (a) thresholds 2.5, 3, 4; (b) leg 2 entered on day 2 unconditionally; (c) the reversal book alone (Khandani and Lo's contrarian strategy) as the detector. Expect leg 2 to matter more.
- **Costs:** a few episodes in 12 years: the sample is tiny; costs are irrelevant relative to the move sizes (100+ bp).
- **Predictions:** leg 1: -50-100 bp for the composite on the day; leg 2: +100-300 bp over 5 sessions. Doubt it if fewer than 8 trigger days exist — then keep it only as a risk-off conditioner for every reversal rule.
- **Closest known effect:** the August 2007 quant unwind.
- **Priority:** C — rare, but large, and a risk switch for the rest of the book.

#### LL72 · `beta_night_and_day` — high beta earns at night, low beta by day
- **Thesis:** The security market line slopes up overnight and down intraday: high-beta stocks outperform from close to open and underperform from open to close. A beta-sorted long-short that flips sign at the two auctions earns both.
- **Origin:** Hendershott, Livdan and Rösch (2020) "Asset pricing: a tale of night and day", from memory.
- **Type · shape · horizon:** calendar · cross-sectional daily · close-to-open and open-to-close (O)
- **Instruments and universe:** `L1000` beta quintiles, sector-neutral; or the ETF version: long IWM, XBI, SMH versus short XLU, XLP overnight, reversed intraday.
- **Inputs and timing:** trailing 252-session daily beta (previous session).
- **Rule:** `MOC`: long the top beta quintile, short the bottom (dollar-neutral, so net long market beta overnight); `MOO`: reverse; `MOC`: reverse again.
- **Variants:** (a) beta-neutralised with SPY (pure slope, no market exposure) versus dollar-neutral; (b) the ETF version only; (c) skip nights before 08:30 macro releases; (d) the overnight leg only. Expect the dollar-neutral overnight leg to carry the return (it embeds the overnight equity premium) and the beta-neutral version to be small.
- **Costs:** two full turnovers a day in auctions: needs 5 bp a day in total.
- **Predictions:** overnight leg +3-5 bp a night, intraday leg +2-4 bp a day, dollar-neutral. Doubt it if the beta-neutral version is zero — then it is just the overnight market premium, obtainable with SPY.
- **Closest known effect:** as cited.
- **Priority:** B — a strong published result; much of it is market beta, which must be separated.

#### LL73 · `correlation_breakdown_pairs` — a tight pair that stops co-moving today
- **Thesis:** Two names that normally move together minute by minute and decouple today without news on either are being separated by a one-sided flow in one of them. Convergence follows once the flow ends — and the leg with abnormal volume is the one that is wrong.
- **Origin:** new.
- **Type · shape · horizon:** relative value · event-triggered on pairs · to close or next close (O)
- **Instruments and universe:** pairs with a trailing 20-session 5-minute residual correlation above 0.6 (previous session), `L1000`.
- **Inputs and timing:** today's spread change since the open in units of its 20-session intraday sigma; each leg's relative volume; no-news flags.
- **Rule:** at 13:00 and 15:00: spread `|z| >= 3`, no news on both legs: trade the leg with the higher relative volume back toward the other (hedged with the other leg at half weight); `V2`; exit next `MOC`.
- **Variants:** (a) both legs equally; (b) the high-volume leg versus the low-volume leg (test which reverts); (c) exit same close; (d) pairs from `tnic3` ∩ correlation. Expect the high-volume leg.
- **Costs:** 10-20 a day; needs 6-10 bp.
- **Predictions:** +10-15 bp. Doubt it if the low-volume leg is the one that moves toward the high-volume leg (then volume marks information — a result that would itself rewrite LL53).
- **Closest known effect:** pairs trading with volume information.
- **Priority:** B — sharper than plain pairs: it says which leg to trade.

#### LL74 · `peer_confirmed_breakout` — a breakout is real when the peers break too
- **Thesis:** A single stock crossing its opening range or prior-day high is often a stop run. When a meaningful share of its industry does the same within the hour, the move is industry information and the remaining names follow; a lone breakout without peers fails more often.
- **Origin:** new.
- **Type · shape · horizon:** momentum · event-triggered · 60 min to close (C)
- **Instruments and universe:** `L1000`; hedged with SPY (not the sector, which is the signal).
- **Inputs and timing:** opening range = high and low of 09:30-10:00; breakout = a 5-minute close beyond the range; confirm_k(T) = share of the industry's members (SIC2, at least 12 names) that broke the same side in the last 60 minutes.
- **Rule:** (i) when confirm rises above 30% at `T`: buy the members that have not yet broken out but are within 0.3 sigma of their range edge, `V2`, exit `MOC`; (ii) lone breakouts (confirm under 5%, no news): fade, exit when price returns to the middle of the range or `MOC`.
- **Variants:** (a) opening range 15, 30, 60 min; (b) prior-day high and low instead; (c) confirm threshold 20%, 30%, 50%; (d) the legs separately. Expect leg (i) with a 30-minute range.
- **Costs:** needs 6-10 bp.
- **Predictions:** (i) +10-20 bp; (ii) +5-10 bp. Doubt it if confirmed breakouts do no better than unconfirmed ones.
- **Closest known effect:** opening-range breakout (single asset). New: cross-sectional confirmation as the filter and laggards as the trade.
- **Priority:** B — combines the timeseries lens's pattern with this lens's information.

#### LL75 · `best_sector_laggards_into_close` — the day's strongest sector and its stragglers at 15:30
- **Thesis:** In the last half hour, sector-level flows (leveraged and inverse sector products rebalancing in the direction of the day's move, momentum day traders) push the day's extreme sectors further; members that lagged their sector all day are bought as substitutes into the close.
- **Origin:** new (leveraged-ETF rebalancing: Cheng and Madhavan 2009, from memory, for the flow).
- **Type · shape · horizon:** momentum · cross-sectional at 15:30 · 30 min (M)
- **Instruments and universe:** sector ETFs with a day return `|z_daily| >= 2` at 15:30; their no-news members in the bottom third of residual performance for the day; hedged with SPY.
- **Inputs and timing:** ETF return from the previous close to 15:30; member residuals.
- **Rule:** at 15:30: for an up-sector, buy laggard members (residual z between -2 and -0.5); for a down-sector, short the members that fell least; `V2` at 15:30; exit `MOC`.
- **Variants:** (a) trade the ETF itself; (b) all members; (c) decide at 15:00; (d) only sectors with large leveraged products (technology, financials, energy, biotech, semis, gold miners). Expect the ETF itself in (d) sectors; the laggard leg is the speculative part.
- **Costs:** needs 3-5 bp (late day, auction exit).
- **Predictions:** ETF +3-6 bp; laggards +3-8 bp. Doubt it if laggards keep lagging (then LL59's reversal logic dominates at this horizon too).
- **Closest known effect:** end-of-day momentum from leveraged-ETF rebalancing.
- **Priority:** C — the sector leg overlaps the flows lens; the laggard leg is a guess.

#### LL76 · `fundamental_twin_divergence` — statistical twins outside the industry
- **Thesis:** Two firms with near-identical fundamentals, macro betas and style exposures but in different industries are priced by different analysts and traded by different desks. Their divergence on no-news days is noise that industry-relative rules cannot see.
- **Origin:** new (uses the fundamental-neighbour graph: about 73% of neighbours sit outside the SIC2).
- **Type · shape · horizon:** relative value · cross-sectional at 15:44 · overnight to 2 sessions (O)
- **Instruments and universe:** `L1000`; each stock against the weighted basket of its 10 nearest other-industry neighbours.
- **Inputs and timing:** the neighbour graph, rebuilt every 21 sessions (previous session); residual = own return since the previous close minus the neighbours', at 15:44, after removing the own-industry return.
- **Rule:** at 15:44: long the bottom decile, short the top decile of this double residual among no-news names; `MOC`; exit next `MOC`.
- **Variants:** (a) with versus without first removing the industry return; (b) hold overnight, 1, 2 sessions; (c) an intraday version 12:00 → `MOC`. Expect the double residual, 1 session.
- **Costs:** needs 4-6 bp (auctions).
- **Predictions:** +3-6 bp beyond LL59. Doubt it if it adds nothing once LL59's industry residual is controlled.
- **Closest known effect:** characteristic-matched reversal.
- **Priority:** C — incremental; tests whether a second, orthogonal peer set carries extra reversal.

#### LL77 · `resting_limit_residual_bands` — be the liquidity provider, with the sector as the fair-value anchor
- **Thesis:** Instead of waiting for a residual move and then crossing the spread to fade it, rest limit orders in no-news stocks at prices that are only reached if the stock diverges from its sector-implied value. Fills happen exactly when someone is paying for immediacy; the sector anchor protects against market-wide moves, the usual adverse selection of resting orders.
- **Origin:** new (market making around a reference price is standard practice; Hendershott and Menkveld 2014 on price pressures, from memory).
- **Type · shape · horizon:** liquidity provision · time series per stock, continuous · 30 min to close (C)
- **Instruments and universe:** ranks 200-1,000 (spreads of 2-5 bp, where immediacy is worth something); sector-ETF hedged on a fill.
- **Inputs and timing:** fair value_t = the previous 30-minute VWAP × (1 + `b_i` × the sector ETF's return since then), updated each minute; bands at ±k sigma of the 30-minute residual.
- **Rule:** each minute 10:00-15:15, for no-news names: rest a buy at fair × (1 - 2.5 sigma) and a sell at fair × (1 + 2.5 sigma), re-centred each minute. A fill is counted when the following minute's bar low (high) is strictly below (above) the limit. On a fill, hedge with the ETF (`V2`); exit with a resting order at fair value, or `MOC`.
- **Variants:** (a) k = 2, 2.5, 3.5; (b) cancel all orders for 30 minutes when news arrives or when SPY's 5-minute `|z| >= 3`; (c) fills judged from quotes instead of bars on a sample (the truth test); (d) exit at fair value versus at the opposite band. Expect k = 2.5 with (b).
- **Costs:** earns rather than pays the entry spread; an exit that crosses costs half a spread; adverse selection is the real cost. The post-fill reversion must exceed about 3 bp.
- **Predictions:** +5-10 bp per fill net of adverse selection, 30-80 fills a day. Doubt it if post-fill returns are negative on average (fills dominated by informed flow) even after the news and index-shock cancels.
- **Closest known effect:** electronic market making. New: slow (minute-level), sector-anchored, sized for $1M.
- **Priority:** A — the cost-smart form of LL51; if limit-fill modelling is built for anything, it should be for this.

---

## D. Dispersion, correlation and breadth

#### LL78 · `dispersion_regime_switch` — stock-picker days follow, macro days fade
- **Thesis:** On days when stocks move apart (high cross-sectional dispersion, low average correlation) residual moves are information and continue; on days when everything moves together (macro days) residual moves are noise around the common factor and revert. One morning measurement decides which residual rule to run in the afternoon.
- **Origin:** new (background: Connolly and Stivers 2003; Stivers and Sun 2010 on dispersion and momentum, from memory).
- **Type · shape · horizon:** other · cross-sectional at 12:00, regime-switched · to close (C)
- **Instruments and universe:** `L1000`; sector-neutral long-short on the morning residual.
- **Inputs and timing:** at 12:00: D = cross-sectional standard deviation of sector-residual returns since the open, divided by its 60-session median at 12:00; C = average pairwise correlation of 5-minute returns since the open among the 100 largest names (or the ratio of SPY variance to average stock variance).
- **Rule:** at 12:00: if D is in its top third and C in its bottom third → long the top decile of morning residuals, short the bottom (follow); if D is in its bottom third and C in its top third → the opposite (fade); else no trade. `V2`; exit `MOC`.
- **Variants:** (a) switch on D only, C only, both; (b) decision 11:00, 12:00, 13:30; (c) the regime from yesterday's values (known in advance, allows earlier entry); (d) exit next `MOO`. Expect both D and C at 12:00.
- **Costs:** about 200 names on roughly half the days: needs 6-10 bp.
- **Predictions:** +5-10 bp on each side of the switch; the unconditional morning-residual rule should be near zero. Doubt it if both regimes show the same sign.
- **Closest known effect:** dispersion as a state variable for momentum and reversal (monthly). New: an intraday switch.
- **Priority:** A — it converts the central ambiguity (follow or fade) into a testable regime rule, and gives the model its most important conditioner.

#### LL79 · `correlation_spike_rebound` — sold with the market, not because of anything
- **Thesis:** In an index-driven sell-off (futures and ETF selling), every stock is sold in proportion to its weight and beta. Stocks that had positive stock-specific news or strong residual strength before the sell-off are sold "for no reason" and recover their relative strength first.
- **Origin:** new.
- **Type · shape · horizon:** reversal · event-triggered (market-wide) · to close and next session (O)
- **Instruments and universe:** `L1000`; long-short, beta-neutral.
- **Inputs and timing:** trigger at `T`: SPY's 60-minute return below -3 sigma and the average pairwise 5-minute correlation of the top 100 names in that hour above its 95th percentile. Per stock: residual return from the previous close to `T-60 min` (pre-shock strength) and during the shock hour.
- **Rule:** at `T`: long names with pre-shock residual z of at least 1.5 (ideally with positive news today) whose shock-hour residual is negative (they gave back relative strength); short the mirror set (pre-shock losers that outperformed in the shock). `V2`; exit next `MOC`.
- **Variants:** (a) long leg only; (b) exit same close versus next close; (c) with versus without the news requirement; (d) up-shocks (short-covering rallies) mirrored. Expect the long leg after down-shocks, with news.
- **Costs:** 10-25 trigger days a year: needs 6-10 bp.
- **Predictions:** +20-40 bp to the next close. Doubt it if pre-shock winners keep underperforming after shocks (the momentum-crash pattern).
- **Closest known effect:** indiscriminate selling and subsequent dispersion; momentum crashes (the opposite prediction).
- **Priority:** B — sparse but large; opposite to the momentum-crash prior, so informative either way.

#### LL80 · `breadth_divergence_index_timing` — the index says up, most stocks say down
- **Thesis:** SPY is cap-weighted and can be held up by a few mega-caps while most stocks decline. Breadth is information about the common factor that the cap-weighted index has not yet shown: when breadth diverges from SPY, SPY (and even more IWM) moves toward breadth.
- **Origin:** new at intraday (breadth indicators are old practitioner tools; the equal- versus cap-weighted spread is the formal version).
- **Type · shape · horizon:** lead-lag · time series on ETFs · 60 min to close (C)
- **Instruments and universe:** SPY alone, or IWM or MDY against SPY (the pair expresses breadth cheaply).
- **Inputs and timing:** breadth_T = share of `L1000` names (traded in the last 5 minutes) above their open, and its 60-minute change; SPY's return over the same windows; a 60-session regression of breadth on SPY's return gives expected breadth; divergence = breadth - expected.
- **Rule:** at 11:00, 13:00, 14:30: if `|divergence z| >= 2`: trade SPY in the direction of the divergence (breadth weak → short SPY); or long IWM / short SPY when small-cap breadth is strong relative to IWM's price. `V2`; exit `MOC`.
- **Variants:** (a) SPY alone versus the IWM-SPY pair; (b) breadth from `L1000` versus `S`; (c) the 60-minute change in breadth versus its level; (d) advance-decline volume instead of count. Expect the change in breadth, SPY alone.
- **Costs:** under 2 bp; needs 2 bp.
- **Predictions:** +3-8 bp per signal. Doubt it if SPY leads breadth at all horizons (then breadth is just a lagging sum of stale small names: a useful negative result, see LL7).
- **Closest known effect:** equal-weight versus cap-weight spread reversion.
- **Priority:** B — cheap, and uses the full cross-section as a sensor.

#### LL81 · `megacap_leads_the_rest` — from a few heavy members to the index, then to everyone else
- **Thesis:** News about the largest companies moves the index mechanically; index arbitrage and basket hedging then transmit the index move to all other members whether or not the news concerns them. For true peers that is information; for the rest it is noise that reverts.
- **Origin:** new (the brief's question on the direction of flow; background: Ben-David et al. 2018).
- **Type · shape · horizon:** reversal · event-triggered · 30 min to close (C)
- **Instruments and universe:** `L1000` excluding the 10 largest names and their `tnic3` peers; trade the 30 highest-beta non-peers as a basket.
- **Inputs and timing:** megacap contribution_T = sum over the 10 largest names of estimated index weight × their 30-minute return in excess of the equal-weighted return of ranks 11-500; the non-peer basket's 30-minute return in excess of its beta × the same equal-weighted benchmark.
- **Rule:** when the megacap contribution over 30 minutes exceeds 3 sigma of its history (the index moved because of them) and the non-peer basket moved the same way by more than 1 sigma: fade the basket (`V2`), hedged with an opposite position in an equal-weighted basket of ranks 11-200 that excludes the traded names; exit `MOC`.
- **Variants:** (a) unhedged; (b) hedged with SPY plus an offsetting position in the moving mega-caps; (c) QQQ and the 5 largest Nasdaq names (higher concentration); (d) horizon 30, 60 min, close. Expect the QQQ version.
- **Costs:** 30 names plus a hedge basket: needs 6-8 bp.
- **Predictions:** +5-10 bp; the rest retraces about a third of the dragged move. Doubt it if non-peers do not co-move with mega-cap idiosyncratic shocks at all (then index arbitrage leaves no trace).
- **Closest known effect:** index-driven comovement. New: decomposing index moves into a mega-cap part and the rest in real time.
- **Priority:** B — interesting given index concentration (already high in 2020-2023); the hedge is fiddly.

#### LL82 · `sector_breadth_vs_etf` — cap-weighted sector up, most members down
- **Thesis:** LL80 one level down: when a sector ETF's move is carried by one or two heavyweights while the median member disagrees, either the heavyweights have firm news (the ETF is "wrong" for the sector and small members should not follow) or the small members are stale. News on the heavyweights tells which.
- **Origin:** new.
- **Type · shape · horizon:** relative value · cross-sectional (sectors) at 12:00 and 14:30 · to close (C)
- **Instruments and universe:** sector ETFs versus an equal-weighted basket of below-median-cap members; KRE, XBI, XOP excluded (already equal- or modified-weighted).
- **Inputs and timing:** ETF return since the previous close; equal-weighted member return; spread z; whether the top-3 weights have news today.
- **Rule:** at 12:00: spread `|z| >= 2`: if the heavyweights have no news → trade the member basket toward the ETF; if they have news → no trade. `V2`; exit `MOC`.
- **Variants:** (a) follow in both cases; (b) fade the ETF toward the members when there is no news; (c) decide at 14:30. Expect the no-news follow.
- **Costs:** a basket of 20-30 names: needs 8-12 bp.
- **Predictions:** +5-12 bp. Doubt it if the spread persists into the close in both news states.
- **Closest known effect:** equal- versus cap-weight sector spreads.
- **Priority:** C — narrower than LL13 and LL14, which cover the two cases with sharper triggers.

#### LL83 · `cojump_versus_lone_jump` — a jump shared by the sector is information, a lone jump is a liquidity hole
- **Thesis:** When several industry members jump in the same minute, a common piece of information has arrived and the names that jumped less will follow. A single-name 1-minute jump with no news and no companions is usually a large market order sweeping a thin book and reverts within minutes.
- **Origin:** adapted from the co-jump literature (Bollerslev, Law and Tauchen 2008; Gilder, Shackleton and Taylor 2014, from memory); the trade is new.
- **Type · shape · horizon:** other · event-triggered · 5-30 min (M)
- **Instruments and universe:** `L1000`; unhedged for the lone-jump fade (short horizon), sector-hedged for the co-jump follow.
- **Inputs and timing:** jump = a 1-minute return beyond 6× the stock's trailing median absolute 1-minute return at that time of day, with at least 3 trades in the bar; co-jump = at least 3 industry members (or 15% of the industry) jump the same way within 2 minutes; news flags.
- **Rule:** lone jump, no news: fade with `LMT` at the jump bar's close for 2 minutes, exit when half is retraced or after 15 minutes. Co-jump: buy the industry members that did not jump (moved under 20% of the average jump), `V2`, exit +30 min.
- **Variants:** (a) jump threshold 5×, 6×, 8×; (b) lone-jump fade with versus without a volume cap (very high volume = information); (c) co-jumps coinciding with SPY jumps removed; (d) exit 5, 15, 30 min. Expect the lone-jump fade at 8× with low relative volume.
- **Costs:** lone jumps: dozens a day; spreads widen after jumps (effective cost perhaps 2× normal): needs 10-15 bp. Co-jumps: a few a day: needs 8-12 bp.
- **Predictions:** lone-jump reversal of 15-30 bp out of a typical 60-100 bp jump; co-jump follow +8-15 bp. Doubt it if lone jumps continue (unseen news) as often as they revert.
- **Closest known effect:** jump reversal and liquidity shocks. New: the cross-section decides the sign.
- **Priority:** A — a crisp, minute-level discriminator between information and noise that needs no news feed.

#### LL84 · `failed_leader_follower_unwind` — when the leader's move fails, followers give back more
- **Thesis:** Followers that copied a leader's move did so on borrowed conviction. If the leader retraces most of its shock (the news was misread), followers are left with a move that has no foundation and nobody defending it; they unwind with a lag, as they followed with a lag.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered (second stage of LL1) · 15-60 min (H)
- **Instruments and universe:** followers that moved at least half of the beta-implied amount after an LL1 or LL13 trigger; sector-ETF hedged.
- **Inputs and timing:** the leader's price path after its shock; trigger when the leader has retraced at least 60% of the shock within 90 minutes; the follower's retained move.
- **Rule:** at the retrace time `T2`: fade followers that still retain more than 50% of the move they made; `V2`; exit +45 min or `MOC`.
- **Variants:** (a) retrace 50%, 60%, 80%; (b) exit 30 min, close; (c) apply to ETF-led moves (LL13). Expect 60% with a close exit.
- **Costs:** under 1 a day; needs 10-15 bp.
- **Predictions:** +10-20 bp. Doubt it if followers retain their moves (they had their own reasons).
- **Closest known effect:** none I know.
- **Priority:** B — a natural second-order test of whether follower moves are derivative.

---

## E. Cross-asset links: rates, credit, oil, gold, banks

#### LL85 · `tlt_shock_rate_sensitive_equities` — a bond move reaches rate-sensitive stocks late
- **Thesis:** Treasury futures (proxied by TLT) lead on rates news. Equity sectors with clear rate sensitivity — utilities, real estate, homebuilders (duration), banks (opposite sign, see LL86), high-multiple growth — reprice relative to SPY over the next 15-60 minutes because equity desks react to rates with a delay.
- **Origin:** new (cross-market linkages: Fleming, Kirby and Ostdiek 1998, from memory).
- **Type · shape · horizon:** lead-lag · event-triggered · 15-60 min (H)
- **Instruments and universe:** XLU, XLRE or IYR, ITB, XHB against SPY; and `L1000` stocks sorted by rate beta (LL19's definition), SPY-neutral.
- **Inputs and timing:** TLT's 15-minute return `|z| >= 3` at `T` (10:00-15:15) with SPY's `|z|` under 1.5 (a rates shock, not a risk shock); each instrument's intraday rate beta (slope of its 5-minute SPY-residual return on TLT's 5-minute return and 3 lags, trailing 120 sessions).
- **Rule:** at `T`: expected relative move = total (contemporaneous + lag) beta × TLT move; trade instruments whose realised relative move is under half of expected; `V2`; exit +45 min.
- **Variants:** (a) ETFs only versus stocks; (b) exit 15, 45 min, close; (c) any SPY state; (d) a sign-stability filter: only instruments whose 120-session beta has the same sign as its 500-session beta (the stock-bond relation flips with regimes: 2022-2023 versus 2012-2020). Expect ETFs with (d).
- **Costs:** the ETF version needs 3-5 bp; 2-4 triggers a week.
- **Predictions:** +4-10 bp. Stronger in 2022-2023, when rates dominated. Doubt it if the lag betas are zero (equities react within the same 5 minutes).
- **Closest known effect:** stock-bond intraday spillovers.
- **Priority:** A — liquid, frequent, a classic cross-asset channel with a clean lag test.

#### LL86 · `tlt_shock_banks` — yields and bank stocks
- **Thesis:** Bank margins rise with yields and curve steepness, so banks move against TLT; regional banks (KRE members), numerous and small, follow the large banks and the rate move with a lag.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · 15-90 min (H)
- **Instruments and universe:** KRE and KBE versus XLF or SPY; individual regional banks (SIC 602x, ranks 500-2,000) versus KRE.
- **Inputs and timing:** as LL85; additionally the residual move of a basket of the 6 largest banks.
- **Rule:** on a TLT shock at `T`: trade KRE versus SPY by its total rate beta if it has under-reacted; then, 15 minutes later, trade regional banks whose move is under half of `b_i` × KRE's move; exit +60 min.
- **Variants:** (a) KRE leg only; (b) members leg only; (c) trigger on the large-bank basket instead of TLT (bank-specific news); (d) exit at the close. Expect (c) for the members leg.
- **Costs:** KRE 2-3 bp; regional banks 10-20 bp.
- **Predictions:** KRE +4-8 bp; members +10-15 bp gross. Doubt it if the rate beta of banks flips sign in stress (it does: in March 2023 falling yields came with falling banks) — handle with LL101's regime.
- **Closest known effect:** bank stock rate sensitivity (daily).
- **Priority:** B — a specific, populous follower group (hundreds of regional banks).

#### LL87 · `hyg_leads_small_caps` — credit moves first on the way down
- **Thesis:** High-yield credit and small-cap equity are claims on the same weak balance sheets. On stress days informed selling may appear in credit instruments first; HYG's move relative to its usual relation with SPY and TLT would then predict IWM's relative move over the next hour and into the next day.
- **Origin:** new at intraday (credit-equity lead-lag: Acharya and Johnson 2007 for CDS, from memory; cash bonds usually lag stocks, which is why the sign of this test is open).
- **Type · shape · horizon:** lead-lag · time series · 30 min to next close (O)
- **Instruments and universe:** IWM versus SPY; and a basket of high-leverage small caps versus low-leverage ones.
- **Inputs and timing:** HYG residual = HYG's 30-minute return - a × SPY - b × TLT (60-session coefficients); z at `T`.
- **Rule:** when the HYG residual `z <= -3` (credit weak for no equity or rates reason): short IWM / long SPY, `V2`, exit next `MOC`. Mirror for `z >= 3` at half size.
- **Variants:** (a) exit 60 min, close, next close; (b) an LQD residual to TLT as the investment-grade version; (c) down only; (d) the reverse test: the IWM residual predicting HYG (stocks lead bonds). Expect down only with a next-close exit; and expect (d) to be at least as strong — in which case trade HYG on IWM.
- **Costs:** 2-3 bp; needs 3 bp. HYG is an ETF whose own price can deviate from bond values; that deviation is part of the signal.
- **Predictions:** -5-10 bp for IWM minus SPY after negative credit residuals. Doubt it if HYG residual shocks revert without any equity move (ETF-specific flow).
- **Closest known effect:** stocks lead bonds (Downing, Underwood and Xing 2009, from memory). New: ETF-based, asymmetric, intraday.
- **Priority:** B — an open sign, a cheap test, economically important.

#### LL88 · `late_credit_weakness_next_gap` — a soft credit close warns of the next morning
- **Thesis:** Credit ETFs see end-of-day institutional de-risking that equity closes, propped by closing-auction index flows, do not yet show. HYG's relative weakness in the last 90 minutes predicts the equity overnight gap.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · time series daily at 15:44 · overnight (O)
- **Instruments and universe:** SPY and IWM, `MOC` to next `MOO` or 10:30.
- **Inputs and timing:** the HYG residual (as LL87) over 14:15-15:44; SPY's return in the same window.
- **Rule:** at 15:44: if the HYG residual z is at most -2, sell SPY or IWM `MOC` and buy back at the next `MOO`; if at least +2, buy.
- **Variants:** (a) exit `MOO`, 10:30, next `MOC`; (b) IWM versus SPY; (c) combined with TLT's direction (flight-to-quality confirmation); (d) a high-leverage stock basket instead of the index. Expect IWM with a `MOO` exit.
- **Costs:** 1-2 bp; about 2 signals a month.
- **Predictions:** ±8-15 bp overnight. Doubt it with fewer than 200 signals or if the sign depends on one year.
- **Closest known effect:** none specific.
- **Priority:** C — speculative market timing with few signals, but nearly free to test.

#### LL89 · `credit_move_leverage_sort` — a credit move sorts stocks by leverage
- **Thesis:** When high-yield spreads move (HYG versus LQD and TLT), the equity of highly levered, low-coverage firms should move more than that of unlevered firms, beyond what market beta implies. The cross-sectional sorting takes longer than the index reaction.
- **Origin:** new (Merton-model logic; the distress-risk literature).
- **Type · shape · horizon:** lead-lag · cross-sectional on trigger · 60 min to next close (O)
- **Instruments and universe:** `L1000` non-financials; long-short by leverage within sector, beta-neutral.
- **Inputs and timing:** credit factor move = HYG - LQD return from the previous close to `T` (12:00 or 15:44), `|z_daily| >= 2`; leverage score = rank of net debt/EBITDA and interest coverage (point-in-time fundamentals), plus the stock's trailing beta to the credit factor.
- **Rule:** at `T`: expected_i = credit beta × credit move; trade the top and bottom decile of (expected - realised sector-residual return); `V2` or `MOC`; exit next `MOC`.
- **Variants:** (a) fundamental leverage versus estimated credit beta; (b) `T` = 12:00 versus 15:44; (c) widening only. Expect estimated credit beta, 15:44, widening.
- **Costs:** needs 5-6 bp with auctions; about 40-50 trigger days a year.
- **Predictions:** +10-20 bp long-short. Doubt it if realised moves already match expected by `T`.
- **Closest known effect:** equity-credit integration.
- **Priority:** B — a cross-section the equity-only lenses cannot see.

#### LL90 · `uso_shock_energy_lag` — crude moves, energy equities follow in order of size
- **Thesis:** Crude oil futures (USO as proxy) lead; XLE's integrated majors react in seconds, exploration and production names (XOP) and oil-service names (OIH) with higher oil beta and less liquidity take longer; small producers longest.
- **Origin:** new at intraday (oil and stock returns: Driesprong, Jacobsen and Maat 2008, from memory, at monthly horizon).
- **Type · shape · horizon:** lead-lag · event-triggered · 10-60 min (H)
- **Instruments and universe:** XOP and OIH versus XLE; energy stocks (SIC 13xx, 29xx) of ranks 300-2,000 versus XOP.
- **Inputs and timing:** USO's 10-minute return `|z| >= 3.5` at `T`; each stock's total oil beta (5-minute SPY-residual returns on USO with 3 lags, trailing 120 sessions).
- **Rule:** at `T`: trade names with a realised move under half of expected (total beta × USO move); `V2`; exit +30 min; hedge with XLE.
- **Variants:** (a) ETF legs only (XOP versus XLE); (b) exit 15, 30, 60 min; (c) only when USO's move holds for the first 5 minutes after `T` (no immediate reversal); (d) gas-weighted producers excluded. Expect small producers with a 30-minute exit.
- **Costs:** ETF 3-5 bp; small producers 15-25 bp. 3-5 triggers a week.
- **Predictions:** ETF +3-6 bp; stocks +10-20 bp gross. USO holds near-dated futures and tracks them tightly intraday, so it is a fair proxy.
- **Closest known effect:** as cited (monthly).
- **Priority:** A — a strong physical link, many small followers, frequent shocks.

#### LL91 · `eia_inventory_minute` — Wednesday 10:30, a scheduled oil shock
- **Thesis:** The weekly petroleum status report (Wednesday 10:30 ET; a day later in holiday weeks) moves crude within seconds. It is a scheduled, repeated, exogenous shock to one input: the cleanest natural experiment for how fast energy equities absorb oil news.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · calendar-triggered · 2-45 min (H)
- **Instruments and universe:** XOP, OIH, XLE, energy stocks; airlines and refiners for cross-effects (LL92).
- **Inputs and timing:** the release time (not in our macro calendar: it must be added; see Open questions); USO's return over 10:30-10:33.
- **Rule:** at 10:33 if USO's 3-minute `|z| >= 3`: trade XOP (and small producers with a shortfall) in USO's direction; `V2`; exit 11:15.
- **Variants:** (a) exit 10:45, 11:15, close; (b) entry 10:31, 10:33, 10:40; (c) the natural gas storage report (Thursday 10:30) for gas-weighted producers — no gas ETF in our data, so use the gas producers' own co-jump as the trigger (LL83). Expect the 10:33 entry and 11:15 exit.
- **Costs:** about 50 events a year, perhaps half qualifying: needs 4-6 bp (ETF).
- **Predictions:** +5-10 bp ETF, +10-20 bp small producers. Doubt it if XOP's reaction is complete within the first minute.
- **Closest known effect:** macro-announcement price discovery.
- **Priority:** B — few events, but an unusually clean design.

#### LL92 · `oil_shock_negative_beta_names` — the losers from higher oil react last
- **Thesis:** Everyone watches energy stocks when oil moves; fewer traders immediately adjust airlines, cruise lines, truckers, chemicals and packaging (the cost side). The negative-beta names lag the positive-beta ones.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · 30 min to close (C)
- **Instruments and universe:** `L1000` names with a significantly negative oil beta over the trailing 250 sessions (daily SPY-residual on USO), typically SIC 45xx (airlines), 44xx, 42xx and parts of 28xx; hedged with XLI or SPY.
- **Inputs and timing:** as LL90; beta sign stability across two consecutive years required.
- **Rule:** on a USO shock (15-minute `|z| >= 3.5`, or a day move at 12:00 of `|z_daily| >= 2`): trade negative-beta names with a shortfall; `V2`; exit `MOC`.
- **Variants:** (a) the intraday shock versus the day move at 12:00; (b) exit 60 min, close, next close; (c) airlines only. Expect the 12:00 day-move version held to the close.
- **Costs:** needs 6-8 bp.
- **Predictions:** +8-15 bp. Doubt it if negative oil betas are unstable (they weaken when oil and equities both trade on demand news — condition on the sign of the oil-SPY correlation).
- **Closest known effect:** industry oil sensitivities (monthly).
- **Priority:** B — the less-watched side of a well-watched shock.

#### LL93 · `gld_shock_gold_miners` — bullion to miners
- **Thesis:** Gold futures (GLD) lead; GDX follows with leverage of about 2-3; individual miners follow GDX. Miners also carry equity-market beta, so on days when SPY and GLD diverge, miners are torn and misprice more.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered and relative value · 10-60 min (H)
- **Instruments and universe:** GDX versus GLD and SPY; US-listed miners in the universe (few once foreign listings are excluded: possibly under 10 names) versus GDX.
- **Inputs and timing:** GLD's 10-minute `|z| >= 3.5`; GDX's 5-minute regression on GLD and SPY with lags (120 sessions).
- **Rule:** shock form: at `T` trade GDX toward expected if its realised move is under half; exit +30 min. Spread form: GDX's residual (to GLD and SPY) over 60 minutes `|z| >= 3` → fade; exit `MOC`.
- **Variants:** (a) shock versus spread form; (b) exit 15, 30 min, close; (c) the reverse lead (GDX → GLD); (d) overnight: GLD's move from 16:00 to 09:25 (pre-market bars) versus GDX's open. Expect the spread fade.
- **Costs:** GDX 2-3 bp, GLD 1 bp: needs 4-5 bp.
- **Predictions:** +3-8 bp. Doubt it if GDX's lagged GLD beta is zero.
- **Closest known effect:** miners' gold beta.
- **Priority:** B — few instruments, a clean link.

#### LL94 · `real_rate_shock_style_rotation` — bonds and gold together signal a real-rate move; growth and value follow
- **Thesis:** When TLT and GLD rise together and the move is not a risk-off episode (SPY flat or up), real yields have fallen: long-duration growth stocks should outperform value and financials. The style rotation in single stocks completes after the ETF-level move.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · 60 min to close (C)
- **Instruments and universe:** QQQ or XLK versus XLF or XLE as the ETF expression; `L1000` long-short on a duration score (low earnings yield, high sales growth, no dividends) within sector as the stock expression.
- **Inputs and timing:** real-rate proxy move = average of z(TLT 60-minute return) and z(GLD 60-minute return) when both have the same sign and each `|z| >= 1.5`; SPY `|z|` under 1.5.
- **Rule:** at `T` (hourly 10:30-14:30): trade the duration long-short in the implied direction if its realised move is under half of expected (beta of the long-short to the proxy, 250 sessions); `V2`; exit `MOC`.
- **Variants:** (a) ETF versus stock expression; (b) TLT alone (nominal) versus the TLT + GLD proxy; (c) exit 60 min, close, next close. Expect the stock expression to lag more and therefore pay more.
- **Costs:** ETF 2-3 bp; stocks 6-8 bp.
- **Predictions:** +4-8 bp ETF, +8-12 bp stocks. Doubt it if GLD adds nothing to TLT.
- **Closest known effect:** equity duration and rates (daily).
- **Priority:** B — a composite cross-asset signal that single-asset tests miss.

#### LL95 · `equities_lead_the_commodity` — do energy stocks know before oil?
- **Thesis:** The reverse direction: equity investors in producers aggregate demand information; on days when XOP's SPY-residual diverges strongly from USO, either the commodity catches up by the next session or the equities give in. Either result fixes the direction of information flow.
- **Origin:** new (some evidence that stock returns forecast commodity returns at longer horizons, from memory).
- **Type · shape · horizon:** lead-lag · time series daily at 15:44 · overnight to next close (O)
- **Instruments and universe:** USO; XOP versus XLE; the same test for GDX → GLD.
- **Inputs and timing:** divergence = XOP's SPY-residual day return to 15:44 - oil beta × USO's day return; z versus 120 sessions.
- **Rule:** at 15:44 if `|z| >= 2`: (i) trade USO toward XOP's implication (`MOC` → next `MOC`); (ii) alternatively trade XOP toward USO. Report both; they are mutually exclusive bets.
- **Variants:** (a) an intraday version at 12:00 → `MOC`; (b) GDX and GLD; (c) only when energy-sector breadth agrees with XOP. Expect (ii) intraday (equities converge to the commodity) and (i) weakly overnight.
- **Costs:** 2-4 bp.
- **Predictions:** small, ±5 bp either way; doubt everything here if neither leg predicts the other.
- **Closest known effect:** as noted.
- **Priority:** C — direction unknown; cheap to settle.

#### LL96 · `cross_asset_risk_score_beta_sort` — a midday risk-on/off reading, traded through the beta spread
- **Thesis:** A composite of non-equity signals (HYG versus LQD, TLT, GLD, USO) and equity internals (IWM versus SPY, XLY versus XLP, SMH versus XLU, KRE versus XLF) measures risk appetite more robustly than SPY's own move. When the composite is strong but the high-minus-low beta spread in stocks has not moved, the beta spread follows.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · time series on a long-short basket · midday to close (C)
- **Instruments and universe:** long-short beta quintiles in `L1000` (or IWM + SMH + XLY versus XLP + XLU as the ETF expression).
- **Inputs and timing:** each component's return from the previous close to 12:00 in z-units; composite = equal-weighted average with fixed signs; the beta-spread return over the same span; the regression gap.
- **Rule:** at 12:00: gap = expected beta-spread return given the composite - realised; if `|gap z| >= 1.5`, trade the beta spread toward closing the gap; `V2`; exit `MOC`.
- **Variants:** (a) composite from non-equity components only; (b) decide 10:30, 12:00, 14:00; (c) follow the composite outright (momentum) rather than the gap; (d) the ETF expression. Expect non-equity components with the ETF expression.
- **Costs:** ETF expression 3-4 bp.
- **Predictions:** +4-8 bp. Doubt it if the composite contains nothing beyond SPY's own return.
- **Closest known effect:** cross-asset risk-on/off indicators.
- **Priority:** B — a reusable conditioner as much as a rule.

#### LL97 · `banks_lead_on_stress_days` — when banks break, the market follows
- **Thesis:** Financial-system stress shows first in bank stocks (funding, credit). A sharp SPY-residual fall in KRE and KBE that the index ignores is followed by index weakness later in the day or the next.
- **Origin:** adapted from Hong, Torous and Valkanov (2007) "Do industries lead stock markets?" (financials among the leaders, monthly), from memory.
- **Type · shape · horizon:** lead-lag · event-triggered · 60 min to next close (O)
- **Instruments and universe:** SPY (short on signal), or IWM.
- **Inputs and timing:** KRE and KBE 60-minute SPY-residual return z; trigger: z at most -3 on both; TLT up as confirmation.
- **Rule:** at `T`: short SPY `V2`; exit next `MOC`. No mirror.
- **Variants:** (a) exit close versus next close; (b) with TLT confirmation; (c) XLF instead; (d) a mirror for bank strength. Expect (b) with a next-close exit.
- **Costs:** under 1 bp; maybe 10-20 signals a year, clustered in stress periods (2016, 2020, 2023).
- **Predictions:** -10-25 bp for SPY. Doubt it if signals cluster in fewer than 5 episodes — then it is anecdote.
- **Closest known effect:** as cited.
- **Priority:** C — episodic; kept as a tail-risk signal and conditioner.

#### LL98 · `semis_lead_tech` — semiconductors as the fast end of technology
- **Thesis:** Semiconductors are the most cyclical and most globally informed part of technology; their supply-chain news (orders, inventories, Asian suppliers overnight) arrives first. SMH's SPY-residual move leads the residual move of hardware and software names and of XLK or QQQ.
- **Origin:** new (industry lead-lag: Hong, Torous and Valkanov 2007; upstream-downstream: Menzly and Ozbas 2010, from memory).
- **Type · shape · horizon:** lead-lag · time series and cross-sectional · 30 min to close (C)
- **Instruments and universe:** XLK or QQQ versus SPY; hardware names (SIC 357x, 366x) that are customers of chip makers; SPY- or QQQ-hedged.
- **Inputs and timing:** SMH's SPY-residual return over 30 minutes and since the previous close; lag betas of the targets (120 sessions).
- **Rule:** hourly 10:30-14:30: if SMH's since-close residual `|z_daily| >= 2` and the target's residual is under half of expected: trade the target; `V2`; exit `MOC`.
- **Variants:** (a) the 30-minute shock form; (b) hardware customers versus software (a placebo: software should respond less); (c) an overnight form: SMH members' pre-market move → hardware names' drift from the open. Expect hardware customers in the since-close form.
- **Costs:** needs 4-8 bp.
- **Predictions:** +4-10 bp. Doubt it if software responds as much as hardware (then it is just technology beta).
- **Closest known effect:** upstream-industry momentum (monthly).
- **Priority:** B — a specific economic lead with a built-in placebo.

#### LL99 · `homebuilders_and_rates` — ITB and XHB against TLT, with scheduled inputs
- **Thesis:** Homebuilders are the equity most tied to long rates. Their response to TLT moves is quick at the ETF level but slow for small builders and building-products names; the weekly mortgage-rate survey (Thursday 12:00) and monthly housing data (08:30 and 10:00) add scheduled shocks.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · 30 min to close (C)
- **Instruments and universe:** ITB versus SPY; builders and building products (SIC 152x, 153x, 24xx, 5211) versus ITB.
- **Inputs and timing:** TLT's day move at `T`; ITB's residual; members' shortfall versus `b_i` × ITB; the release calendar for housing starts and new and existing home sales.
- **Rule:** when ITB's SPY-residual 30-minute `|z| >= 3` (whatever the cause): trade members with a shortfall; `V2`; exit `MOC`. And: when TLT's day move `|z_daily| >= 2` at 12:00 and ITB's residual is under half of its rate-beta-implied move: trade ITB versus SPY to the close.
- **Variants:** (a) members leg versus ETF leg; (b) housing-release days only; (c) exit 60 min versus close. Expect the members leg.
- **Costs:** ITB 3-4 bp; members 8-15 bp.
- **Predictions:** +5-12 bp. Doubt it if members lead ITB as often as they lag.
- **Closest known effect:** none specific.
- **Priority:** C — a narrow instance of LL13 plus LL85; included as a sector case with scheduled news.

#### LL100 · `premarket_cross_asset_open_drift` — the overnight macro move, finished after the open
- **Thesis:** By 09:25, TLT, GLD, USO, HYG and the index ETFs have traded on overnight and 08:30 news. Single stocks' opening prices reflect their market beta well but their sensitivity to rates, oil, gold and credit poorly. The cross-asset part of each stock's fair gap arrives during the first hour.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional at 09:35 · 30-90 min (H)
- **Instruments and universe:** `L1000`; long-short, SPY- and sector-neutral where possible.
- **Inputs and timing:** returns of TLT, USO, GLD, HYG from the previous 16:00 close to the last pre-market trade before 09:25 (require at least 20 pre-market bars each), minus their betas × SPY's; each stock's multi-factor daily betas (trailing 250 sessions of SPY-residual returns on the four ETFs' SPY-residual returns); the stock's own SPY-residual gap.
- **Rule:** on mornings when at least one cross-asset residual `|z_daily| >= 1.5` (typical after 08:30 releases): expected_i = sum of betas × moves; shortfall = expected - own residual gap; long the top decile, short the bottom decile of shortfall; `V2` at 09:35; exit 10:30.
- **Variants:** (a) exit 10:00, 10:30, close; (b) each factor alone; (c) restricted to 08:30 release days (CPI, payrolls, retail sales, PPI, claims); (d) `MOO` entry (blind) using the stock's own pre-market trades, where they exist, to estimate its gap. Expect (c) with a 10:30 exit.
- **Costs:** 200 names at the open is expensive: use the 40 largest shortfalls; needs 10-14 bp.
- **Predictions:** +8-15 bp. Stronger in 2022-2023 (a rates-driven market). Doubt it if open-to-10:30 returns are unrelated to the shortfall.
- **Closest known effect:** macro-announcement drift in the cross-section.
- **Priority:** A — uses pre-market ETF bars that daily research cannot; frequent on release days; clear mechanism.

#### LL101 · `stock_bond_regime_duration_stocks` — which way do stocks and bonds co-move this week?
- **Thesis:** When stocks and bonds fall together (a rate-shock regime), rate-sensitive equities are the transmission channel and under-react intraday; when bonds rise as stocks fall (a flight-to-quality regime), the same stocks are defensive. The sign of the recent intraday SPY-TLT correlation tells which playbook applies and fixes the sign of LL85, LL86 and LL94.
- **Origin:** new (stock-bond correlation regimes: Baele, Bekaert and Inghelbrecht 2010, from memory).
- **Type · shape · horizon:** other · conditioner tested as a rule · to close (C)
- **Instruments and universe:** XLU, XLRE, XLP versus SMH, XLY, KRE.
- **Inputs and timing:** rho = correlation of SPY and TLT 5-minute returns over the trailing 5-20 sessions (previous session); today's TLT move to 12:00.
- **Rule:** at 12:00 if TLT's `|z_daily| >= 1.5`: in the negative-rho regime (flight to quality), TLT up → long defensives versus cyclicals to the close; in the positive-rho regime (rate shock), TLT up → long long-duration growth and builders versus banks. `V2`; exit `MOC`.
- **Variants:** (a) rho window 5, 20, 60 sessions; (b) the regime from this morning's correlation; (c) a stock-level expression. Expect 20 sessions.
- **Costs:** 4-6 ETFs: needs 3 bp.
- **Predictions:** +4-8 bp conditional; the unconditional version should be near zero. Doubt it if the regime adds nothing.
- **Closest known effect:** stock-bond correlation regimes.
- **Priority:** B — primarily a conditioner that rescues the rate theses from sign flips.

#### LL102 · `etf_network_var` — all 33 ETFs predicting one another
- **Thesis:** Rather than guess which asset leads which, estimate a sparse vector autoregression of the 33 ETFs' 5-minute returns on each other's lags and trade the forecasts where they are large relative to costs. The cross-asset set is small enough to estimate well and cheap enough to trade.
- **Origin:** adapted from Chinco, Clark-Joseph and Ye (2019) and Rapach, Strauss and Zhou (2013) (lead-lag via LASSO), from memory.
- **Type · shape · horizon:** lead-lag · time series (multivariate) · 5-30 min (M)
- **Instruments and universe:** the 33 ETFs; SPY-hedged for equity ETFs.
- **Inputs and timing:** trailing 60 sessions of 5-minute returns; a LASSO or elastic-net VAR with 3 lags, re-estimated weekly; separate models for the open hour, midday and the close hour.
- **Rule:** every 5 minutes: forecast each ETF's next 15-minute return; trade when `|forecast|` exceeds 2× the ETF's round-trip cost; `V2`; exit after 15 minutes or on a sign flip; at most 6 positions.
- **Variants:** (a) horizon 5, 15, 30 min; (b) pooled versus time-of-day models; (c) adaptive (30-minute window, as in the LASSO paper) versus slow (60 sessions); (d) add the cross-sectional breadth and dispersion series as predictors. Expect slow, time-of-day models at 15 minutes.
- **Costs:** 10-30 trades a day at 1-4 bp each: needs forecasts of 4 bp or more, which will be rare.
- **Predictions:** out-of-sample R2 of 0.3-1% at 15 minutes; +1-3 bp net per trade in the thresholded tail. Doubt it if the selected lags change completely between estimation windows.
- **Closest known effect:** as cited.
- **Priority:** B — a systematic sweep over all cross-asset lead-lags; guards against missing a link nobody thought of.

#### LL103 · `sector_etfs_lead_the_index` — which sectors lead SPY inside the day
- **Thesis:** Some sectors carry information about the aggregate before it is visible in the index: financials and semis (the cycle), retail (the consumer), industrials, homebuilders (rates). Their SPY-residual moves predict SPY's subsequent move.
- **Origin:** Hong, Torous and Valkanov (2007), from memory (monthly); intraday form new.
- **Type · shape · horizon:** lead-lag · time series on SPY · 60 min to next open (O)
- **Instruments and universe:** SPY (or IWM).
- **Inputs and timing:** SPY-residual returns of XLF, KRE, SMH, XRT, XHB, XLI, XLY versus XLP and XLU from the previous close to `T`; a fixed-sign composite ("cyclical minus defensive residual").
- **Rule:** at 12:00 and 15:44: if the composite `|z_daily| >= 2`: trade SPY in its direction; `V2` (or `MOC`); exit `MOC` (or next `MOO`).
- **Variants:** (a) 12:00 → close versus 15:44 → next open; (b) single sectors; (c) weights learned by regression on a rolling 3-year window. Expect 15:44 → next open with fixed weights.
- **Costs:** under 1 bp.
- **Predictions:** +3-6 bp per signal. Doubt it if the composite is just SPY's own momentum in disguise (control for SPY's return).
- **Closest known effect:** as cited.
- **Priority:** C — market timing with a modest prior; nearly free to test alongside LL96.

---

## F. Order flow and volume as the thing that travels

#### LL104 · `industry_first30_flow` — the industry's opening order flow, excluding your own
- **Thesis:** Institutions rotating into an industry buy many of its names at once, starting at the open. The signed order flow of a stock's industry peers in the first half hour reveals that programme; the stock's own price has only partly responded by 10:00 if its own flow happened to be light.
- **Origin:** adapted from Hasbrouck and Seppi (2001) (common factors in order flow) and Cont, Cucuringu and Zhang (2023) (cross-impact of order-flow imbalance), from memory. Uses a field we already have.
- **Type · shape · horizon:** flow · cross-sectional at 10:00 · to close (C)
- **Instruments and universe:** all names with tick features (old top 1,000 now; top 2,000 once the download ends); industry-neutral variant and industry-timing variant.
- **Inputs and timing:** `ofi_tick_first30` (09:30-10:00, usable at 10:00) for every name; industry flow_i = dollar-volume-weighted mean over SIC3 peers excluding i; own flow; own and industry return to 10:00.
- **Rule:** at 10:00: (i) industry timing: long the industries in the top quintile of industry flow, short the bottom quintile (all members, or the sector ETF where one maps); (ii) within industry: long names whose own return to 10:00 is lowest relative to `b_i` × industry return in high-flow industries (laggards of a bought industry). `V2` at 10:00; exit `MOC`.
- **Variants:** (a) (i) versus (ii); (b) flow orthogonalised to the industry's 09:30-10:00 return (flow not yet in prices) versus raw; (c) exit 12:00, close, next open; (d) SIC2, SIC3, `tnic3`. Expect orthogonalised flow, variant (ii), close exit.
- **Costs:** once a day, 100-200 names, auction exit: needs 5-8 bp.
- **Predictions:** +4-10 bp. Doubt it if own flow subsumes peer flow.
- **Closest known effect:** cross-impact; order-flow commonality.
- **Priority:** A — available today from existing features, economically clear, one trade a day.

#### LL105 · `cross_impact_5min` — peers' order flow in the last minutes moves you next
- **Thesis:** At 5-minute resolution, the lagged order-flow imbalance of a stock's close peers predicts its next return beyond its own lagged flow: basket and pairs traders hit the liquid names first and the rest afterwards.
- **Origin:** Cont, Cucuringu and Zhang (2023), from memory (they use order-book imbalance on the top 100 names; we would use trade-signed flow on 1,000+).
- **Type · shape · horizon:** flow · cross-sectional every 15-30 min · 15-30 min (M)
- **Instruments and universe:** `L1000`.
- **Inputs and timing:** **new build**: per security and 5-minute bucket, tick-rule signed dollar volume / total dollar volume (continuous trades only). Peer flow = weighted mean over the 10 nearest peers (5-minute correlation graph or `tnic3`).
- **Rule:** every 30 minutes: signal = peer flow over the last 15 minutes minus own flow, both z-scored; long top 5%, short bottom 5% if `|signal|` exceeds a threshold; `V2`; hold 30 minutes.
- **Variants:** (a) peer set: industry, correlation, sector ETF's own flow; (b) hold 15, 30, 60 min; (c) flow from quotes (Lee-Ready) on a sample to check the tick rule; (d) aggregate flow of the whole market as a predictor (the paper finds market flow matters most). Expect (d) plus sector flow at 30 minutes.
- **Costs:** 50-100 trades a rebalance: needs 6-8 bp; lever: 3 rebalances a day.
- **Predictions:** +2-5 bp per 30 minutes; marginal after costs unless thresholded. Doubt it if the tick rule at 5 minutes is too noisy (check against the quote sample).
- **Closest known effect:** as cited.
- **Priority:** B — needs the intraday flow build, which several other theses share (LL45, LL106, LL108).

#### LL106 · `etf_flow_leads_members` — signed flow in 33 ETFs as a market-wide sensor
- **Thesis:** Aggressive buying in a sector ETF (trade-signed flow, block prints) precedes the transmission to members through creation baskets and hedging over the next 30-90 minutes. Building 5-minute flow features for only 33 ETFs is cheap and gives sector- and asset-level flow signals for everything else.
- **Origin:** new (Ben-David et al. 2018 for the channel).
- **Type · shape · horizon:** flow · time series per ETF and cross-sectional (sectors) · 30 min to close (C)
- **Instruments and universe:** sector ETFs versus SPY; members' laggard baskets.
- **Inputs and timing:** **new build for ETFs only**: 5-minute signed dollar volume, block share, trade count, TRF share. Flow z = cumulative signed flow since the open / its 60-session dispersion at that time.
- **Rule:** at 11:00 and 14:00: rank sector ETFs by SPY-flow-adjusted flow z; long the top 3, short the bottom 3 *when their price residual has not moved* (flow not in price: residual `|z|` under 0.5); `V2`; exit `MOC`. Member version: buy laggard members of the top-flow ETFs.
- **Variants:** (a) flow with versus without the price-not-moved condition; (b) ETF versus member version; (c) HYG/TLT/GLD flow as predictors for equities; (d) exit 60 min, close, next open. Expect ETF version with the condition.
- **Costs:** ETF 2-3 bp.
- **Predictions:** +3-6 bp. Doubt it if signed ETF flow is uninformative once price is controlled (ETF trades are mostly arbitrage and hedges: in that case flow should predict *reversal* — report the sign).
- **Closest known effect:** ETF flows and returns (daily, from shares outstanding).
- **Priority:** B — small data job, broad use.

#### LL107 · `etf_driven_day_residual_reversal` — when the basket is doing the trading
- **Thesis:** On days when a sector ETF's volume is unusually high relative to its members' volume, members are being moved as a basket by ETF arbitrage. Their moves relative to each other are then mostly mechanical (proportional to weights and liquidity, not to information), so intra-sector residuals revert; on stock-driven days residuals are information.
- **Origin:** adapted from Ben-David, Franzoni and Moussawi (2018) and Da and Shive (2018), from memory.
- **Type · shape · horizon:** reversal · cross-sectional at 14:00, conditioned · to close / next close (O)
- **Instruments and universe:** members of each sector ETF in `L1000`; sector-neutral.
- **Inputs and timing:** ETF share = ETF dollar volume since the open / summed member dollar volume since the open, relative to its 60-session median at that time; member residuals to the ETF since the open.
- **Rule:** at 14:00 in sectors with ETF share above 1.5× normal: long the bottom decile of member residuals, short the top decile (no-news names); `V2`; exit next `MOC`. In sectors with ETF share under 0.75×: no trade, or the reverse at half size.
- **Variants:** (a) with the reverse leg; (b) exit close versus next close; (c) condition on SPY volume share for the whole market; (d) members with high ETF ownership only (not in our data: approximate by index membership). Expect the reversal leg, next close.
- **Costs:** needs 5-8 bp.
- **Predictions:** reversal +6-12 bp on ETF-driven days versus +0-3 bp on ordinary days. Doubt it if reversal strength is unrelated to ETF share.
- **Closest known effect:** ETF ownership and return reversal (monthly).
- **Priority:** A — a measurable daily state that tells noise from information for a whole sector at once.

#### LL108 · `peer_retail_flow_spillover` — retail buying spreads across related tickers
- **Thesis:** Retail traders chase themes: net retail buying in one name today spreads to its co-mentioned and same-theme names within hours and the next day. Marketable retail flow predicts next-week returns positively in the literature; its *peer* component is untested.
- **Origin:** adapted from Boehmer, Jones, Zhang and Zhang (2021), from memory; the peer version is new.
- **Type · shape · horizon:** flow · cross-sectional at 15:30 · overnight to 3 sessions (D)
- **Instruments and universe:** all names with tick features; emphasis on ranks 300-2,000 where retail matters.
- **Inputs and timing:** `retail_oib_1530` (usable at 15:30 on the day) for every name; peer retail imbalance = weighted mean over `news_bz` co-mention peers and 5-session correlation-cluster peers; own imbalance.
- **Rule:** at 15:44: long the top decile of (peer retail imbalance, orthogonal to own imbalance and to own day return), short the bottom; `MOC`; exit after 2 sessions.
- **Variants:** (a) peer flow alone versus orthogonalised; (b) hold overnight, 1, 3, 5 sessions; (c) intraday version from a per-5-minute retail flow build; (d) after 2019 only (zero-commission era; note the sub-penny classification has known gaps). Expect orthogonalised, 2 sessions, post-2019.
- **Costs:** needs 5-8 bp with auctions.
- **Predictions:** +5-10 bp over 2 sessions. Doubt it if own retail flow subsumes peer flow.
- **Closest known effect:** retail order imbalance predictability (own stock).
- **Priority:** B — uses a same-day field we already hold.

#### LL109 · `peer_volume_surge_precursor` — the industry is busy, this stock is not yet
- **Thesis:** When most of an industry trades at abnormal volume by late morning and one member is still quiet and unmoved, it is likely to "wake up" in the afternoon in the industry's direction: the news is common, the attention has not arrived.
- **Origin:** new (volume lead-lag: Chordia and Swaminathan 2000; attention literature).
- **Type · shape · horizon:** lead-lag · cross-sectional at 11:30 · to close (C)
- **Instruments and universe:** all 2,000; sector-hedged.
- **Inputs and timing:** relative volume since the open per stock (versus its 20-session median for the window); industry median relative volume; industry residual return to SPY; own residual return and relative volume.
- **Rule:** at 11:30: industries with median relative volume above 1.5 and residual `|z| >= 1.5`. Within them, names with own relative volume below 0.9 and own residual within ±0.5 sigma: trade in the industry's direction; `V2`; exit `MOC`.
- **Variants:** (a) decide 10:30, 11:30, 13:00; (b) exit close, next close; (c) trade counts instead of volume; (d) small names only. Expect small names, next close.
- **Costs:** needs 10-20 bp (quiet small names; passive entry is easy when nobody else is there).
- **Predictions:** +8-15 bp. Doubt it if quiet names stay quiet and unmoved (they are quiet because the news does not concern them).
- **Closest known effect:** as cited.
- **Priority:** B — a different handle on "has not reacted yet": activity instead of price.

#### LL110 · `quote_staleness_follower` — the follower's quote, not its last trade
- **Thesis:** The capturable part of every lead-lag trade here is the time during which a follower's best bid or offer stays stale after its leader (or ETF) has moved. Measuring this directly from NBBO quotes — how long, how often, in which names — gives a strategy that hits stale quotes and a map of where the other lead-lag theses are real.
- **Origin:** adapted from the stale-quote / latency-arbitrage literature (Budish, Cramton and Shim 2015; Foucault, Röell and Sandås 2003, from memory); the slow, seconds-to-minutes version is ours.
- **Type · shape · horizon:** lead-lag · event-triggered · 10 seconds to 5 min (M)
- **Instruments and universe:** ranks 300-2,000 followers; triggers from LL1, LL13, LL90.
- **Inputs and timing:** **quote build on a sample**: for the 2,000 largest trigger events of LL1/LL13/LL90 in 2012-2023, the follower's NBBO at 1-second resolution in `[T-2 min, T+15 min]` (a targeted streaming job, far smaller than the full history).
- **Rule:** at trigger second `s`: fair mid = follower's mid at `s-60s` × (1 + beta × leader move). If ask < fair mid - 1 half-spread (after an up-move), lift the ask; exit at the new mid when quotes have moved, or after 5 minutes at the bid.
- **Variants:** (a) reaction delay 1, 5, 30, 60 seconds (we are not fast; which delay still pays?); (b) passive: join the bid at the stale level; (c) by listing exchange and by time of day. Expect only delays of at most 5 seconds to pay in liquid names; 30-60 seconds in ranks 1,000+.
- **Costs:** pays half a spread on entry by construction; needs mid to move by more than a full spread.
- **Predictions:** stale opportunities in 5-15% of small-follower events at a 30-second delay, worth 10-20 bp each. Doubt the whole small-cap lead-lag cluster if this is 0%.
- **Closest known effect:** latency arbitrage. New: at human-scale delays in neglected names.
- **Priority:** B — the truth test for this lens; costs a targeted data job.

#### LL111 · `block_print_sector_rotation` — large prints in the leaders foreshadow the sector
- **Thesis:** Institutional rotation shows up as clusters of block trades (at least 10,000 shares or $200,000) in an industry's liquid names. A burst of buyer-initiated blocks across several leaders, without news, precedes buying in the smaller names later in the day and over the next sessions as the programme works down the liquidity ladder.
- **Origin:** new.
- **Type · shape · horizon:** flow · cross-sectional at 13:00 · to close and 2 sessions (D)
- **Instruments and universe:** industries with at least 5 names in `L300`; trade the industry's smaller half; sector-neutral across industries.
- **Inputs and timing:** **new build**: per security and 30-minute bucket, signed block dollar volume (tick rule; TRF-reported blocks are often late prints — keep on-exchange and TRF separately and test both). Industry block flow = sum over leaders / their normal block volume.
- **Rule:** at 13:00: long the smaller half of the top-quintile industries by block flow since the open, short the bottom quintile; `V2`; exit after 2 sessions at `MOC`.
- **Variants:** (a) exit close, 1, 2, 5 sessions; (b) on-exchange versus TRF blocks; (c) unsigned block intensity × the industry's return sign. Expect (c): signing blocks is unreliable.
- **Costs:** needs 8-12 bp over a multi-day hold.
- **Predictions:** +8-15 bp over 2 sessions. Doubt it if block flow adds nothing to the industry's own return (momentum).
- **Closest known effect:** institutional trade persistence.
- **Priority:** C — block signing is noisy and reporting delays blur timing.

#### LL112 · `sector_volatility_spillover_gate` — a leader's volatility burst as a "stand aside" and "get ready" signal
- **Thesis:** Volatility spreads faster than direction: a burst of realised volatility and trade count in a leader predicts wider spreads and larger moves in its followers within minutes, even when the sign is unclear. Resting orders in followers should be pulled (protecting LL77) and re-posted wider, where fills then earn more.
- **Origin:** new (liquidity and volatility spillovers: Cespa and Foucault 2014; Chordia, Sarkar and Subrahmanyam 2011, from memory).
- **Type · shape · horizon:** liquidity provision · event-triggered · 5-30 min (M)
- **Instruments and universe:** followers of LL1 leaders, ranks 200-1,000.
- **Inputs and timing:** leader's 5-minute realised volatility (from 1-minute bars) and trade count, each at least 4× its time-of-day norm at `T`; follower's own volatility still normal.
- **Rule:** at `T`: cancel LL77 orders in the followers; re-post at ±4 sigma for 30 minutes (instead of ±2.5); count fills and post-fill returns as in LL77.
- **Variants:** (a) band 3, 4, 5 sigma; (b) gate only (no re-post); (c) market-wide gate from SPY volatility. Expect the gate to improve LL77 more than the re-post earns.
- **Costs:** as LL77.
- **Predictions:** LL77 fills in the 30 minutes after a leader burst have post-fill returns 5-10 bp worse than other fills unless widened; widened fills earn +10-15 bp. Doubt it if follower fills after leader bursts are no worse than average.
- **Closest known effect:** liquidity spillovers.
- **Priority:** B — makes the liquidity-provision thesis safer; cheap to test once LL77 exists.

---

## G. Further cross-sectional ideas

#### LL113 · `late_sector_move_overnight` — sector moves in the last half hour, small members next morning
- **Thesis:** As LL20 but triggered by a sector ETF: a strong ETF move between 15:30 and 16:00 (rebalancing flows, late news) leaves small members' closing prices behind; they gap the next morning. The 15:44 decision can only use the first 14 minutes, so the trade is a bet that the late move continues to the close and that members lag it.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · event-triggered · close to next open (O)
- **Instruments and universe:** small members (ranks 800-2,000) of the sector ETFs; hedged with the ETF, both at auctions.
- **Inputs and timing:** ETF SPY-residual return 15:15-15:44 with `|z| >= 3`; member shortfall over the window.
- **Rule:** at 15:44: `MOC` in the ETF's direction for members with shortfall, opposite `MOC` in the ETF; exit both at next `MOO`.
- **Variants:** (a) window 15:00-15:44, 15:30-15:44; (b) exit `MOO`, 10:00; (c) lagged version that uses the full 15:30-16:00 ETF move and enters at next `MOO`, exit 10:30 (no look-ahead, later entry). Expect (c) to be weak and the main rule modest.
- **Costs:** 3-4 bp in auctions; needs 6 bp.
- **Predictions:** +5-10 bp overnight. Doubt it if members' closing auction prints already catch up (closing auctions are deep).
- **Closest known effect:** none.
- **Priority:** B — auction-only costs; sister of LL20.

#### LL114 · `where_daily_leadlag_accrues` — the big-to-small daily lag, split into night and day
- **Thesis:** The documented daily lead-lag (large caps' return today predicts small caps' return tomorrow, within industry) must accrue either at the next open (a gap we can buy at today's close) or during the next day (which we can enter at the open). Knowing which tells us how to trade a well-established effect cheaply.
- **Origin:** Lo and MacKinlay (1990); Hou (2007), from memory; the decomposition is new.
- **Type · shape · horizon:** lead-lag · cross-sectional daily at 15:44 · overnight, and next open to close (O)
- **Instruments and universe:** bottom-half-cap names per SIC2 industry; industry-level long-short.
- **Inputs and timing:** industry large-cap tier's SPY-residual return from the previous close to 15:44.
- **Rule:** at 15:44: long the small tier of the top-quintile industries, short the bottom quintile, `MOC`. Leg N: exit next `MOO`. Leg D: enter next `MOO`, exit next `MOC`.
- **Variants:** (a) N versus D; (b) weekly signal (5-session large-cap return) for slower diffusion; (c) small-tier names with low attention only; (d) large-tier return measured only over the last 2 hours. Expect leg N to hold most of it (overnight is when lagged information gets impounded at the open).
- **Costs:** auctions; 300-400 small names a day: needs 5-6 bp including auction impact in small names.
- **Predictions:** N: +3-6 bp a night; D: +1-3 bp. Doubt it if both are zero after 2012 (the daily effect has decayed).
- **Closest known effect:** as cited.
- **Priority:** A — a known effect, broad, auction-executed, with an informative decomposition.

#### LL115 · `pause_reopen_fair_value_from_peers` — peers price a paused stock
- **Thesis:** During a volatility pause or news halt in one stock, its peers and its sector ETF keep trading. Their move during the pause, plus the pre-pause relation, gives a fair reopening level; reopening prints often overshoot it (the reopening auction is thin and one-sided) and converge within minutes.
- **Origin:** new.
- **Type · shape · horizon:** relative value · event-triggered · 5-30 min after reopening (M)
- **Instruments and universe:** `L1000` stocks with an inferred pause: a gap of at least 5 minutes without bars during regular hours in a normally continuous name, bracketed by abnormal volume and a move of at least 5%. No halt flags exist, so this is an approximation.
- **Inputs and timing:** last price before the gap; peers' (top 5 `tnic3`) and sector ETF's return during the gap; first 2 minutes of prints after reopening.
- **Rule:** at reopening + 2 min: overshoot = reopening 2-minute VWAP versus (pre-pause price × (1 + peer-implied move) adjusted by the pre-pause move's direction). For LULD-type pauses without news: fade the overshoot when it exceeds 2 sigma; `LMT` then `V2`; exit +20 min.
- **Variants:** (a) no-news pauses only versus all; (b) follow instead of fade for news halts; (c) exit 10, 20, 60 min. Expect no-news fades.
- **Costs:** spreads after reopenings are wide (20+ bp): needs 40 bp; moves are large.
- **Predictions:** reversal of 50-100 bp in no-news cases. Doubt it if inferred pauses are mostly data gaps, or if the SSR (Rule 201) blocks the short side after -10% moves — test long-side fades separately.
- **Closest known effect:** volatility-halt reversals (mixed evidence in the literature).
- **Priority:** C — approximate event identification; large per-trade edge if real.

#### LL116 · `untagged_beneficiaries` — the article names one company; a model names the others
- **Thesis:** A news article about a policy, a product shortage, a court ruling or a large contract tags the company in the headline. Other listed companies affected by the same fact are not tagged, are not in the same industry code, and are found only by a reader who knows the economy. A language model can list them within seconds; the market takes hours.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · 15 min to 2 sessions (D)
- **Instruments and universe:** all 2,000; sector-ETF hedged.
- **Inputs and timing:** Benzinga articles during the session or pre-open with a tagged ticker whose 15-minute residual move after `published` has `|z| >= 3` (so the news matters). LLM prompt (article text only, anonymisation not required for the mapping step but the model must not be given anything dated after the article): "List up to 10 US-listed companies not mentioned in the text whose profits this news changes, the sign for each, and one sentence why; say 'none' if the news is firm-specific." Map names to the point-in-time universe; drop names tagged in any article in the past 24 hours.
- **Rule:** at `T` = `published` + 20 min: trade the listed names with the model's sign; `V2`; exit next `MOC`.
- **Variants:** (a) exit 60 min, close, next close, 2 sessions; (b) only names outside the tagged firm's SIC2 and outside its top 20 `tnic3` peers (pure "unseen" links); (c) compare against the same trade on `tnic3` peers (does the model beat the graph?); (d) confidence-weighted. Expect (b), next close.
- **Costs:** LLM cost: about 10-30 qualifying articles a day → roughly 50,000-80,000 articles over the window; trading cost needs 8-10 bp.
- **Predictions:** +10-25 bp. **Look-ahead risk:** a model trained after the event may "know" which companies turned out to be affected; mitigate by removing dates and names from the prompt where possible, and by checking that the edge is as strong for obscure events as for famous ones. Doubt it if performance is concentrated in famous episodes.
- **Closest known effect:** none; this is the text-era version of the economic-links literature.
- **Priority:** A — the most ambitious link idea: links created per news item rather than read from a static graph.

#### LL117 · `leader_trend_alignment` — trade followers only with the leader's intraday trend
- **Thesis:** The persistent version of LL1: beyond shocks, a leader's intraday *trend state* (above its VWAP and rising, or below and falling) for the last two hours carries the slow accumulation of sector information. Followers out of line with their leader's state converge toward it.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional at 13:00 · to close (C)
- **Instruments and universe:** each industry's 3 leaders (by cap) and the other members; sector-neutral across industries (long followers in up-state industries, short in down-state).
- **Inputs and timing:** leader state = sign of (last price - session VWAP) if it has held for at least 80% of the last 24 five-minute buckets and the leader's SPY-residual return since the open has the same sign; follower residual since the open.
- **Rule:** at 13:00: industries where at least 2 of 3 leaders share a state: trade followers whose residual to SPY is opposite in sign or under a quarter of beta-implied; `V2`; exit `MOC`.
- **Variants:** (a) 12:00, 13:00, 14:30; (b) persistence 60%, 80%, 100%; (c) exit next `MOO`. Expect 13:00, 80%.
- **Costs:** needs 6-10 bp.
- **Predictions:** +5-10 bp. Doubt it if LL12 (industry momentum through laggards) fully captures it.
- **Closest known effect:** industry momentum.
- **Priority:** C — likely overlaps LL12; kept to test the "persistent state" formulation.

#### LL118 · `earnings_cluster_second_mover` — within a day's reporters in one industry, the later ones are forecastable
- **Thesis:** When two or more firms of the same industry report on the same day at different times (one before the open, one after the close; or 16:05 and 16:30), the first reaction is a public forecast of the second surprise. The second firm's price before its release under-uses it.
- **Origin:** adapted from Savor and Wilson (2016) and the earnings-sequence literature, from memory; the same-day, timestamped form is new.
- **Type · shape · horizon:** event · event-triggered · hours, through the second release (O)
- **Instruments and universe:** second (later) reporters in `L1000`; sector-ETF hedged.
- **Inputs and timing:** first reporter's reaction (pre-open release: previous close to 12:00 residual); second reporter's expected time is after today's close (expected date from last year's pattern, plus Benzinga's calendar date *as a caveat*: the calendar is not point in time, so use only the date implied by the prior-year rule, or 8-K history of typical timing).
- **Rule:** at 15:44: for firms expected to report after today's close whose close `tnic3` peer reported this morning with residual reaction `|z_daily| >= 2`: trade `MOC` in the peer's direction (scaled by similarity); exit next `MOC`.
- **Variants:** (a) enter 10:00 `V2` rather than `MOC` (does the second reporter drift during the day?); (b) exit next `MOO` versus `MOC`; (c) only peers of similar size; (d) aggregate signal from all reporters of the past 3 sessions (LL27). Expect entry at `MOC`, exit next `MOC`.
- **Costs:** auctions, but it holds through an earnings release: per-trade volatility 5-8%; needs 30-50 bp edge to matter statistically; a few hundred events a year.
- **Predictions:** +30-60 bp per event, noisy. Doubt it if the second reporter's announcement return is uncorrelated with the first's reaction after controlling for its own same-day drift.
- **Closest known effect:** Thomas and Zhang (2008) (which predicts the *opposite* sign at the second announcement when the pre-announcement move was large — so condition on how much the second firm has already moved).
- **Priority:** B — sharp timing, opposing priors, enough events.

---

# 1. Conditioners

Variables that may not predict returns alone but should change how the rules above work. Each is known at the stated time.

| Conditioner | How computed, when known | Expected effect |
|---|---|---|
| **Cross-sectional dispersion today** | std of sector-residual returns since the open ÷ its 60-session median at that time; any time `T` | High: residual-follow rules (LL52, LL1, LL12) stronger; residual-fade rules (LL51, LL54, LL59) weaker. See LL78. |
| **Average pairwise correlation / index share of variance** | from 5-minute returns of the top 100 names since the open, or trailing 5 sessions | High (macro day): fade residuals, lead-lag from ETFs to members stronger (LL13, LL107); low: firm news dominates, peer spillovers stronger (LL23-LL37). |
| **Volatility regime** | previous close VIX, VIX term structure (VIX9D/VIX, VIX/VIX3M), SPY realised volatility over the last hour | High: reversal and liquidity-provision edges larger (LL51, LL77) but stops and cancels matter; lead-lag lags longer (capital-constrained arbitrage). |
| **Market direction and size of move** | SPY return since the previous close at `T`; down versus up | Down shocks: overshoot in liquid high-beta names (LL64), credit leads (LL87), correlations rise. |
| **Time of day** | bucket | Lead-lag lags longest at midday (11:30-13:30) and in the last 15 minutes before auction cut-offs; opening hour has widest spreads and most noise. |
| **Follower attention** | trade count so far versus norm; Benzinga article count over 5 sessions; number of brokers with items in 2 years | Low attention: longer lags, larger catch-up (LL6); also lower adverse selection for limit orders. |
| **Distraction: earnings load** | number of universe firms with an item 2.02 8-K since the previous close, and within the follower's industry | High load: slower peer response, larger drift (LL23, LL25); within-industry load high: peers already being repriced, smaller edge. |
| **News state of the mover and of the follower** | Benzinga/8-K timestamps before `T`; channel class; LLM class | Mover has shared-cause news: follow in peers; firm-specific: fade sympathy; follower has own news: exclude. |
| **Relative volume of the move** | window volume ÷ time-of-day norm | High: information (follow, LL53); low: liquidity gap (fade). |
| **ETF share of trading** | ETF dollar volume ÷ member dollar volume versus norm (LL107) | High: member residuals are mechanical → revert; ETF leads members. |
| **Stock-bond correlation sign** | 5-minute SPY-TLT correlation, trailing 5-20 sessions | Sets the sign of rate-sensitivity trades (LL85, LL86, LL94, LL101). |
| **Oil-equity correlation sign** | 5-minute SPY-USO correlation, trailing 20 sessions | Positive (demand-driven oil): negative-beta names' response weaker (LL92). |
| **Liquidity tier and spread** | 21-session dollar-volume rank; quoted-spread sample by rank; price level | Smaller: larger gross lead-lag, larger cost; picks execution style. |
| **Short-sale constraints** | Rule 201 state (down 10% from the previous close, today or yesterday); threshold list; short interest | Constrained names: short legs of fades unavailable or costly; down-moves may overshoot less and recover more slowly. |
| **Link strength and freshness** | graph weight, age of the latest period, number of graphs that agree | Stronger, multi-graph links: larger and faster spillover; cross-industry-only links: slower, larger residual drift. |
| **Size ratio leader/follower** | market cap ratio | Larger ratio: stronger lead; near 1: two-way, weaker. |
| **Earnings-season phase** | share of the industry that has reported this quarter | Early: more read-across (LL23-LL28); late: little new information. |
| **Calendar** | option expiry, quarter end, index rebalance days, FOMC and 08:30/10:00 release days, early closes | Expiry and rebalance days: more mechanical flow → fade residuals; macro days: ETF-to-member lead stronger; early closes: shift all clock times by 3 hours and skip thin sessions. |
| **Day of week** | Monday: weekend news accumulated; Friday: inattention | Friday: slower spillovers (larger multi-day drift); Monday open: larger gaps and more LL8/LL22/LL58 events. |
| **Retail intensity** | trailing `retail_volume_share`; today's `retail_oib_1530` | High: sympathy overreaction (LL26, LL45) stronger; opening dislocations larger. |
| **Leader's own follow-through** | whether the leader's shock holds for the first 5-10 minutes after the trigger | Holds: followers catch up; retraces: no trade or LL84. |
| **Crowding/deleveraging state** | LL71's composite factor z at 11:00; yesterday's reversal-portfolio return | Stress: turn off or shrink all reversal/liquidity-provision rules; residuals trend. |
| **Staleness of the follower's price** | minutes since last bar; share of minutes without bars today | Very stale: apparent lead-lag is not capturable (LL7, LL110) → down-weight or require quotes. |

# 2. Execution ideas

- **Passive entry for catch-up trades.** In a follower that has not moved, resting orders are still at old prices on both sides. Post at the near touch for 1-3 minutes before crossing; the fill model (a later print strictly through the limit) is conservative. Catch-up trades have a deadline, so always cross after the wait.
- **Passive entry is natural for fades** (LL51, LL56, LL58, LL77, LL83): the fade is on the liquidity-providing side by construction. Model adverse selection explicitly: record the return over the 5 minutes after each simulated fill.
- **Auction-to-auction designs.** LL20, LL25 (MOO version), LL59, LL62, LL72, LL113 and LL114 trade only in auctions at about 1 bp a side. For small names add an auction-impact term (order size ÷ auction volume, which we have per name and day) and cap orders at 1-2% of typical auction volume.
- **Exit in the closing auction by default** for anything opened after about 13:00; it halves the cost of intraday rules. Remember the cut-offs (a 15:44 decision is safe on all dates; 12:44 on early closes).
- **Do not trade the first 5 minutes** unless the thesis is about them. Spreads fall from about 4.5 bp to 2.7 bp between the first and second half hour; LL8, LL22, LL58 and LL100 should test 09:35 versus 09:45 entries explicitly: later entry gives up edge but may net more.
- **Hedge with one netted ETF position.** Sum sector-ETF hedges across all open trades and trade the net once every 15-30 minutes; SPY for the remainder. Hedge costs then fall to a fraction of a basis point per stock trade.
- **Net opposing signals before sending** (a name can be an LL51 fade and an LL1 follower at once): combine expected returns, trade only if the net exceeds the cost threshold.
- **Trade the cheap leg.** Where a relation can be expressed in an ETF pair instead of a stock basket (LL67, LL85, LL96, LL65), do so; use the stock expression only where the stock-level lag is the source of the edge.
- **Thresholds scaled to cost.** Require expected catch-up of at least 2× the name's estimated round-trip cost (rank- and time-of-day-specific from the quote sample); this automatically pushes small-cap trades to large shocks only.
- **Use LL9/LL102 forecasts and LL61 periodicity as timing overlays**: when a trade is going to be done anyway within a 10-minute window, send it when the short-horizon forecast is favourable.
- **Short-side realism.** Check Rule 201 state before shorting a name down 10% (passive-only shorting applies); use the threshold list and short interest to flag hard-to-borrow names; in fades of up-moves in retail names assume borrow of 5-20% a year or drop the trade.
- **Size by liquidity, not conviction, in small names.** With $1M, a 20-name follower basket is $25-50k a name: under 1% of daily volume for ranks up to about 1,500, but can be 5-10% of the next 10 minutes' volume. Cap each order at 5% of the name's typical volume over the execution window.
- **1-3 minute VWAP as the fill model.** For bars without Massive's VWAP use the volume-weighted hlc3; for shock-triggered entries this approximation is worst exactly when prices move fast, so report results under both "VWAP of the next 2 bars" and "close of the bar 2 minutes later".

# 3. Data we lack

| Need | For | What to acquire |
|---|---|---|
| **Index futures (ES, NQ, RTY) and Treasury, crude, gold futures, 1-minute** | Cleaner leaders than SPY/TLT/USO/GLD, nearly 24-hour coverage for LL16, LL85, LL90, LL93, LL100 | CME minute bars (Databento, Kibot, FirstRate): cheap for a handful of contracts. |
| **ETF holdings and weights, point in time** | LL14, LL65, LL81, LL82, LL107 (we approximate with estimated S&P membership × market cap) | Daily holdings files from the issuers (SSGA publishes SPDR holdings; history via vendors such as ETF Global), or N-PORT/N-Q quarterly holdings from EDGAR as a free approximation. |
| **ETF shares outstanding / creations and redemptions; iNAV** | True premium/discount for LL65; flow measures for LL106, LL107 | Issuer daily files or a vendor; iNAV from the consolidated tape's index symbols. |
| **More ETFs intraday** | International lead-lag (EEM, EFA, FXI, EWJ), currencies (UUP, FXE, FXY), volatility (VXX), transports (IYT), equal-weight (RSP), style (IWD/IWF, MTUM, USMV), short-rate (SHY, IEF), leveraged pairs (TQQQ/SQQQ) | These trade on the same tape: extending the minute-bar download to about 40 more tickers is a small job. **Highest-value cheap addition for this lens.** |
| **Intraday VIX / option-implied volatility and option volume by name** | Volatility lead-lag, option-to-stock information flow (a large literature), gamma-conditioned peer effects | Cboe intraday VIX; OPRA-derived minute summaries (expensive) or daily option volume by name (cheaper). |
| **Real-time press-release wires, 2012-2020** | True event times for LL24, LL34, LL36: Benzinga can lag the wire by minutes | Business Wire / PR Newswire / GlobeNewswire archives with timestamps (e.g. via RavenPack or a wire archive). |
| **Halt and LULD pause messages** | LL115, and cleaning every shock trigger | Nasdaq Trader and NYSE halt archives (free, daily files with times). |
| **Segment revenues and geographic segments** | True conglomerate weights for LL41; foreign-exposure sorts for FX and China news | XBRL segment data from EDGAR (free, needs parsing) or Compustat segments. |
| **Analyst coverage lists (who covers whom)** | A proper shared-analyst graph for LL38, LL33 | I/B/E/S detail, or scrape broker names from a wider news source. |
| **Supply-chain database** | Denser customer-supplier links than 10-K disclosures for LL29-LL31 | FactSet Revere or Bloomberg SPLC (expensive); our text graph is the free substitute. |
| **Crypto, FX and overseas index prices, 1-minute** | Leaders for crypto-linked equities, multinationals, ADR-like names; Asia/Europe session information for the open | Free or cheap from exchange APIs (crypto), FX vendors, index futures above. |
| **Full NBBO-derived features** | LL7, LL110, limit-order fill models, quote-imbalance versions of LL105 | Already available as flat files; needs the streaming job. A targeted event-window build is far cheaper than the full history. |
| **Closing-auction imbalance feeds** | Predicting which followers get auction pressure in LL20/LL113 | NYSE/Nasdaq imbalance messages (historical: exchange proprietary feeds; costly). |
| **Headquarters location history** | Geographic lead-lag (Parsons, Sabbatucci and Titman 2020): same-city firms in different industries | EDGAR business addresses from filing headers (free; point in time from each filing). |

# 4. Open questions

1. **Sector ETF membership and weights.** Every ETF-versus-member thesis assumes we can map members and approximate weights (estimated S&P 500 membership × market cap for the SPDRs; SIC lists for KRE, XBI, XOP, SMH, ITB, XHB, XRT, GDX). Is the existing SIC-to-sector-ETF mapping point in time, and how well does the synthetic basket track each ETF (daily R2)? GICS sectors differ from SIC in known ways (e.g. the 2018 Communication Services reshuffle); a wrong map blurs LL13-LL15 and LL65.
2. **Pre-market and after-hours bars.** LL21, LL22, LL25 and LL100 rely on extended-hours bars. How complete are they for the ETFs (TLT, GLD, USO, HYG) and for large caps before 2015? Odd lots were not on the tape before December 2013, which thins extended-hours bars in high-priced names.
3. **Tick-feature coverage for ranks 1,001-2,000** was still downloading when the older intraday card was written. LL104 and LL108 need `ofi_tick_first30` and `retail_oib_1530` for small names; until then they run on the old top 1,000 only.
4. **Opening auction price versus first bar.** For gap theses the opening price should be the auction print (`open_auction_price`); for names where the source is `first_print`, the open may be a small odd trade. How often does this occur in ranks 1,001-2,000?
5. **Benzinga's delay relative to the wire** is the main timing risk for LL2, LL24, LL34, LL52 and LL116. A calibration would help: for 8-K-linked events, the distribution of (Benzinga `published` - EDGAR `accepted`), and for a sample of jumps, how many minutes the price move precedes the first article. If the median delay is above 5 minutes, "news" flags should be read as "news existed" rather than "news just arrived", and LL52's variant (c) becomes the main case.
6. **Article edits.** Rows are latest versions. For LLM theses, how often do tickers or bodies change after the first hour? A rule such as "drop articles with `last_updated` - `published` above 30 minutes" loses how much?
7. **Limit-order fill model.** Several high-priority theses (LL56, LL77, LL51) depend on passive fills judged from trades. Is "a later print strictly through the limit" the accepted rule, and will a quote-based check on the monthly NBBO sample be built to calibrate it?
8. **Short-sale realism for small names.** Is there an agreed borrow-cost and availability rule for ranks 1,001-2,000 before 2018 (no short interest)?
9. **Early closes and half days** shift every clock time; should theses skip them (my default) or scale times?
10. **LLM look-ahead.** For LL2, LL36 and LL116 the model may know outcomes. Is the anonymised pipeline able to mask company names and dates while still letting the model name *other* affected companies (LL116 needs real names in the answer)? If not, LL116 needs a model-knowledge check (e.g. performance on obscure versus famous events).
11. **EIA release times** (LL91) and other intraday scheduled events not in the macro calendar (Treasury auctions at 13:00, crop reports, OPEC meetings): can a point-in-time calendar be added?
12. **Dual-class and parent-subsidiary pair lists** (LL56, LL46): the universe keeps both classes "but one company in pairs" — confirm that same-CIK pairs are available to intraday rules as tradable pairs, and whether a 13D/13G filer-is-a-universe-company table exists.
