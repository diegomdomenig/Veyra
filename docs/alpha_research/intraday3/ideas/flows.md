# Intraday round 3 ideas: flows, market mechanics and the trading calendar (FL)

*Ideation only: written before any data was seen. No statistics on prices or returns were computed. Papers are cited from memory unless marked checked; none was looked up in this run, so every citation should be read as "from memory". Nothing from 2024 on was used.*

## Summary of surviving theses

99 theses (FL1-FL99). Priority: 9 A, 53 B, 37 C. Each thesis is counted once, under its main type and the horizon of its main variant; many have a second leg at another horizon (for example a push into the close and its reversal overnight).

| Type | Count |
|---|---|
| Flow (forced or scheduled trading, order footprints) | 26 |
| Calendar (expiries, month and quarter ends, dividends, holidays, fixes) | 24 |
| Reversal (fading price pressure) | 17 |
| Other (market rules: Rule 201, LULD, threshold list; price levels) | 9 |
| Event (index changes, offerings, lock-ups) | 8 |
| Liquidity provision (resting auction and limit orders) | 6 |
| Momentum | 5 |
| Relative value | 3 |
| Lead-lag | 1 |

| Holding horizon (main variant) | Count |
|---|---|
| Up to 1 hour (including the last half hour into the close) | 34 |
| Hours, within the session | 25 |
| Overnight (close to next open or next morning) | 19 |
| One to several days | 21 |

Sections: A into the close (FL1-FL22), B overnight and the open (FL23-FL38), C index events, ETF mechanics and fund calendars (FL39-FL58), D corporate cash flows, issuance, short-sale rules and prints (FL59-FL75), E expiries, price levels, the clock and other mechanics (FL76-FL99).

**A-ranked:** FL1, FL2, FL4, FL7, FL11, FL12, FL23, FL26, FL59.

## Shorthand used in the rules

- `r(a,b)`: return from time *a* to time *b* of the same session, from minute-bar closes (the last bar complete at that time). `r_on`: previous close to today's open (adjusted, from the daily panel). `r_oc`: open to close.
- **Sector-relative**: the stock's return minus beta × the mapped sector ETF's return over the same window (beta from daily returns, known the previous session). **XS z**: cross-sectional z-score within the stated universe at the stated time.
- `σ_d`: the stock's 20-day daily volatility (previous session). `σ_w`: the trailing 60-session standard deviation of the same intraday window's return, so a move is judged against what is normal for that window.
- **MOC / LOC / MOO / LOO**: market- and limit-on-close and on-open orders. `T_cut`: the closing-auction cut-off of the stock's exchange on that date (`research.intraday.calendar.moc_cutoff`; three hours earlier on early closes). Decisions for MOC orders are taken at `T_cut − 2 min` from bars complete by then.
- **L300 / L1000 / S1000**: ranks 1-300, 1-1,000 and 1,001-2,000 of the universe by trailing dollar volume.
- **Auction cost**: about 1 bp + 0.2 bp fee a side (data card). **Mid-session round trip** in L300: 3-4 bp. ETF spreads for SPY, QQQ and IWM are not in the card; I assume a round trip of about 1 bp.
- **vVWAP(n)**: a short VWAP execution over *n* minutes starting at the stated time (the owner's likely execution); the fill is the volume-weighted bar price over those minutes.
- **New features**: where a rule needs a per-minute or per-5-minute feature from the trade files (signed flow, retail flow, blocks, odd lots), it is defined in the rule and marked *(build)*.

---

## A. Into the close: forced and scheduled end-of-day trading

#### FL1 · `letf_rebalance_index` — leveraged-ETF rebalancing pushes the index in the last half hour
- **Thesis:** Leveraged and inverse ETFs must trade in the direction of the day's move near the close to reset their leverage, in an amount proportional to assets × L(L−1) × the day's return. On big-move days this demand is large against last-half-hour volume and pushes the index further in the day's direction.
- **Origin:** Cheng and Madhavan (2009), Tuzun (2013), Shum, Hejazi, Haryanto and Rodier (2016) (from memory).
- **Type · shape · horizon:** flow · time series · 15:30 (or 15:00) to the close.
- **Instruments and universe:** SPY, QQQ, IWM (most leveraged assets sit on the Nasdaq-100, S&P 500, Russell 2000).
- **Inputs and timing:** previous close (daily bar, known), ETF minute bars to 15:30, known at 15:30. Optional: trailing dollar volume of the leveraged ETFs (TQQQ, SQQQ, SSO, SDS, UPRO, SPXU, TNA, TZA) from daily bars, previous session, as a proxy for their assets.
- **Rule:** at 15:30 compute `m = r(prev close, 15:30)` for the ETF. If `|m| > 1.0 σ_d`, trade in the sign of `m` with vVWAP(3) from 15:30; exit MOC. Size ∝ `|m|/σ_d`, capped at 3. No hedge.
- **Variants:** (a) entry 15:00, 15:30 (main), 15:45; (b) threshold 0.5, 1, 1.5, 2 σ; (c) scale by the rebalance-demand proxy (sum over leveraged ETFs of trailing dollar volume × L(L−1)) over the index ETF's last-half-hour volume; (d) exit 15:55 instead of the auction; (e) IWM only (leveraged small-cap assets are largest relative to liquidity). Strongest expected: (c) on IWM with a 1.5 σ threshold.
- **Costs:** about 60-90 trades a year per ETF; needs more than 2 bp gross; lever: auction exit, trade only big days.
- **Predictions:** positive, 3-8 bp per trade at 1 σ, 10-20 bp on days beyond 2 σ; stronger in 2012-2016 and in high-VIX regimes, for IWM and QQQ over SPY; stronger on down days. Doubt it if the effect doesn't grow with `|m|` or with the demand proxy.
- **Closest known effect:** market intraday momentum (FL4). This version conditions on the size of the mechanical demand, not on the first half hour.
- **Priority:** A — mechanical, sized by a known formula, cheap to trade.

#### FL2 · `letf_rebalance_sector_stocks` — leveraged sector products push illiquid sector constituents
- **Thesis:** Leveraged sector and industry ETFs (semiconductors, biotech, gold miners, regional banks, oil and gas, small caps) are large against the liquidity of their underlying stocks. On a big sector day their rebalance hits the constituents in the last half hour, most where the stock's index weight is large against its own volume.
- **Origin:** adapted from Tuzun (2013) and Bogousslavsky and Muravyev's work on closing volume (from memory); the constituent-level ranking is new.
- **Type · shape · horizon:** flow · cross-sectional within sector · 15:30 to close.
- **Instruments and universe:** stocks mapped to SMH, XBI, GDX, KRE, XOP, OIH, IWM (small caps), XLF; long-short within the sector against the sector ETF.
- **Inputs and timing:** sector ETF `r(prev close, 15:30)` at 15:30; each stock's market cap and trailing dollar volume (previous session); SIC industry.
- **Rule:** at 15:30, for each sector ETF with `|m| > 1.5 σ_d`: compute per stock `pressure = sign(m) × (cap weight in sector) / (trailing dollar volume share in sector)`. Long (if m > 0) the top third by pressure, hedge with the sector ETF, beta-weighted; reverse for m < 0. Enter vVWAP(3) at 15:30, exit MOC.
- **Variants:** (a) trade the whole sector basket unhedged in the sign of `m`; (b) pressure-ranked long-short inside the sector (main); (c) entry 15:15 or 15:40; (d) only sectors with a 3× product (SMH, XBI, GDX, KRE, XOP, IWM); (e) equal-weight industry indices (XBI, KRE, XOP), where small names get the same dollar flow as large ones. Strongest expected: (e) on XBI and GDX-type sectors.
- **Costs:** a few sector-days a month, 10-30 names each; needs 6-8 bp gross (S1000 spreads); lever: auction exit, restrict to names with spread under 5 bp.
- **Predictions:** positive, 5-15 bp on trigger days for the high-pressure third against the ETF; stronger after 2016 for biotech and semis, 2013-2016 for gold miners; doubt it if high- and low-pressure names behave alike.
- **Closest known effect:** FL1; adds the cross-section of who absorbs the flow.
- **Priority:** A — same mechanism where the flow is biggest relative to liquidity.

#### FL3 · `letf_pressure_overnight_reversal` — fade the rebalance push from the close to the next open
- **Thesis:** If the last-half-hour move on big days is price pressure and not information, part of it should come back overnight or next morning.
- **Origin:** adapted from Baltussen, Da, Lammers and Martens (2021), who report reversal after hedging-driven close moves (from memory).
- **Type · shape · horizon:** reversal · time series and cross-sectional · close to next open or 10:30.
- **Instruments and universe:** SPY, QQQ, IWM; the sector baskets of FL2.
- **Inputs and timing:** as FL1/FL2 plus `r(15:30, T_cut − 2 min)`, known before the cut-off.
- **Rule:** on days when FL1 fired and `r(15:30, T_cut − 2)` has the same sign as `m` (the push happened), send MOC against `m`; exit at the next open auction (MOO). For stocks: MOC against the FL2 high-pressure third, hedged with the sector ETF MOC.
- **Variants:** (a) exit next open (main), 10:30, next close; (b) require the last-half-hour move to exceed 0.5 σ_w; (c) no condition on the push; (d) only after down days (dealers' inventory story, FL20).
- **Costs:** 40-80 a year per instrument; auction both sides, about 2.5 bp round trip; needs 4 bp gross.
- **Predictions:** reversal of 20-40% of the last-half-hour move, 3-6 bp for ETFs, more for the sector baskets; stronger after down days. Doubt it if the move continues overnight (then the close move is information).
- **Closest known effect:** overnight drift (FL20). Here the trigger is the mechanical push.
- **Priority:** B — the natural second leg; the size of reversal is uncertain.

#### FL4 · `market_intraday_momentum` — the first half hour predicts the last half hour
- **Thesis:** The return from the previous close to 10:00 predicts the 15:30-16:00 return of the index, because late-informed traders, option hedgers and leveraged funds trade near the close in the direction set at the open.
- **Origin:** Gao, Han, Li and Zhou (2018); Baltussen, Da, Lammers and Martens (2021) (from memory).
- **Type · shape · horizon:** momentum · time series · 30 minutes.
- **Instruments and universe:** SPY, QQQ, IWM, DIA, MDY and the 11 sector SPDRs, industry ETFs, TLT, GLD, USO, HYG.
- **Inputs and timing:** previous close; minute bars to 10:00 and to 15:30.
- **Rule:** `s1 = r(prev close, 10:00)`, `s2 = r(prev close, 15:30)`. At 15:30 take the sign of `s1` (main) with vVWAP(3); exit MOC. Size ∝ `|s1|/σ_w`.
- **Variants:** (a) signal `s1`; (b) signal `s2` (the rest-of-day return, Baltussen); (c) both agree; (d) add the 15:00-15:30 return (second-to-last half hour); (e) per sector ETF, pooled. Strongest expected: (c) on high-volatility days.
- **Costs:** daily per ETF, about 1 bp round trip for SPY-type ETFs, 2-4 bp for industry ETFs; lever: trade only when `|s1|` exceeds 0.5 σ_w.
- **Predictions:** positive, 1-3 bp a day unconditionally, 5-10 bp when `|s1| > 1 σ_w`; stronger on high-volume, high-VIX and macro-release days, and when `s1` is negative. Doubt it if the sign flips in 2017-2019 low-volatility years and never recovers.
- **Closest known effect:** this is the known effect; our addition is the pooled test over 33 ETFs and the regime split of FL5.
- **Priority:** A — documented, cheap, feeds many conditioners.

#### FL5 · `gamma_regime_intraday_autocorrelation` — hedging regime decides whether intraday moves trend or revert
- **Thesis:** When option dealers are net long gamma (calm, rising markets, heavy call overwriting) their hedging damps moves and intraday returns mean-revert; when they are short gamma (after sell-offs, high VIX) hedging amplifies moves and returns trend, most in the last hour. Without options data the regime can be proxied.
- **Origin:** adapted from Baltussen et al. (2021) and Barbon and Buraschi, "Gamma fragility" (2020) (from memory); the proxy is new.
- **Type · shape · horizon:** momentum or reversal by regime · time series · 30-60 minutes.
- **Instruments and universe:** SPY, QQQ, IWM.
- **Inputs and timing:** regime from the previous session: VIX level against its 1-year median, SPY distance from its 20-day high, VIX9D/VIX ratio, the sign of the last 5 days' return (all known at the open). Intraday: 30-minute SPY returns.
- **Rule:** regime `short_gamma = VIX > 1-year median and SPY more than 3% below its 20-day high`; `long_gamma = VIX below its median and SPY within 1% of the high`. At each half hour from 11:00 to 15:30: in short-gamma regimes go with the last 60-minute return if it exceeds 0.75 σ_w; in long-gamma regimes go against it. Hold 30 minutes (main) or to the close; one position at a time.
- **Variants:** (a) only the 15:00 and 15:30 decisions; (b) hold to close; (c) regime by VIX alone; (d) expiry-week only (gamma is largest before expiry); (e) go against the move in long-gamma regimes only. Strongest expected: (a) in short-gamma regimes.
- **Costs:** up to 2-4 trades a day on SPY; needs more than 1 bp per trade; lever: thresholds and the last-hour restriction.
- **Predictions:** autocorrelation of 30-minute returns positive (2-5 bp) in short-gamma and slightly negative (1-2 bp) in long-gamma regimes. Doubt it if the sign of autocorrelation doesn't differ by regime.
- **Closest known effect:** FL4; adds the sign switch and the regime proxy.
- **Priority:** B — a strong story, but the regime proxy is crude without options data.

#### FL6 · `stock_last_half_hour_momentum` — single stocks continue their day's sector-relative move into the close
- **Thesis:** Institutions working a large order through the day finish it near the close, where liquidity is deepest; a stock's sector-relative move by 15:30 with abnormal volume marks such an order, and the remainder trades in the last half hour and the auction.
- **Origin:** new at the stock level; related to Gao et al. (2018) and to closing-volume work.
- **Type · shape · horizon:** momentum · cross-sectional · 15:30 to close.
- **Instruments and universe:** L1000, sector-neutral long-short.
- **Inputs and timing:** minute bars to 15:30; volume to 15:30 against the same window's 20-day median; no news since the previous close (Benzinga `published`) as a filter variant.
- **Rule:** at 15:30 rank stocks within sector by sector-relative `r(open, 15:30)/σ_d`, among those with volume-so-far above 1.5× normal. Long the top decile, short the bottom, equal weight; enter vVWAP(3), exit MOC.
- **Variants:** (a) no volume filter; (b) volume filter (main); (c) no-news names only; (d) use `r(13:00, 15:30)` (the afternoon leg only); (e) require the 15:00-15:30 tick-rule flow to agree. Strongest expected: (e).
- **Costs:** about 100 names a day; one spread plus one auction, about 3-4 bp round trip in L1000; needs 5 bp gross; lever: trade only extreme deciles and liquid names.
- **Predictions:** positive but small, 2-5 bp; stronger with volume and no news; possibly negative for retail-heavy names (FL18). Doubt it if no-volume and high-volume names look the same.
- **Closest known effect:** market intraday momentum, applied in the cross-section.
- **Priority:** B — plausible, but the opposite (late-day reversal) is equally arguable; the split by flow and retail share decides.

#### FL7 · `same_half_hour_periodicity` — a stock's return in a half hour repeats at the same half hour on later days
- **Thesis:** Institutions split orders over days and trade at the same time each day, so a stock that did relatively well in a given half hour tends to do so again in the same half hour on the next days, for up to 40 days. The first and last half hours carry most of it.
- **Origin:** Heston, Korajczyk and Sadka (2010) (from memory).
- **Type · shape · horizon:** calendar / flow · cross-sectional · 30 minutes.
- **Instruments and universe:** L1000, dollar-neutral, sector-neutral.
- **Inputs and timing:** 5-minute panel of prior sessions (known), nothing from today except the entry price.
- **Rule:** for half-hour slot *k*, signal = the stock's mean sector-relative return in slot *k* over the previous 5 sessions (main; also 1, 20, 40). At the start of the slot long the top decile and short the bottom; exit at the end of the slot. Main slots: 15:30-16:00 (enter vVWAP(2) at 15:30, exit MOC) and 09:30-10:00 (enter MOO, exit vVWAP(2) at 10:00).
- **Variants:** (a) last slot only (main); (b) first slot only; (c) all 13 slots; (d) lookback 1, 5, 20, 40 days; (e) signal weighted by the slot's past volume share. Strongest expected: (a) with a 5-20 day lookback.
- **Costs:** daily, about 200 names per slot; with one auction leg about 3-4 bp round trip; the paper's effect is about 1-3 bp per half hour, so only the auction slots and the extreme tails can pay; lever: auctions, thresholds, netting with other close signals.
- **Predictions:** positive, 1-3 bp per slot in the deciles, larger in the last slot; stronger in institution-heavy mid caps. Doubt it if the last slot is no better than midday slots.
- **Closest known effect:** the paper itself; we add 2012-2023, auction execution and the flow version (FL8).
- **Priority:** A — documented, mechanical, and most useful as a tilt on every other close trade.

#### FL8 · `same_time_signed_flow_periodicity` — yesterday's signed flow in a slot predicts today's flow and return in that slot
- **Thesis:** If the periodicity of FL7 comes from repeated institutional trading at fixed times, the signed order flow in a slot should be a cleaner signal than the return: returns mix flow with news.
- **Origin:** new (the mechanism test Heston et al. could not run on signed flow at this scale).
- **Type · shape · horizon:** flow · cross-sectional · 30 minutes.
- **Instruments and universe:** L1000.
- **Inputs and timing:** *(build)* tick-rule signed volume over total volume per stock and half-hour slot, for prior sessions (known next session; for the slot ending 15:30 the existing `ofi_tick_1500_1530` works). 
- **Rule:** signal = mean signed-flow imbalance in slot *k* over the previous 3 sessions, XS z within sector. Trade as FL7 for the 15:30-16:00 slot using the prior days' 15:30-16:00 flow (`ofi_tick_last30`, known next session), and for 09:30-10:00 using prior `ofi_tick_first30`.
- **Variants:** (a) flow only; (b) flow and return agree; (c) lookback 1, 3, 10; (d) flow persistence filter (same sign on 3 of 3 days); (e) retail flow in the slot instead (retail has habits too). Strongest expected: (d).
- **Costs:** as FL7.
- **Predictions:** positive, 2-4 bp in the tails, larger than FL7 at equal lookback. Doubt it if flow adds nothing to returns.
- **Closest known effect:** FL7.
- **Priority:** B — a sharper version of an A idea, needs a feature build for mid-day slots.

#### FL9 · `imbalance_publication_jump` — the price jump when closing imbalances are published continues to the close
- **Thesis:** Exchanges publish closing-auction imbalances at a fixed time (NYSE 15:45 until March 2019, then 15:50; Nasdaq 15:50, then 15:55). We don't have the feed, but the first-minute price and volume reaction reveals the imbalance side, and the imbalance must still be absorbed over the remaining minutes.
- **Origin:** new; rests on closing-auction work (Bogousslavsky and Muravyev 2023; Jegadeesh and Wu on closing auctions) (from memory).
- **Type · shape · horizon:** flow · event-triggered time series · 5-10 minutes.
- **Instruments and universe:** L1000, split by listing exchange (`listing_exchange`).
- **Inputs and timing:** minute bars around the publication time `T_pub` of the stock's exchange and date; the bar starting at `T_pub` is complete one minute later.
- **Rule:** `j = r(T_pub, T_pub + 1 min)` sector-relative; trigger if `|j| > 3 ×` the stock's median absolute 1-minute return for 15:30-15:45 that day and the minute's volume is above 3× the earlier minutes' median. Enter at `T_pub + 1 min` with a marketable order in the sign of `j`; exit with a marketable order at 15:59.
- **Variants:** (a) exit 15:59 (main); (b) exit next open (tests whether the whole move is pressure: expect reversal, see FL10); (c) trigger at 2× or 4×; (d) index-event days only; (e) the placebo: the same rule at the *other* exchange's time, and on NYSE names at 15:45 after 2019. Strongest expected: (d).
- **Costs:** 20-60 triggers a day; two spread crossings in the cheapest part of the day, about 3 bp in L300; needs 5 bp gross; lever: bigger triggers, liquid names.
- **Predictions:** continuation of 3-8 bp to 15:59; the jump minute moves from 15:45 to 15:50 for NYSE names in 2019 (a clean check on the mechanism). Doubt it if the placebo times work equally well.
- **Closest known effect:** imbalance-feed strategies; ours infers the imbalance from the tape.
- **Priority:** B — mechanism is certain, but fast traders with the feed may leave nothing after the first minute.

#### FL10 · `post_cutoff_drift_reversal` — the last ten minutes' imbalance drift comes back overnight
- **Thesis:** The move between the imbalance publication and the close is compensation to those absorbing the auction imbalance; it reverts by the next morning.
- **Origin:** adapted from Bogousslavsky and Muravyev (2023), who find closing-price deviations revert overnight (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · 15:59 to next open or 10:00.
- **Instruments and universe:** L1000; stronger expected on index-event days and for stocks with a high trailing closing-auction share.
- **Inputs and timing:** minute bars to 15:58 (complete at 15:59); trailing `close_auction_share` (previous sessions).
- **Rule:** at 15:59 compute sector-relative `d = r(T_pub, 15:59)`; if `|d| > 2 σ_w`, enter against it with a marketable order in the 15:59 minute; exit MOO next session. Equal weight, hedged with SPY in the after-hours or left sector-neutral by construction (long-short).
- **Variants:** (a) exit next open (main); (b) exit 10:00 next day; (c) enter in the after-hours session at 16:05 against `close_auction_price − price(15:59)` by limit order at the 15:59 price (fills judged from after-hours trades through the limit); (d) event days only; (e) weight by trailing closing-auction share.
- **Costs:** 20-50 names a day; one late-day spread plus one auction, about 3 bp in L300; needs 5-6 bp.
- **Predictions:** reversal of 20-50% of `d`, 4-10 bp; stronger for high passive ownership and event days. Doubt it if `d` continues overnight.
- **Closest known effect:** closing-price reversal; ours is tradeable before the close without the auction print.
- **Priority:** B — good story; the entry at 15:59 misses the auction's own deviation, variant (c) tries to capture it.

#### FL11 · `moc_fade_late_day_move` — fade the 15:00-to-cut-off move with a closing-auction order
- **Thesis:** Brokers who guarantee the close pre-hedge and institutions rush to finish before the cut-off, so sector-relative moves in the 45 minutes before the cut-off with no news are mostly price pressure. A MOC order against them buys at the auction (no spread) and sells at the next open.
- **Origin:** new; related to overnight reversal of intraday pressure (Lou, Polk and Skouras 2019; Bogousslavsky 2021).
- **Type · shape · horizon:** reversal · cross-sectional · close to next open.
- **Instruments and universe:** L1000, sector-neutral long-short.
- **Inputs and timing:** minute bars to `T_cut − 2 min`; Benzinga and EDGAR timestamps since 14:00 for the no-news filter.
- **Rule:** at `T_cut − 2` rank sector-relative `r(15:00, T_cut − 2)/σ_w` among names with no article or filing since 14:00. MOC long the bottom 5%, short the top 5%; exit MOO.
- **Variants:** (a) window from 15:00 (main), 14:00, 15:30; (b) with and without the news filter (news names should *not* revert); (c) exit open, 10:00, next close; (d) volume-confirmed moves only (pressure) against low-volume moves; (e) only names with high trailing closing-auction share.
- **Costs:** about 100 names a day, auction to auction, about 2.5 bp round trip; needs 4 bp gross. The cheapest structure there is.
- **Predictions:** 3-8 bp overnight reversal in the tails; stronger without news, in S1000 (but costlier), after high-volume moves and on index-event days. Doubt it if news and no-news names revert equally (then it is bid-ask noise) or if the sign is continuation.
- **Closest known effect:** short-term reversal; here restricted to the window where forced flow concentrates and traded entirely in auctions.
- **Priority:** A — cheap execution, clear counterparties, many trades to learn from.

#### FL12 · `loc_liquidity_provision` — resting limit-on-close orders away from the market
- **Thesis:** Auction imbalances are absorbed by whoever left price-sensitive orders in the book. Resting LOC orders a fixed distance from the pre-cut-off price on both sides fill only when the auction dislocates, and earn the reversal.
- **Origin:** new; the trade exchanges designed for closing-offset and imbalance-only orders, without the feed.
- **Type · shape · horizon:** liquidity provision · time series per stock · close to next open.
- **Instruments and universe:** all 2,000 names; expected best in S1000 and on index-event days, where dislocations are largest.
- **Inputs and timing:** price at `T_cut − 2 min`; `close_auction_price` to judge fills (a LOC buy at limit *p* fills at the auction price if that price ≤ *p*; treat equality as unfilled to be conservative); sector ETF move from the cut-off to 15:59 to adjust for market moves ex post in the evaluation only.
- **Rule:** at `T_cut − 2` place LOC buy at `P × (1 − k σ_30)` and LOC sell at `P × (1 + k σ_30)`, where `σ_30` is the stock's normal 30-minute volatility and `k = 2` (main). If filled, exit MOO next day; hedge the net filled book with SPY in the after-hours session or at the open.
- **Variants:** (a) k = 1.5, 2, 3; (b) only event days (expiries, index days, month ends); (c) only stocks with no news that afternoon; (d) exit open, 10:00 or next close; (e) widen `k` on high market-volatility afternoons, when fills are market moves and not dislocations. Strongest expected: (b) with (c).
- **Costs:** fills on perhaps 2-5% of orders; auction both sides. The real cost is adverse selection: fills cluster on market-wide moves after the cut-off, so judge the fill-conditional return net of the SPY move.
- **Predictions:** fill-conditional overnight return of +10 to +30 bp sector-relative; near zero or negative when the fill came from a market-wide move or late news. Doubt it if fill-conditional returns are negative after removing news names.
- **Closest known effect:** closing-auction liquidity provision by market makers.
- **Priority:** A — pure liquidity provision, exact fill test from our own data, no spread paid.

#### FL13 · `close_dislocation_next_day` — fade the closing print's gap to late-day VWAP from the next open
- **Thesis:** When the closing-auction price sits far from the last half hour's VWAP on heavy auction volume, the auction absorbed a large one-sided order. Whatever is left of the dislocation at the next open keeps reverting during the day.
- **Origin:** adapted from Bogousslavsky and Muravyev (2023) (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · next open to next close (or 1-3 days).
- **Instruments and universe:** L1000.
- **Inputs and timing:** `close_auction_price`, `vwap_last30`, `close_auction_share` (whole-session fields: by the card's rule known the next session; physically public minutes after 16:00, see open questions); the next open.
- **Rule:** `g = close_auction_price / vwap_last30 − 1`, sector-relative, XS z; require `close_auction_share` above its own 60-day 90th percentile. Next session: MOO against `g` if the overnight return has not already reversed more than half of `g`; exit MOC. Long-short.
- **Variants:** (a) entry at the open (main), or after-hours at 16:05-16:30 by limit order (if the card's timing rule allows); (b) exit close, 3 days; (c) without the auction-share condition; (d) signal `close_auction_price / last_regular − 1` (the pure auction jump); (e) only if overnight return continued the dislocation.
- **Costs:** 20-40 names a day; auction to auction, 2.5 bp; needs 4 bp.
- **Predictions:** 3-6 bp from the next open, 10-20 bp if entered after hours; stronger on event days. Doubt it if nothing is left by the next open (then only (a, after-hours) matters).
- **Closest known effect:** closing-price reversal; we test what remains after the open.
- **Priority:** B — most of the reversal may be gone by the open.

#### FL14 · `day_flow_into_close` — the day's signed flow predicts the direction of closing demand
- **Thesis:** A stock bought persistently all day (tick-rule imbalance to 15:30) is likely being accumulated by an institution with more to do; the last half hour and the auction see the same sign.
- **Origin:** new; order-flow persistence follows Chordia and Subrahmanyam (2004), Lillo and Farmer (2004) (from memory).
- **Type · shape · horizon:** flow · cross-sectional · 15:30 to close.
- **Instruments and universe:** L1000, sector-neutral.
- **Inputs and timing:** `ofi_tick_1530`, `ofi_tick_1500_1530`, `volume_1530` (usable on the day at 15:30).
- **Rule:** at 15:30 signal = XS z of `ofi_tick_1530` within sector, among names with `volume_1530` above the same-window 20-day median. Long top decile, short bottom; vVWAP(3) entry, MOC exit.
- **Variants:** (a) full-day flow (main); (b) 15:00-15:30 flow only; (c) both agree; (d) flow that disagrees with the day's return (accumulation into weakness: expect the strongest continuation); (e) hold overnight to the open to see whether it is information or pressure. Strongest expected: (d).
- **Costs:** about 200 names a day; 3-4 bp round trip; needs 5 bp. Lever: tails only, netting with FL6/FL7.
- **Predictions:** 2-5 bp; stronger for mid caps and for flow against price. Doubt it if tick-rule flow is just a restatement of the return (correlation near 1) and adds nothing to FL6.
- **Closest known effect:** order-flow momentum.
- **Priority:** B — uses a same-day field we already have; the edge over plain momentum is the open question.

#### FL15 · `parent_order_footprint` — a smooth, volume-heavy drift marks a working order
- **Thesis:** A large VWAP or participation order leaves a footprint: volume above the usual curve all morning, a steady one-way drift with little noise (high "efficiency ratio"), and signed flow of one sign in most 5-minute buckets. Such orders usually run to the close; the price impact then decays over the next day or two.
- **Origin:** new; draws on metaorder impact work (Almgren et al.; Zarinelli, Treccani, Farmer and Lillo 2015; Bucci et al. 2019) (from memory).
- **Type · shape · horizon:** flow · time series per stock · 13:00 to close, then 1-2 days the other way.
- **Instruments and universe:** L1000 without news since the previous close (news days drift for other reasons).
- **Inputs and timing:** 5-minute panel to 13:00; *(build)* tick-rule signed volume per 5-minute bucket; Benzinga and EDGAR timestamps.
- **Rule:** at 13:00 trigger if (i) volume since 09:45 ≥ 2× the same window's 20-day median, (ii) efficiency ratio `|r(09:45,13:00)| / Σ|5-min returns| ≥ 0.35`, (iii) at least 70% of 5-minute buckets have flow in the drift's sign, (iv) sector-relative drift ≥ 1 σ_w. Enter with the drift, vVWAP(3); exit MOC. Second leg: MOC against the drift, exit next close.
- **Variants:** (a) decision at 11:30, 13:00, 14:30; (b) without the flow condition (bars only, no build); (c) continuation leg only, or reversal leg only; (d) reversal exit at next open, next close, 3 days; (e) volume participation tracking the U-shape closely (a VWAP algorithm) against front-loaded volume. Strongest expected: reversal leg over 1-2 days.
- **Costs:** 10-30 triggers a day; continuation leg 3-4 bp, reversal leg 2.5 bp (auctions); needs 6 bp and 5 bp.
- **Predictions:** +5-10 bp continuation to the close; −10-20 bp over the next day (impact decay of roughly a third). Stronger in mid caps and when no news explains the move. Doubt it if triggered names with news behave the same.
- **Closest known effect:** metaorder impact and decay, usually studied with proprietary order data; we infer orders from public data.
- **Priority:** B — ambitious detection; worth it because the counterparty is clearly identified.

#### FL16 · `multi_day_metaorder_and_exhaustion` — persistent multi-day flow continues, and its first break marks the reversal
- **Thesis:** Large institutional programmes run for several days. Three or more sessions of same-signed flow and morning flow of the same sign today mean the programme is live; the first day the morning flow flips, the buyer is done and impact starts to decay.
- **Origin:** new; based on long-memory of order flow (Lillo and Farmer 2004) and institutional trade persistence (Campbell, Ramadorai and Schwartz 2009) (from memory).
- **Type · shape · horizon:** flow · time series per stock · 10:00 to close; exhaustion leg 1-5 days.
- **Instruments and universe:** L1000.
- **Inputs and timing:** `ofi_tick` of prior sessions (known next session), `ofi_tick_first30` (known at 10:00), daily sector-relative returns.
- **Rule:** *live* if `ofi_tick` had the same sign and was in its own top (or bottom) tercile on each of the last 3 sessions and `ofi_tick_first30` agrees today: enter with it at 10:00 vVWAP(3), exit MOC. *Exhausted* if the 3-day condition holds but `ofi_tick_first30` has the opposite sign beyond 1 XS σ: enter against the 3-day sector-relative move at 10:00, exit at the close 3 sessions later.
- **Variants:** (a) run length 2, 3, 5 days; (b) require the 3-day sector-relative return to exceed 1.5 σ; (c) exhaustion exit 1, 3, 5 days; (d) use retail flow as the opposite side (institutions buying from retail); (e) block-volume share rising as confirmation.
- **Costs:** 20-50 names a day; 3-4 bp for the live leg; 3-4 bp for the exhaustion leg held 3 days.
- **Predictions:** live +3-6 bp to the close; exhaustion +15-30 bp over 3 days. Doubt it if flow sign runs are no more persistent than shuffled data implies.
- **Closest known effect:** order-flow persistence, short-term reversal.
- **Priority:** B — multi-day, uses existing fields, cheap to test.

#### FL17 · `end_of_day_arbitrageur_retreat` — mispriced stocks get more mispriced into the close
- **Thesis:** Arbitrageurs avoid overnight risk and trim positions before the close: they cover shorts in overpriced, hard-to-arbitrage stocks (high idiosyncratic volatility, high short interest, lottery-like) and sell their longs. So overpriced stocks outperform in the last half hour and give it back overnight and next morning.
- **Origin:** Bogousslavsky (2021), "The cross-section of intraday and overnight returns" (from memory).
- **Type · shape · horizon:** flow · cross-sectional · 15:30 to close, then close to open.
- **Instruments and universe:** all 2,000; long-short deciles on a mispricing score.
- **Inputs and timing:** daily-library characteristics from the previous session: idiosyncratic volatility, maximum daily return of the past month, short interest (2018+; short-volume ratio as proxy before), 12-month momentum, profitability, issuance.
- **Rule:** score = average XS rank of "overpricing" characteristics. At 15:30 long the most overpriced decile, short the least; vVWAP(3) in, MOC out. Second leg: MOC short the overpriced decile, cover MOO.
- **Variants:** (a) idiosyncratic volatility alone (main, the paper's cleanest case); (b) composite; (c) entry 15:00 or 15:30; (d) Fridays and pre-holiday days only (longer overnight risk); (e) second leg alone. Strongest expected: (d).
- **Costs:** daily, about 400 names if run as deciles of 2,000; 3-5 bp round trip; lever: weekly sorting, tails only, stay in L1000.
- **Predictions:** +2-4 bp in the last half hour, −3-6 bp overnight for the overpriced decile; stronger on Fridays, in high-VIX periods and for hard-to-borrow names. Doubt it if the last half hour shows no spread between deciles.
- **Closest known effect:** the paper; we add Friday and holiday conditioning and auction execution.
- **Priority:** B — documented but small against costs; valuable as a tilt.

#### FL18 · `retail_day_trader_flatten` — retail favourites that ran intraday sag into the close
- **Thesis:** Day traders don't hold overnight. A stock that surged intraday on heavy retail buying carries day-trading inventory that must be sold before the close, so it underperforms in the last half hour.
- **Origin:** new; rests on Barber and Odean-style evidence on day traders and on the retail identification of Boehmer, Jones, Zhang and Zhang (2021).
- **Type · shape · horizon:** reversal / flow · cross-sectional event · 15:30 to close.
- **Instruments and universe:** all 2,000, price under $50 emphasised (retail-heavy).
- **Inputs and timing:** `retail_volume_share_1530`, `retail_oib_1530` (usable at 15:30), `r(open, 15:30)`, `volume_1530` against normal.
- **Rule:** at 15:30 trigger if `r(open,15:30) > +2 σ_d`, `volume_1530 > 3×` normal, and the retail share of volume is in the top quintile of the stock's own history with positive `retail_oib_1530`. Short via vVWAP(3), cover MOC; hedge with the sector ETF. Mirror for crashes with retail net selling (weaker; shorting by retail is rare).
- **Variants:** (a) exit close (main) or next open (overnight continuation of the fade); (b) threshold 1.5, 2, 3 σ; (c) entry at 15:00; (d) no retail condition (control); (e) names under Rule 201 excluded. Strongest expected: main with next-open exit.
- **Costs:** 5-20 a day; these names have wide spreads (5-15 bp), so needs 15-20 bp gross; lever: auction exit, limit-order entry on upticks.
- **Predictions:** −10-30 bp to the close relative to the control (d); stronger after 2019 (zero-commission era), on Fridays. Doubt it if the control shows the same fade.
- **Closest known effect:** intraday reversal of extreme movers; adds who holds the inventory.
- **Priority:** B — a specific actor with a hard deadline; shorting cost and squeezes are the risk.

#### FL19 · `intraday_short_cover_bounce` — beaten-down, heavily shorted names bounce late as day shorts cover
- **Thesis:** Intraday short sellers who pressed a falling stock must buy back before the close, and under Rule 201 new shorts can't hit bids. A stock down sharply with heavy shorting gets net buying in the last 30-45 minutes.
- **Origin:** new; related to Diether, Lee and Werner (2009) on short-sale flow and to Rule 201 studies (from memory).
- **Type · shape · horizon:** flow · event · 15:15 to close.
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** `r(prev close, 15:15)`, the minute-bar low so far (Rule 201 trigger: a trade at or below 90% of the previous adjusted close), prior-session short-volume ratio and its 20-day z (known), short interest (2018+).
- **Rule:** at 15:15 trigger if the stock is down more than 2.5 σ_d and more than 6%, no reversal yet (`r(14:15,15:15) ≤ 0`), and the trailing 5-day short-volume ratio z > 1. Long via vVWAP(3), exit MOC, sector-ETF hedge.
- **Variants:** (a) Rule 201 triggered names only; (b) not triggered (−6% to −10%); (c) entry 15:00, 15:15, 15:30; (d) no short condition (control); (e) hold to next open.
- **Costs:** 3-10 a day; wide spreads on crash days (10-20 bp); needs 20 bp.
- **Predictions:** +10-25 bp to the close against the control; stronger without news (pure pressure) than on earnings crashes. Doubt it if the control bounces equally.
- **Closest known effect:** late-day reversal of losers.
- **Priority:** C — plausible, thin and noisy; kept as the mirror of FL18.

#### FL20 · `close_pressure_overnight_drift` — dealers are paid overnight for inventory taken at a weak close
- **Thesis:** The equity premium is earned mostly overnight, and more so after sell-offs into the close, when dealers end the day long and are paid to hold the inventory until foreign buyers arrive.
- **Origin:** Boyarchenko, Larsen and Whelan (2023), "The overnight drift"; Cliff, Cooper and Gulen (2008); Kelly and Clark (2011) (from memory).
- **Type · shape · horizon:** reversal · time series · close to next open.
- **Instruments and universe:** SPY, QQQ, IWM; sector ETFs as variants.
- **Inputs and timing:** `r(15:00, T_cut − 2)`, tick-rule flow of the ETF for 15:00-15:30 (`ofi_tick_1500_1530`, known 15:30), the day's return so far.
- **Rule:** at `T_cut − 2` if `r(15:00, T_cut − 2) < −0.75 σ_w` (main) buy MOC, sell MOO. Size ∝ the size of the late sell-off.
- **Variants:** (a) unconditional close-to-open long (baseline); (b) conditional on late sell-off (main); (c) conditional on negative signed flow in the ETF; (d) exit at 04:00-04:30 pre-market by limit, or at the open; (e) the mirror (short after late rallies: expect weaker or zero).
- **Costs:** about 60-80 a year conditional; auction to auction, about 2.5 bp; needs 4 bp.
- **Predictions:** unconditional +2-3 bp a night; conditional +8-15 bp. Asymmetric: sell-offs pay, rallies don't. Doubt it if conditional and unconditional nights are equal.
- **Closest known effect:** the paper used futures; we use ETF auctions and stock-level variants (FL11).
- **Priority:** B — documented, cheap, low capacity concerns; decays if crowded.

#### FL21 · `quarter_end_marking_the_close` — funds' big holdings are pushed in the last minutes of a quarter
- **Thesis:** At quarter ends some funds push the closing prices of stocks they hold a lot of, and funds add to winners to dress their books; the last minutes' gains reverse on the first day of the new quarter.
- **Origin:** Carhart, Kaniel, Musto and Reed (2002), "Leaning for the tape"; Hu, McLean, Pontiff and Wang (2014) (from memory).
- **Type · shape · horizon:** calendar · cross-sectional · last 30 minutes of the quarter, then overnight to next close.
- **Instruments and universe:** all 2,000; expected in S1000 and in quarter-to-date winners with high institutional ownership.
- **Inputs and timing:** quarter-to-date sector-relative return to the previous close; 13F ownership concentration (lagged per its card); minute bars on the day.
- **Rule:** last session of each quarter (and month, weaker). Leg 1 at 15:30: long the top decile of `QTD return rank × institutional concentration rank`, short the sector ETF; exit MOC. Leg 2 at `T_cut − 2`: MOC short the names of that decile with `r(15:30, T_cut − 2) > 0`, cover MOO or MOC of the first session of the new quarter.
- **Variants:** (a) quarter ends only; (b) all month ends; (c) year end only (strongest in the paper); (d) small against large caps; (e) leg 2 exit open or close.
- **Costs:** 4 (or 12) days a year, 100-200 names; leg 2 is auction to auction; needs 5 bp.
- **Predictions:** leg 1 +5-15 bp; leg 2 +10-30 bp reversal; weaker after 2012 than in the paper's 1990s sample (enforcement). Doubt it if the first day of the quarter shows no reversal in the pushed names.
- **Closest known effect:** the papers; we add the stock-level predictor and the auction trade.
- **Priority:** B — few days a year, but big effects where it lives.

#### FL22 · `vol_control_deleveraging_close` — volatility-targeting funds sell at the close the day after a shock
- **Thesis:** Volatility-control and risk-parity strategies cut exposure after realised volatility jumps, with a one-day lag and mostly at the close. After a large index move, the next session's last hour carries their selling (after a calm stretch, slow buying).
- **Origin:** new as an intraday rule; related to work on volatility-managed portfolios (Moreira and Muir 2017) and to practitioner accounts of vol-control flows.
- **Type · shape · horizon:** flow · time series · 15:00 to close on day t+1.
- **Instruments and universe:** SPY, QQQ, IWM.
- **Inputs and timing:** SPY daily returns through the previous session (known at the open); VIX previous close.
- **Rule:** if `|SPY return|` yesterday exceeded 2 σ_d(60-day) and yesterday's 20-day realised volatility rose by more than 15% in one day: short SPY at 15:00 vVWAP(3), cover MOC. 
- **Variants:** (a) entry 15:00 or 15:30; (b) trigger on down days only, or either sign (vol targeters sell after large up moves too); (c) days t+1 and t+2; (d) fade at the close: MOC long, exit next open (pair with FL20); (e) trigger on a 5-day realised-volatility jump.
- **Costs:** 10-20 a year; trivial costs; the problem is statistical power.
- **Predictions:** −5-15 bp in the last hour on t+1; reversal overnight. Doubt it if up-shock and down-shock days differ in sign (then it is plain momentum, not vol control).
- **Closest known effect:** FL4 (same-day momentum); this is cross-day and sign-independent.
- **Priority:** C — few events, and the flow's timing is uncertain.

## B. Overnight and the open

#### FL23 · `overnight_return_persistence` — stocks that earn their returns overnight keep doing so
- **Thesis:** Different clienteles trade at the open and during the day. A stock whose past month's return came overnight (bought by the clientele that trades at the open) keeps earning overnight and losing intraday, and the reverse. The pattern is very persistent.
- **Origin:** Lou, Polk and Skouras (2019), "A tug of war: overnight versus intraday expected returns" (from memory).
- **Type · shape · horizon:** momentum (in the overnight component) · cross-sectional · close to open.
- **Instruments and universe:** L1000 (auction liquidity), dollar- and sector-neutral.
- **Inputs and timing:** daily opens and closes of the last 21-63 sessions (adjusted; known at the previous close; today's value is not needed).
- **Rule:** signal = sum of `r_on` over the last 21 sessions (to yesterday), XS z within sector. At `T_cut − 2`: MOC long the top decile, short the bottom; exit MOO next session.
- **Variants:** (a) lookback 5, 21 (main), 63 sessions; (b) signal `Σ r_on − Σ r_oc` (the tug-of-war spread); (c) same weekday's overnight returns only; (d) skip names with earnings tonight or tomorrow morning; (e) hold close to 10:00 instead of to the open print. Strongest expected: (a, 21) with (d).
- **Costs:** daily, 200 names, auction to auction about 2.5 bp; the paper's spread is roughly 5-10 bp a night between extreme deciles before costs.
- **Predictions:** +4-8 bp a night decile spread; stronger for retail-heavy, high-attention and hard-to-arbitrage names. Doubt it if the spread halves when earnings nights are removed, or is absent in L300.
- **Closest known effect:** the paper; our contribution is exact auction prices (`open_auction_price`, `close_auction_price`) in place of the first and last quotes, which is where such results often die.
- **Priority:** A — large documented effect, and auctions are the only place it could survive costs.

#### FL24 · `intraday_return_persistence` — the mirror: past intraday winners keep winning from open to close
- **Thesis:** As FL23, for the intraday component: names with high trailing open-to-close returns continue to earn open to close.
- **Origin:** Lou, Polk and Skouras (2019) (from memory).
- **Type · shape · horizon:** momentum · cross-sectional · open to close.
- **Instruments and universe:** L1000.
- **Inputs and timing:** past 21 sessions' `r_oc` (known at the previous close).
- **Rule:** signal = `Σ r_oc` over 21 sessions, XS z within sector. MOO long top decile, short bottom; exit MOC.
- **Variants:** (a) lookbacks 5, 21, 63; (b) combined with FL23 as one book that flips at each auction (long overnight-type names at night, intraday-type names by day); (c) entry at 09:45 instead of the auction; (d) exclude earnings days.
- **Costs:** as FL23.
- **Predictions:** +4-8 bp a day; (b) should have low turnover in names because the two signals are negatively correlated. Doubt it if the intraday leg vanishes with auction prices.
- **Closest known effect:** as FL23.
- **Priority:** B — same paper, but intraday returns are noisier and open-auction prices are more contested.

#### FL25 · `beta_by_night_and_day` — high beta is paid overnight and charged during the day
- **Thesis:** High-beta stocks earn positive returns overnight and negative returns intraday; the security market line slopes up at night and down by day. Whatever the cause (leverage-constrained investors buying beta at the open, or day-time speculation), it implies a book that flips sign at each auction.
- **Origin:** Hendershott, Livdan and Rösch (2020), "Asset pricing: a tale of night and day" (from memory).
- **Type · shape · horizon:** calendar · cross-sectional · close to open, and open to close.
- **Instruments and universe:** L1000; beta-sorted deciles, dollar-neutral (so net long beta at night, net short by day) or hedged with SPY to isolate the convexity.
- **Inputs and timing:** market beta from the daily library (previous session).
- **Rule:** MOC long the top beta quintile and short the bottom, exit MOO; at the same open MOO the opposite book, exit MOC. So each name is traded only at auctions, and the two books net: the position simply flips.
- **Variants:** (a) night leg only; (b) day leg only; (c) dollar-neutral or beta-neutral; (d) excluding macro-release mornings and FOMC days; (e) other characteristics the same way: idiosyncratic volatility, size, momentum (Lou et al. find momentum is earned overnight).
- **Costs:** two auction trades a day per name, about 2.5 bp per leg; the paper's high-minus-low beta return is of the order of 5-10 bp per leg.
- **Predictions:** night leg +4-8 bp, day leg +3-6 bp (on the flipped book); stronger month-ends aside, weaker on macro days. Doubt it if a dollar-neutral night leg is explained by SPY's own overnight drift times the beta gap.
- **Closest known effect:** the paper; overlaps FL20 (market overnight drift) through net beta.
- **Priority:** B — large in the paper; unclear how much is index drift in disguise.

#### FL26 · `attention_open_overpricing` — attention stocks open too high and fade through the day
- **Thesis:** Retail investors place buy orders overnight for stocks that caught attention the day before (extreme return, volume spike, news); these execute at the open, lifting the opening price, which then reverts during the day.
- **Origin:** Berkman, Koch, Tuttle and Zhang (2012), "Paying attention: overnight returns and the hidden cost of buying at the open"; Barber and Odean (2008) (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · open to close (or to 11:00).
- **Instruments and universe:** all 2,000; short leg must be borrowable, so exclude the threshold list and (2018+) the top short-interest decile as a variant.
- **Inputs and timing:** yesterday's absolute sector-relative return, volume against 20-day median, Benzinga article count yesterday and overnight (`published` before 09:25), yesterday's `retail_volume_share` (known today); today's `r_on` is only known at the open, so the auction entry can't condition on it.
- **Rule:** attention score = average XS rank of yesterday's `|return|`, abnormal volume and article count. MOO short the top 5% by attention, long the bottom half (or short SPY-beta hedge instead); exit MOC.
- **Variants:** (a) MOO entry, unconditional on the gap (main); (b) entry at 09:35 vVWAP(2) only if `r_on > 0` sector-relative (the paper's high-open condition, costlier entry); (c) exit 11:00, 13:00 or close; (d) only after up days (attention with good news); (e) high-retail-share names only. Strongest expected: (b)+(e) gross, (a) net.
- **Costs:** 100 shorts a day; MOO to MOC about 2.5 bp; (b) pays the open's wide spread, about 6-8 bp round trip.
- **Predictions:** −5-12 bp open to close for the attention tail; most of it by 11:00; stronger in high-sentiment periods (2020-2021), for low-priced names. Doubt it if the fade is absent when measured from the auction price (it could be an artefact of first-quote midpoints).
- **Closest known effect:** the paper; also the negative overnight-intraday correlation in Lou et al.
- **Priority:** A — forced timing (retail overnight orders execute at the open), auction execution, large sample.

#### FL27 · `retail_flow_open_pressure` — yesterday's retail buying predicts a rich open
- **Thesis:** Retail order flow is persistent from day to day. Stocks with extreme retail net buying yesterday get more of it queued for today's open, so they open rich and fade; the mirror for net selling is weaker.
- **Origin:** new; persistence of retail flow from Boehmer, Jones, Zhang and Zhang (2021) (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · open to midday or close.
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** `retail_oib`, `retail_volume_share` of the previous session (known today), their 20-day z-scores.
- **Rule:** signal = z of yesterday's `retail_oib` × rank of `retail_volume_share`. MOO short the top 5%, long the bottom 5%; exit 11:00 vVWAP(3) (main) or MOC.
- **Variants:** (a) exits 10:30, 11:00, close; (b) 3-day cumulative retail flow; (c) an overnight leg in front of it: MOC long the top 5% by today's `retail_oib_1530` (known at 15:30; the full-session field is only known the next day), exit MOO; (d) interact with FL26's attention score. Strongest expected: (c) plus the open fade as one round trip (long overnight, short by day).
- **Costs:** 100 names a side; auction in, one mid-morning spread out, 3-4 bp.
- **Predictions:** overnight +3-6 bp for heavy retail buying; open-to-11:00 −4-8 bp. Doubt it if retail flow predicts positive intraday returns (as it does at weekly horizons in BJZZ): then the story is information, not pressure.
- **Closest known effect:** BJZZ weekly predictability; ours is the within-day shape.
- **Priority:** B — uses the retail fields at a horizon nobody has published on.

#### FL28 · `opening_auction_liquidity_provision` — resting limit-on-open orders away from the pre-market price
- **Thesis:** The opening auction absorbs the overnight accumulation of market orders with little price-sensitive interest. LOO orders placed away from the last pre-market price fill only on dislocated opens and earn the first hour's reversion.
- **Origin:** new; related to opening-price reversal (Stoll and Whaley 1990; Amihud and Mendelson 1987) (from memory).
- **Type · shape · horizon:** liquidity provision · time series per stock · open to 10:00-10:30.
- **Instruments and universe:** all 2,000; names with pre-market trades in 09:00-09:27 so a reference price exists; no news or filing since the previous close.
- **Inputs and timing:** last pre-market trade before 09:27 (minute bars), SPY pre-market move over the same span, `open_auction_price` to judge fills (LOO buy at *p* fills at the auction price if it is below *p*), Benzinga and EDGAR timestamps.
- **Rule:** at 09:27 reference `P = last pre-market price`. Place LOO buy at `P (1 − k σ_on)` and LOO sell at `P (1 + k σ_on)`, `σ_on` = the stock's overnight volatility × sqrt of the share of the night remaining (a small number; main `k` such that the offset is about 40-60 bp for a typical mid cap). If filled, exit at 10:00 vVWAP(3); hedge net fills with SPY at 09:31.
- **Variants:** (a) offsets 30, 50, 80 bp or volatility-scaled; (b) exits 09:45, 10:00, 10:30, close; (c) reference = previous close adjusted by beta × SPY pre-market move for names with no pre-market trade; (d) only triple-witching and index days; (e) names with a wide trailing open-auction dislocation history.
- **Costs:** auction entry (no spread), exit about 3-4 bp at 10:00; adverse selection from news we can't see (wire releases not in Benzinga) is the main risk.
- **Predictions:** fill-conditional +10-25 bp to 10:00 sector-relative; negative when filled on market-wide gaps after 09:27. Doubt it if fills are followed by continuation on average (then fills are informed).
- **Closest known effect:** opening reversal.
- **Priority:** B — same idea as FL12 at the noisier auction; more adverse selection.

#### FL29 · `gap_liquidity_vs_information` — thin-volume gaps fade, heavy-volume gaps go
- **Thesis:** An overnight gap made on little pre-market volume and no news is a liquidity artefact of the opening auction and fades in the first hour; a gap with heavy pre-market volume and news reflects information that the auction has only partly absorbed, and continues.
- **Origin:** new as a flow-conditioned rule; gap fade and gap continuation are classic trader lore.
- **Type · shape · horizon:** reversal and momentum by condition · cross-sectional event · 09:35 to 10:30 (fade) or to close (go).
- **Instruments and universe:** L1000.
- **Inputs and timing:** sector-relative `r_on` using `open_auction_price` (known at the print), pre-market volume 04:00-09:29 against its 20-day median, `open_auction_volume` against its median, Benzinga and EDGAR items between the previous 16:00 and 09:30.
- **Rule:** at 09:35, among names with sector-relative `|r_on| > 1.5 σ_on`: *fade* those with pre-market volume below the median, open-auction volume below 1.5× median and no news (enter against the gap, vVWAP(3) from 09:35, exit 10:30); *go* with those with pre-market volume above 5× median and news (enter with the gap, exit MOC).
- **Variants:** (a) entry 09:31, 09:35, 09:45; (b) fade exit 10:00, 10:30, 12:00; (c) the first 5 minutes' direction as a confirmation; (d) thresholds 1, 1.5, 2.5 σ; (e) fade entered at the auction itself with a LOO (FL28).
- **Costs:** 20-60 a day; open-hour spreads make the round trip 6-9 bp; needs 10-12 bp.
- **Predictions:** fade +8-15 bp, go +10-20 bp; the split by pre-market volume should change the sign. Doubt it if both groups fade or both continue.
- **Closest known effect:** gap fade; adds the volume and news split.
- **Priority:** B — sign-switching by an observable flow variable is a clean test.

#### FL30 · `delayed_open_imbalance_fade` — a late opening print signals an imbalance that overshoots
- **Thesis:** On NYSE a stock with a large opening imbalance opens late, while the DMM looks for the other side. A print well after 09:30 with a gap is a sign of one-sided market-on-open flow; the auction price overshoots and reverts over the next minutes.
- **Origin:** new (uses `open_auction_time`, which papers rarely have).
- **Type · shape · horizon:** reversal · event · 5-30 minutes after the print.
- **Instruments and universe:** NYSE-listed names in L1000.
- **Inputs and timing:** `open_auction_time`, `open_auction_price`, `open_auction_volume` (known at the print); sector ETF move from 09:30 to the print.
- **Rule:** trigger if the opening print comes later than 09:32:00 (main; tune 09:31-09:35), no news since the previous close, and the gap net of beta × the sector ETF move up to the print exceeds 1 σ_on. Enter against the gap with vVWAP(2) starting the minute after the print; exit 30 minutes later.
- **Variants:** (a) delay thresholds 1, 2, 5 minutes; (b) with news (expect continuation instead); (c) exits 10, 30, 60 minutes; (d) auction volume above 3× normal; (e) before and after NYSE's opening rule changes (a regime split by year).
- **Costs:** 5-20 a day; open spreads, 6-9 bp round trip; needs 12 bp.
- **Predictions:** +10-20 bp reversion; stronger with larger delay. Doubt it if delays are mostly news-driven (earnings) and we can't filter them.
- **Closest known effect:** opening reversal.
- **Priority:** C — small, clean, depends on a field needing validation.

#### FL31 · `first_half_hour_flow_continuation` — one-sided opening flow keeps coming
- **Thesis:** Institutions start the day's orders at the open. A strongly one-sided first half hour (tick-rule imbalance) with the price not yet moved much means a patient buyer or seller who will keep working for hours.
- **Origin:** new; order-splitting literature.
- **Type · shape · horizon:** flow · cross-sectional · 10:00 to 13:00 or close.
- **Instruments and universe:** L1000, sector-neutral.
- **Inputs and timing:** `ofi_tick_first30` (known 10:00), `r(open, 10:00)`, first-half-hour volume against normal.
- **Rule:** at 10:00, signal = XS z of `ofi_tick_first30` within sector minus the part explained by `r(open,10:00)` (cross-sectional regression residual computed at 10:00 on that day's data only). Long top decile, short bottom; vVWAP(3) from 10:00, exit 13:00 (main) or MOC.
- **Variants:** (a) raw flow; (b) residual flow (main: flow the price has not yet answered); (c) exit 11:30, 13:00, close; (d) high first-half-hour volume only; (e) agree with yesterday's flow (FL16).
- **Costs:** 200 names a day; 4-5 bp round trip (10:00 spreads are still elevated); needs 6 bp.
- **Predictions:** +3-6 bp to 13:00 for residual flow; raw flow weaker. Doubt it if residual flow predicts reversal (then it is passive absorption of a move that is over).
- **Closest known effect:** order-flow momentum.
- **Priority:** B — existing same-day field, direct test.

#### FL32 · `intraday_loser_overnight_bounce` — the day's sector-relative losers are bought back overnight
- **Thesis:** Intraday selling pressure is absorbed by liquidity providers who are paid through the overnight return: the cross-section of the day's open-to-cut-off returns reverses from the close to the next open.
- **Origin:** adapted from Lou, Polk and Skouras (2019) (intraday and overnight components are negatively related) and from daily short-term reversal (Lehmann 1990; Nagel 2012) (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · close to next open.
- **Instruments and universe:** L1000, sector-neutral.
- **Inputs and timing:** `r(open, T_cut − 2)` sector-relative; no-news filter from Benzinga and EDGAR timestamps for the session.
- **Rule:** at `T_cut − 2` rank sector-relative `r(open, T_cut − 2)/σ_d`. MOC long the bottom decile, short the top; exit MOO.
- **Variants:** (a) all names; (b) no-news names (main); (c) exit open, 10:00, next close (the classic daily reversal); (d) scaled by VIX (liquidity provision pays more in stress, Nagel); (e) volume-weighted: big volume losers only.
- **Costs:** 200 names a day; auction to auction, 2.5 bp.
- **Predictions:** +3-6 bp a night; much larger when VIX is high. Doubt it if the overnight leg is zero and all the reversal comes the next day (then use (c)).
- **Closest known effect:** daily reversal; here cut into the overnight piece and traded in auctions. FL11 is the same trade restricted to the last 45 minutes.
- **Priority:** B — a baseline every other close trade should be compared with.

#### FL33 · `expiry_open_dislocation` — the special opening on monthly and quarterly expiries distorts single-stock opens
- **Thesis:** Index options and futures settle on the opening prices of the third Friday (the special opening quotation). Index arbitrageurs unwind stock baskets at the open, so opening-auction volume is huge and S&P 500 members' opening prices are pushed together in one direction; the push reverts within the first half hour.
- **Origin:** adapted from Stoll and Whaley (1987, 1991) on expiration-day effects (from memory); the member-against-non-member design is new.
- **Type · shape · horizon:** calendar · cross-sectional · open to 10:00.
- **Instruments and universe:** estimated S&P 500 members against matched non-members in L1000; SPY.
- **Inputs and timing:** expiry calendar; `open_auction_price`, `open_auction_volume`; pre-market reference (last trade before 09:27) and SPY pre-market move; estimated membership (`sp500_members_pit`).
- **Rule:** on third Fridays, at 09:32 compute for each member `x = open_auction_price / P_0927 − 1 − beta × SPY move(09:27 → 09:31)`. The cross-sectional mean of `x` over members is the basket push. Trade against it: if positive, short SPY (or the 50 members with the largest `x` and abnormal auction volume) at 09:32 vVWAP(2), cover 10:00.
- **Variants:** (a) quarterly expiries only; (b) all monthly; (c) single-stock version against basket version; (d) exits 09:45, 10:00, 10:30; (e) entered at the auction with LOO offsets (FL28).
- **Costs:** 12 days a year, open spreads; needs 8-10 bp.
- **Predictions:** reversion of half the basket push, 5-15 bp; non-members show none. Doubt it if members and non-members look alike.
- **Closest known effect:** expiration-day reversal, documented in the 1980s; unknown in 2012-2023.
- **Priority:** B — few days, but the forced flow is certain and dated.

#### FL34 · `margin_call_morning_capitulation` — forced selling peaks the morning after a multi-day slide
- **Thesis:** Margin calls go out overnight after large falls and are met or liquidated the next morning. After a multi-day slide, selling is forced and price-insensitive in the first 60-90 minutes; once it is done the market recovers in the afternoon.
- **Origin:** new as a rule; the idea of "turnaround Tuesday" and liquidation cascades is trader lore; related to Brunnermeier and Pedersen (2009).
- **Type · shape · horizon:** flow · time series and cross-sectional · 10:30 to close.
- **Instruments and universe:** SPY, IWM; and the stocks most exposed: retail-heavy, high-beta, biggest 3-day losers.
- **Inputs and timing:** 3-day returns to the previous close; today's `r(prev close, 10:30)`; retail share (previous session).
- **Rule:** if SPY fell more than 4% over the previous 3 sessions and is down again at 10:30 by more than 0.5 σ_d: buy SPY at 10:30 vVWAP(3), sell MOC. Stock version: same days, long the decile of names with the worst 3-day return × highest retail share, hedged with SPY.
- **Variants:** (a) entry 10:00, 10:30, 11:30; (b) require a first-hour volume spike (capitulation); (c) SPY down or regardless of the morning's sign; (d) Mondays only; (e) hold overnight.
- **Costs:** 5-15 days a year; cheap in SPY; stock leg 6-10 bp in stressed spreads.
- **Predictions:** +20-50 bp on trigger days (high variance); stock leg +30-60 bp against SPY. Doubt it if the morning's sign is irrelevant (then it is plain mean reversion after falls).
- **Closest known effect:** daily index reversal after large drops.
- **Priority:** B — rare, large, mechanically timed.

#### FL35 · `weekend_short_covering` — short sellers cover late on Friday and re-short on Monday
- **Thesis:** Speculative short sellers dislike unbounded weekend risk: they cover on Friday afternoon and re-open on Monday morning. Heavily shorted stocks outperform late Friday and underperform early Monday.
- **Origin:** Chen and Singal (2003), "Role of speculative short sales in price formation: the case of the weekend effect" (from memory).
- **Type · shape · horizon:** calendar · cross-sectional · Friday 14:00 to close; Monday open to 12:00.
- **Instruments and universe:** L1000; top against bottom short-interest quintile (2018+), or trailing 20-day short-volume ratio rank (2012+).
- **Inputs and timing:** short interest by its `known` date; short-volume ratio (previous session).
- **Rule:** Fridays (and the session before a holiday) at 14:00: long the top quintile by short interest, short the bottom, sector-neutral; exit MOC. Mondays: MOO the opposite book, exit 12:00.
- **Variants:** (a) Friday leg only; (b) Monday leg only; (c) long weekends only; (d) high-VIX weeks; (e) entry Friday 15:00.
- **Costs:** weekly; 3-4 bp per leg.
- **Predictions:** +2-5 bp each leg; stronger before long weekends and in volatile markets. Doubt it if other weekdays show the same afternoon pattern.
- **Closest known effect:** weekend effect.
- **Priority:** C — the weekend effect has faded since the paper's sample; kept because the test is cheap.

#### FL36 · `open_auction_volume_surprise` — abnormal opening-auction volume without a gap marks an institutional programme
- **Thesis:** A stock with several times its normal opening-auction volume but a small gap has a large, price-insensitive but matched open order: typically a fund rebalance or a transition trade that continues through the day in the direction revealed by the first minutes.
- **Origin:** new.
- **Type · shape · horizon:** flow · event · 09:45 to close.
- **Instruments and universe:** L1000, no news.
- **Inputs and timing:** `open_auction_volume` against its 20-day median (known at the print), `r(open, 09:45)`, *(build, optional)* signed flow 09:30-09:45.
- **Rule:** trigger if open-auction volume > 4× median, sector-relative `|r_on| < 0.5 σ_on`, no news. At 09:45 go with the sign of sector-relative `r(open auction price, 09:45)` if it exceeds 0.5 σ_w; exit MOC.
- **Variants:** (a) thresholds 3×, 4×, 6×; (b) direction from the first 15 minutes' signed flow; (c) exit 12:00 or close; (d) expiry and index days excluded (auction volume is high for all); (e) the same on the *previous* day's closing-auction volume surprise (FL95).
- **Costs:** 10-30 a day; 5-7 bp round trip.
- **Predictions:** +5-10 bp; sign uncertain enough that a reversal finding would be informative too. Doubt it if the trigger adds nothing to FL31.
- **Closest known effect:** none direct.
- **Priority:** C — speculative use of a rare field.

#### FL37 · `split_day_retail_open` — the first day at a lower price draws retail buying at the open
- **Thesis:** On the execution day of a forward split, retail investors who wanted a lower price buy at the open, and the stock opens rich and fades; over the next days retail ownership rises and intraday reversal strengthens.
- **Origin:** new as an intraday rule; split effects on clientele follow Schultz (2000) and Dyl and Elliott (2006) (from memory).
- **Type · shape · horizon:** calendar · event · open to close on the execution day.
- **Instruments and universe:** universe names with a forward split of at least 2-for-1 (`execution_date`; no announcement date is needed).
- **Inputs and timing:** split table (execution day known in advance in reality; in our data only the day itself, which is enough for a same-day trade decided before the open if the split is treated as known from the prior session's close: flag this assumption).
- **Rule:** on the execution day MOO short, cover MOC, hedged with the sector ETF.
- **Variants:** (a) open to close; (b) 09:35 entry conditional on a positive sector-relative gap; (c) days +1 to +5; (d) reverse splits, opposite sign (forced selling by funds with price floors); (e) large caps only.
- **Costs:** about 10-40 events a year; auction to auction.
- **Predictions:** −20-50 bp on the day for forward splits; high variance. Doubt it if the day's return is positive (splits momentum).
- **Closest known effect:** split ex-date returns (historically positive at daily horizon: so this thesis bets on the intraday shape, not the day's sign).
- **Priority:** C — few events; cheap to test.

#### FL38 · `european_close_inflection` — the morning trend loses its sponsor when Europe closes
- **Thesis:** European investors and dealers are active in US stocks until the European close at 11:30 New York time. Morning trends partly driven by their flow stall or reverse after it. For three to four weeks a year the clocks differ and the European close falls at 12:30: a natural experiment.
- **Origin:** new as a rule; the 11:30 inflection is trader lore.
- **Type · shape · horizon:** calendar · time series · 11:30 to 13:00.
- **Instruments and universe:** SPY, QQQ, IWM; stocks with high foreign revenue or sector tilt as a variant.
- **Inputs and timing:** `r(09:30, 11:30)` and its last-hour part; the calendar of US and European daylight-saving switches (public rule).
- **Rule:** at 11:30 (12:30 in mismatch weeks): if `|r(10:00, 11:30)| > 1 σ_w`, enter against it; exit 13:00.
- **Variants:** (a) fade (main) or follow; (b) month-end days only (the 16:00 London FX fix at 11:00 New York brings hedging flows); (c) mismatch weeks used as the test: the inflection should move an hour; (d) exit 12:30, 13:00, 14:00.
- **Costs:** 80-100 a year on SPY; 1 bp.
- **Predictions:** −2-4 bp of reversal; the mismatch-week shift is the real test. Doubt it if the inflection stays at 11:30 in mismatch weeks.
- **Closest known effect:** none published that I know of.
- **Priority:** C — weak prior, elegant falsification.

## C. Index events, ETF mechanics and fund calendars

#### FL39 · `sp500_add_announcement_to_effective` — buy additions at the first open, sell to index funds at the effective close
- **Thesis:** S&P announces changes after the close; index funds buy at the close before the effective date. Between the two, additions drift up as arbitrageurs position and demand curves slope down; deletions drift down.
- **Origin:** Shleifer (1986), Harris and Gurel (1986), Beneish and Whaley (1996), Chen, Noronha and Singal (2004); the weakening since 2010 is in Greenwood and Sammon (2022, working paper) (from memory).
- **Type · shape · horizon:** event · event-triggered · days (median 6 calendar days).
- **Instruments and universe:** S&P 500 additions and deletions in `events_sp500` with `announce_basis = 'citation'`; hedge with SPY or the sector ETF.
- **Inputs and timing:** `known` (session after `announced`), `last_before`, `effective`. Never `trade_day` or the `sp_change` flag (hindsight).
- **Rule:** additions: MOO long on `known`, exit MOC on `last_before`. Deletions (not acquisition-related: filter on `reason`): MOO short on `known`, cover MOC on `last_before`. Skip rows with `known = effective`.
- **Variants:** (a) entry at the open (main), at 10:00, or at the close of `known`; (b) exit one session earlier (crowded exits come early); (c) additions from outside the S&P 400 (migrations up from the 400 have offsetting selling: can't be identified without 400 data; proxy with market-cap rank); (d) scale by index demand relative to volume: market cap × float share / dollar volume; (e) exit on `effective` close as the timing check.
- **Costs:** about 20 additions and 10 clean deletions a year; auction both sides; irrelevant against the expected move.
- **Predictions:** additions +1-3% to the effective close in 2012-2016, less later; deletions −1-3% and noisier. Most of the announcement jump happens before the first open, so what remains may be small. Doubt it if the post-open drift is zero after 2017.
- **Closest known effect:** the index effect.
- **Priority:** B — famous and decayed, but the base for FL40-FL41 and exactly dated.

#### FL40 · `sp500_effective_day_path` — the intraday path on the index trade day, and the reversal after
- **Thesis:** On the last day before the change, index funds buy additions at the close in enormous size. Arbitrageurs who hold the stock for them sell into the auction; the price runs up during the afternoon, peaks at the close, and falls over the next days. Deletions mirror it.
- **Origin:** adapted from Lynch and Mendenhall (1997) and Chen et al. (2004) (from memory); the intraday decomposition is new.
- **Type · shape · horizon:** event · event-triggered · 13:00 to close on `last_before`; then close to +1 to +5 days.
- **Instruments and universe:** as FL39.
- **Inputs and timing:** `last_before` (known in advance when `known < effective`), minute bars on the day.
- **Rule:** leg 1 on `last_before`: additions long at 13:00 vVWAP(3), exit MOC, hedged with SPY; deletions short. Leg 2: additions MOC short on `last_before`, cover MOC 3 sessions later; deletions MOC long, exit 3 sessions later (skip acquisition deletions).
- **Variants:** (a) leg 1 entry at the open, 13:00 or 15:00; (b) leg 2 exit next open, +1, +3, +5 days; (c) condition leg 2 on the size of the run-up since `known`; (d) test `effective` instead of `last_before` (the 12% of rows where the source's date convention differs); (e) quarterly-rebalance Fridays against ad hoc dates.
- **Costs:** as FL39.
- **Predictions:** leg 1 +20-50 bp for additions; leg 2 +50-100 bp reversal over 3 days; deletions larger and noisier (deleted names bounce: Chen et al. found a full rebound). Doubt it if additions keep rising after the effective close.
- **Closest known effect:** post-inclusion reversal.
- **Priority:** B — sharply timed; the deletion bounce is the leg I would bet on.

#### FL41 · `sp500_announcement_after_hours` — trade the announcement in the after-hours session
- **Thesis:** The announcement comes around 17:15, when only the thin after-hours session is open. Part of the jump is made there and part at the next open; if after-hours prices under-react (few participants) there is a drift from the first after-hours trades to the next open, and if they over-react (retail chasing) there is a fade.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · minutes after the announcement to the next open.
- **Instruments and universe:** S&P 500 additions (and deletions).
- **Inputs and timing:** `announced` date; the minute comes from the first Benzinga article naming the change (`published`) or, without one, the first after-hours minute after 17:00 with volume above 10× the stock's normal after-hours minute. After-hours minute bars to 20:00.
- **Rule:** at the detected time *t0* + 2 min, buy additions with a limit at the last after-hours price + 0.3% (fill judged from later after-hours trades at or below the limit); exit MOO next session.
- **Variants:** (a) exit at the open, at 10:00, or hold into FL39; (b) entry delay 2, 10, 30 minutes; (c) deletions short (borrow permitting); (d) fade instead when the after-hours jump exceeds 6%; (e) detection from bars only (no news), which also catches S&P 400/600 changes (FL96).
- **Costs:** after-hours spreads are wide (20-50 bp): this needs 50+ bp, which the event has.
- **Predictions:** +50-150 bp from first after-hours fills to the next open for additions from outside the S&P 400; near zero for 400-to-500 migrations. Doubt it if the after-hours price already equals the next open on average.
- **Closest known effect:** index effect, announcement leg.
- **Priority:** B — the largest leg of the index effect is the one daily data cannot reach.

#### FL42 · `russell_reconstitution_migrations` — predicted movers between the Russell 1000 and 2000
- **Thesis:** A stock moving down from the Russell 1000 to the 2000 goes from a tiny weight in a big index to a large weight in a small one: net index buying. Moving up is the reverse. The flows are predictable from market caps on the rank day and are executed at the close of the reconstitution Friday.
- **Origin:** Chang, Hong and Liskovich (2015); Madhavan (2003) (from memory).
- **Type · shape · horizon:** event · cross-sectional · rank day to effective close (weeks), plus the effective day's afternoon.
- **Instruments and universe:** predicted migrants from the existing proxy (`russell_migrations`); long down-movers, short up-movers, hedged with IWM against SPY.
- **Inputs and timing:** `rank_day`, `preliminary`, `effective` (calendar public in advance); point-in-time market caps on the rank day.
- **Rule:** at the open after `rank_day`, MOO long predicted 1000→2000 movers and short 2000→1000 movers, weight ∝ predicted demand / dollar volume; exit MOC on `effective`. Intraday leg: on `effective`, enter at 14:00, exit MOC.
- **Variants:** (a) entry after rank day, or after `preliminary` (lists public, our proxy still an estimate); (b) exit one or two sessions before `effective` (the trade is crowded and has been reported to peak early); (c) only names far from the band edges (high confidence); (d) the intraday leg alone; (e) reversal: MOC the opposite on `effective`, exit +5 days.
- **Costs:** once a year, 50-150 names, mid and small caps; costs small against a multi-week hold.
- **Predictions:** +1-3% long-short from rank day to effective in 2012-2016, weaker later; reversal of a third after. Doubt it if predicted movers show no abnormal closing volume on `effective` (then the proxy is wrong).
- **Closest known effect:** Russell reconstitution effect.
- **Priority:** B — once a year and crowded; the proxy's accuracy is the risk.

#### FL43 · `russell_day_close_reversal` — reconstitution-day closing dislocations revert on Monday
- **Thesis:** The reconstitution close is the heaviest auction of the year. Any stock whose price is pushed between the cut-off and the close, whatever the reason, reverts when normal trading resumes.
- **Origin:** adapted from Madhavan (2003) (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · Friday 15:59 to Monday open or close.
- **Instruments and universe:** all 2,000 on the reconstitution Friday.
- **Inputs and timing:** as FL10/FL12 on `effective`.
- **Rule:** run FL12 (LOC offsets) and FL10 (15:59 entry against the post-publication drift) on this day with wider offsets (k = 3) and exit at Monday's open (main) or close.
- **Variants:** (a) LOC or 15:59 entry; (b) exit Monday open, Monday close, +3 days; (c) only names near the 1000/2000 boundary; (d) only S1000; (e) entry Monday MOO against `close_auction_price / vwap_last30 − 1` (FL13 logic).
- **Costs:** one day a year, up to 2,000 names; auction costs.
- **Predictions:** fill-conditional +30-80 bp. Doubt it if dislocations continue on Monday (late index flow).
- **Closest known effect:** FL10-FL13 on the day they should be strongest.
- **Priority:** B — one day a year, but it validates the whole close-dislocation family.

#### FL44 · `index_event_day_auction_reversal` — the same on MSCI days, quarterly expiries and S&P quarterly rebalances
- **Thesis:** MSCI's four rebalance days and the four quarterly expiry Fridays (which carry the S&P quarterly share and float rebalance) have closing auctions several times normal size. Closing dislocations on these days are larger and revert more.
- **Origin:** new as a pooled calendar rule.
- **Type · shape · horizon:** reversal · cross-sectional · close to next open or close.
- **Instruments and universe:** L1000.
- **Inputs and timing:** event flags from `calendar.calendar` (MSCI, quarterly expiry; never `sp_change`); otherwise as FL11/FL12.
- **Rule:** run FL11 (MOC against the 15:00-to-cut-off sector-relative move) and FL12 on flagged days only, with exit MOO or MOC next session.
- **Variants:** (a) each event type alone; (b) all pooled; (c) exit open or close; (d) month ends added; (e) comparison with the five sessions before and after as the control.
- **Costs:** about 8-12 days a year.
- **Predictions:** twice the per-trade edge of FL11 on ordinary days. Doubt it if event days are no different.
- **Closest known effect:** FL11/FL12.
- **Priority:** B — tests whether the close edge scales with auction size.

#### FL45 · `quarterly_share_rebalance` — index funds trade buybacks and issuance at the quarterly rebalance
- **Thesis:** Index providers update share counts at the quarterly rebalance (third Friday of March, June, September, December): companies that bought back stock in the quarter get index-fund selling at that close, issuers get buying. The direction is predictable from share-count changes in filings.
- **Origin:** new (the mechanism is in S&P's and FTSE Russell's methodology; I know of no paper using filings to predict it).
- **Type · shape · horizon:** flow · cross-sectional · days before the rebalance to its close; reversal after.
- **Instruments and universe:** estimated S&P 500 members and large caps in L1000.
- **Inputs and timing:** shares outstanding from the cover pages of 10-Q/10-K filings (EDGAR, by `accepted`), the change between the last two filings public by the Friday a week before the rebalance; quarterly expiry calendar.
- **Rule:** signal = − change in shares outstanding (%) over the last reported quarter, for changes between 0.5% and 5% in absolute value (larger changes are handled by the index within the quarter). Five sessions before the rebalance: MOC short the top decile of net buyback (index will sell), long net issuers; exit MOC on the rebalance Friday. Intraday leg: same book 14:00 → MOC on the day. Reversal leg: MOC the opposite on the Friday, exit +3 days.
- **Variants:** (a) the 5-day run-in; (b) the day's afternoon; (c) the reversal; (d) scaled by passive ownership (13F share of the three largest index managers); (e) Russell reconstitution in June, which also resets shares.
- **Costs:** 4 dates a year, 100 names; auction execution.
- **Predictions:** 10-30 bp per leg; small because a 1-2% share change times a 20-25% passive share is 0.2-0.5% of shares, often under a day's volume. Doubt it if rebalance-day closing-auction share is unrelated to the absolute share change.
- **Closest known effect:** none published that I recall.
- **Priority:** B — new, predictable, certain to exist as a flow; the price effect is the question.

#### FL46 · `equal_weight_etf_rebalance` — equal-weight funds sell the quarter's winners and buy its losers at one close
- **Thesis:** Equal-weight indices (the S&P 500 Equal Weight; the S&P Select Industry indices behind XBI, KRE, XOP, XRT, XHB, KBE) reset to equal weights after the close of the third Friday of the quarter-ending month. They must sell what outperformed and buy what underperformed since the last rebalance, in amounts that are large for small constituents.
- **Origin:** new; ETF-rebalancing price pressure follows benchmarking-flow work and practitioner notes (from memory).
- **Type · shape · horizon:** flow · cross-sectional within index · days to the rebalance close, reversal after.
- **Instruments and universe:** estimated members of each index: S&P 500 estimate; industry members from SIC codes within the industry ETFs' scope (biotech, regional banks, oil and gas exploration, retail, homebuilders), hedged with the ETF itself.
- **Inputs and timing:** returns since the previous rebalance date (to the decision day's previous close); each fund's assets proxied by its trailing dollar volume and price (daily bars), or held constant per fund (see data we lack); stock dollar volume.
- **Rule:** `demand_i = −(r_i − r_index)` since the last rebalance, × fund assets / n members / stock dollar volume. Three sessions before the rebalance, MOC long the top decile of demand, short the bottom, within each index; exit MOC on the rebalance day. Reversal leg: opposite at that close, exit +3 days.
- **Variants:** (a) industry indices only (flow is large relative to small-cap liquidity: XBI and KRE main); (b) S&P 500 equal weight; (c) run-in 1, 3, 5 days; (d) intraday leg 14:00 → MOC on the day; (e) reversal leg only.
- **Costs:** 4 dates a year, 50-200 names; mid and small caps; auctions.
- **Predictions:** run-in +20-50 bp, reversal +20-40 bp in the industry indices; stronger 2017-2021 as XBI and KRE grew. Doubt it if demand rank doesn't predict rebalance-day closing-auction share.
- **Closest known effect:** index-rebalance pressure; this instance is fully predictable from prices.
- **Priority:** B — predictable, repeated, and specific to ETFs we have minute data for.

#### FL47 · `rule_based_index_front_run` — predict low-volatility and momentum index changes from their own rules
- **Thesis:** Rule-based indices publish their formulas. The S&P 500 Low Volatility index holds the 100 least volatile S&P 500 stocks over the past year and rebalances quarterly; MSCI's momentum and minimum-volatility indices rebalance in May and November. Changes can be predicted days ahead, and the funds (SPLV, USMV, MTUM) trade them at one close.
- **Origin:** new as a rule; the repository already has a low-volatility schedule (`calendar.lowvol_schedule`).
- **Type · shape · horizon:** flow · event, cross-sectional · days to the rebalance close.
- **Instruments and universe:** predicted additions and deletions among estimated S&P 500 members (SPLV) and large caps (MTUM).
- **Inputs and timing:** 252-day realised volatility to the index's reference date (a daily input), the schedule, estimated membership; for momentum, 6- and 12-month risk-adjusted returns.
- **Rule:** on the reference date rank members by trailing 1-year volatility; predicted adds = names entering the lowest 100, deletes = names leaving (with a buffer of ranks 90-110 treated as uncertain). MOC long adds and short deletes from the reference date; exit MOC on the rebalance day. Reversal leg after.
- **Variants:** (a) SPLV; (b) MTUM (bigger turnover, bigger fund, harder prediction); (c) entry 5 or 2 days before; (d) intraday leg on the day; (e) weight by fund assets × weight change / dollar volume.
- **Costs:** 4-6 dates a year, 10-40 names.
- **Predictions:** +20-60 bp to the rebalance close for adds minus deletes; larger for MTUM in 2020-2021. Doubt it if predicted names show no abnormal closing volume on the day.
- **Closest known effect:** index front-running.
- **Priority:** B — predictable, but fund size is modest against large-cap liquidity.

#### FL48 · `nasdaq100_reconstitution_proxy` — predict the annual Nasdaq-100 changes
- **Thesis:** The Nasdaq-100 reconstitutes once a year (announced in the second week of December, effective after the third Friday), ranking Nasdaq-listed non-financial companies by market cap. QQQ and its trackers are large; changes are predictable from market cap and listing exchange.
- **Origin:** new for this data (no change table exists; see data we lack).
- **Type · shape · horizon:** event · cross-sectional · weeks.
- **Instruments and universe:** Nasdaq-listed non-financials ranked 80-125 by market cap.
- **Inputs and timing:** `listing_exchange`, SIC code (exclude financials), point-in-time market cap at the end of November.
- **Rule:** at the first December session, rank eligible names. Predicted adds: names ranked ≤ 75 that ranked > 100 a year earlier; predicted deletes: names ranked > 125 that ranked ≤ 100 a year earlier. Long adds, short deletes from the first December session's close to the third Friday's close.
- **Variants:** (a) entry early December or after the announcement (detected from after-hours bars, as FL96); (b) the reconstitution-day afternoon leg; (c) reversal after; (d) only names far from the thresholds.
- **Costs:** once a year, 5-15 names.
- **Predictions:** +1-3% adds minus deletes to the effective close. Doubt it: the membership proxy may be too poor to test at all.
- **Closest known effect:** index effect.
- **Priority:** C — small sample and estimated membership; listed because the fund flow is very large.

#### FL49 · `share_issuance_index_catch_up` — index funds must buy new shares after stock-financed deals and big offerings
- **Thesis:** When a member issues many new shares (a stock-financed acquisition closing, a large follow-on), index funds must buy their share of the new shares at a set close: the merger's completion day or the next weekly share update (changes of 5% or more are applied weekly, announced on a Friday for the next Friday's close).
- **Origin:** new.
- **Type · shape · horizon:** flow · event · 1-5 days, plus the implementation day's afternoon.
- **Instruments and universe:** estimated S&P 500 members that are acquirers in stock deals or issuers of large follow-ons.
- **Inputs and timing:** merger terms table (stock component, completion 8-K item 2.01 by `accepted`); 424B filings with offering size; shares outstanding.
- **Rule:** stock mergers: on the completion day (8-K 2.01 accepted, or the target's last trading day), long the acquirer from 14:00, exit MOC; variant from the previous close. Offerings above 5% of shares: long from the Monday after pricing to the close of the second Friday.
- **Variants:** (a) deal completion; (b) offerings; (c) size threshold 5%, 10%; (d) reversal afterwards; (e) hedge with the sector ETF.
- **Costs:** 10-30 events a year.
- **Predictions:** +20-50 bp into the implementation close. Doubt it if the implementation date can't be pinned down from our data (likely for some).
- **Closest known effect:** index share-change effects.
- **Priority:** C — real flow, uncertain dating.

#### FL50 · `etf_flow_to_small_constituents` — heavy one-way ETF trading lands on the least liquid constituents at the close
- **Thesis:** When an industry ETF is bought heavily all day, authorised participants create shares and buy the basket, largely near the close. In an equal-weighted ETF every constituent gets the same dollars, so the small ones take the most pressure relative to their liquidity.
- **Origin:** adapted from Ben-David, Franzoni and Moussawi (2018), "Do ETFs increase volatility?" (from memory); the intraday, liquidity-ranked version is new.
- **Type · shape · horizon:** flow · cross-sectional within industry · 15:30 to close; reversal next day.
- **Instruments and universe:** stocks in the scope of XBI, KRE, XOP, XRT, XHB (equal-weight) and SMH, GDX, IBB (cap-weight) by SIC code.
- **Inputs and timing:** the ETF's `ofi_tick_1530` and `volume_1530` against normal (usable 15:30); the ETF's premium can't be seen; stock dollar volume.
- **Rule:** at 15:30, if the ETF's signed flow is beyond ±1.5 σ of its own history and its volume above 1.5× normal: long (flow positive) the least liquid third of constituents and short the most liquid third, beta-matched; vVWAP(3) in, MOC out. Reverse for negative flow.
- **Variants:** (a) equal-weight ETFs only (main); (b) cap-weight ETFs with pressure = weight / volume share; (c) reversal leg: MOC the opposite, exit next close; (d) signal from the ETF's volume in dollars against its constituents' total; (e) entry 15:00.
- **Costs:** a few sector-days a month, 20-40 small caps; 6-10 bp.
- **Predictions:** +5-15 bp illiquid-minus-liquid; reversal next day. Doubt it if ETF tick-rule flow doesn't predict the ETF's own next-day reversal either.
- **Closest known effect:** ETF-driven non-fundamental volatility.
- **Priority:** B — uses ETF tick features nobody links to constituents intraday.

#### FL51 · `etf_basket_gap_convergence` — an ETF away from its own basket is pulled back by the close
- **Thesis:** Intraday, an ETF can drift from the value of its constituents; arbitrage closes the gap, usually by moving the less liquid side. With a synthetic basket we can see the gap and trade the side that will move.
- **Origin:** adapted from ETF arbitrage studies (Petajisto 2017; Ben-David et al. 2018) (from memory).
- **Type · shape · horizon:** relative value · time series per ETF · 30 minutes to close.
- **Instruments and universe:** sector SPDRs and industry ETFs against baskets built from estimated members (S&P 500 estimate × sector, cap-weighted; SIC-based equal weight for the Select Industry ETFs).
- **Inputs and timing:** minute bars of the ETF and the basket names; the basket-to-ETF tracking regression from the previous 20 sessions.
- **Rule:** residual `e = r_ETF(open, t) − b × r_basket(open, t)`; at 14:30, if `|e| > 2.5 ×` the trailing standard deviation of the same quantity, short the ETF and buy the 10 most liquid basket names (or the reverse); exit MOC or when `e` halves.
- **Variants:** (a) trade only the ETF, hedged with SPY; (b) trade only the laggard side; (c) decision at 11:00, 14:30, 15:30; (d) industry ETFs only; (e) exit next open.
- **Costs:** 1-3 a week; ETF plus 10 names, 4-6 bp.
- **Predictions:** half the gap closes by the close; 5-10 bp. Doubt it if the residual is our basket error and not a real gap (it will then not mean-revert).
- **Closest known effect:** ETF premium arbitrage; overlaps the lead-lag lens.
- **Priority:** C — our baskets are estimates; real arbitrageurs see the true one.

#### FL52 · `month_end_pension_rebalance` — rebalancers sell the month's winner between stocks and bonds
- **Thesis:** Pension funds and balanced funds rebalance to fixed weights at month and quarter end. When stocks beat bonds over the month they sell stocks and buy bonds in the last days, heavily at the last close; the effect reverses in the first days of the new month.
- **Origin:** Etula, Rinne, Suominen and Vaittinen (2020), "Dash for cash"; Harvey, Mazzoleni and Melone (2023 working paper), "The unintended consequences of rebalancing" (from memory).
- **Type · shape · horizon:** calendar · time series · last 1-3 sessions of the month, concentrated 15:00 to close; reversal over 1-3 days.
- **Instruments and universe:** SPY against TLT (both have minute data); IWM, QQQ, LQD as variants.
- **Inputs and timing:** month-to-date total returns of SPY and TLT to the previous close and to 15:00 on the day.
- **Rule:** `g = MTD return(SPY) − MTD return(TLT)` at 15:00 on the last session. If `|g| > 3%`: short SPY and long TLT (if g > 0) at 15:00 vVWAP(3), exit MOC; then reverse at that close (MOC) and hold to the close of the second session of the new month.
- **Variants:** (a) last session only; (b) last 3 sessions, entering each at 15:00; (c) quarter ends only (bigger rebalances); (d) thresholds 2%, 3%, 5%; (e) equity leg only.
- **Costs:** 6-10 events a year; about 1 bp.
- **Predictions:** 10-25 bp on the pressure leg at quarter ends with large gaps (quarters like 2020 Q1 and Q2 should show it clearly), and a reversal of similar size. Doubt it if the last-hour return is unrelated to the sign of `g`.
- **Closest known effect:** month-end rebalancing effect; we localise it within the day.
- **Priority:** B — few events, large flows, cheap instruments.

#### FL53 · `turn_of_month_decomposition` — where in the day the turn-of-month return is earned
- **Thesis:** Stocks earn most of their return from the last day of the month through the third day of the next, driven by payment-cycle flows (salaries, pension contributions) and month-end liquidity needs before. If the inflows are invested by funds at the close or by retail at the open, the premium sits in specific legs.
- **Origin:** Ariel (1987), Lakonishok and Smidt (1988), McConnell and Xu (2008), Etula et al. (2020) (from memory); the intraday split is new.
- **Type · shape · horizon:** calendar · time series · overnight and intraday legs on sessions −1 to +3.
- **Instruments and universe:** SPY, IWM, MDY.
- **Inputs and timing:** the calendar only.
- **Rule:** hold SPY from the close of session −2 to the close of session +3 as the baseline. Test legs: (i) overnight only (MOC to MOO), (ii) intraday only, (iii) last hour only. Trade the leg(s) the mechanism implies: my main is overnight legs plus the last hour of sessions −1 and +1.
- **Variants:** (a) the three legs; (b) T−8 to T−4 short (the "dash for cash" selling before month-end settlement) and the rebound; (c) small caps against large; (d) quarter turns; (e) mid-month (the 15th payroll).
- **Costs:** 12 events a year; negligible.
- **Predictions:** 30-50 bp per turn in total, two thirds overnight. Doubt it if the premium is flat across legs (no flow timing story then).
- **Closest known effect:** turn-of-month effect.
- **Priority:** B — old effect, cheap, useful as a calendar conditioner for everything else.

#### FL54 · `sector_month_end_rebalance` — the month's best sectors are sold into month end
- **Thesis:** Model portfolios and sector-rotation funds reset sector weights at month end; the month's outperforming sectors face selling into the last close and bounce after.
- **Origin:** new; by analogy with FL52.
- **Type · shape · horizon:** calendar · cross-sectional over ETFs · last session 15:00 to close; reversal 1-2 days.
- **Instruments and universe:** the 11 sector SPDRs and 12 industry ETFs.
- **Inputs and timing:** month-to-date returns relative to SPY to 15:00 on the last session.
- **Rule:** at 15:00 on the last session, short the top 3 sectors by MTD relative return and long the bottom 3; exit MOC. Then the opposite at that close, held 2 sessions.
- **Variants:** (a) last session; (b) last two; (c) quarter ends; (d) top/bottom 2 or 4; (e) reversal leg only.
- **Costs:** 12 a year, 6 ETFs; 2-3 bp.
- **Predictions:** 3-8 bp; honestly uncertain, could be momentum instead (window dressing into winning sectors). Doubt it either way if results flip with the number of sectors.
- **Closest known effect:** FL52.
- **Priority:** C — two stories with opposite signs.

#### FL55 · `month_end_duration_extension` — bond index funds buy duration at the month-end close
- **Thesis:** Bond indices extend in duration at month end as bonds roll out and new issues enter; index funds buy long bonds into the last close of the month. TLT should drift up in the last hours of the month and give some back.
- **Origin:** practitioner knowledge of month-end index extension (from memory); intraday rule new.
- **Type · shape · horizon:** calendar · time series · last session 13:00 to close.
- **Instruments and universe:** TLT (LQD, HYG as variants).
- **Inputs and timing:** the calendar. (Bond indices are priced at 15:00; test both 15:00 and 16:00 exits.)
- **Rule:** last session of the month: long TLT at 13:00, exit 15:00 (main) or MOC; hedge none.
- **Variants:** (a) exit 15:00 or 16:00; (b) last 2 sessions; (c) refunding months (February, May, August, November: larger extension) only; (d) reversal after; (e) combined with FL52's sign.
- **Costs:** 12 a year; 1-2 bp.
- **Predictions:** +5-10 bp; larger in refunding months. Doubt it if refunding months are no different.
- **Closest known effect:** month-end bond seasonality.
- **Priority:** C — only one instrument of ours carries it.

#### FL56 · `target_date_contrarian_flow` — balanced funds trade against large market moves over the following days
- **Thesis:** Target-date and balanced funds hold fixed stock-bond mixes and trade against moves: after stocks rise sharply against bonds they sell stocks over the next days and weeks, mostly at the close.
- **Origin:** Parker, Schoar and Sun (2023), "Retail financial innovation and stock market dynamics: the case of target date funds" (from memory).
- **Type · shape · horizon:** flow · time series · the last hour on the 1-5 sessions after a large relative move.
- **Instruments and universe:** SPY against TLT.
- **Inputs and timing:** 5-session relative return SPY − TLT to the previous close.
- **Rule:** if the 5-session relative return exceeds +4% (−4%): short (long) SPY against TLT at 15:00, exit MOC, on each of the next 3 sessions.
- **Variants:** (a) thresholds 3%, 4%, 6%; (b) 1, 3, 5 following sessions; (c) stock leg only; (d) after 2015 only (the funds' assets grew); (e) hold overnight.
- **Costs:** 10-20 episodes a year; 1 bp.
- **Predictions:** 2-5 bp per session. Doubt it if the sign is momentum (FL22's vol-control flow goes the other way after falls: the two can be told apart only by asymmetry).
- **Closest known effect:** FL52.
- **Priority:** C — slow flow, weak intraday localisation.

#### FL57 · `window_dressing_quarter_turn` — quarter-end losers are dumped before the holdings date and bounce after
- **Thesis:** Funds sell embarrassing losers and buy winners before quarter-end holdings are recorded. The quarter's worst performers are pressed in the last sessions and rebound in the first sessions of the new quarter.
- **Origin:** Lakonishok, Shleifer, Thaler and Vishny (1991); Ng and Wang (2004) (from memory).
- **Type · shape · horizon:** calendar · cross-sectional · last 3 sessions and first 3 of the quarter.
- **Instruments and universe:** L1000 with high institutional ownership.
- **Inputs and timing:** quarter-to-date sector-relative returns to the previous close; 13F ownership (lagged).
- **Rule:** at the close 3 sessions before quarter end: MOC short the bottom decile of QTD sector-relative return, long the top; exit MOC on the last session. At that close reverse: long losers, short winners; exit MOC on session +3.
- **Variants:** (a) pressure leg; (b) bounce leg (main); (c) year end only (joins FL58); (d) intraday: enter the bounce leg at the first open of the new quarter and hold to that close; (e) fiscal year ends of mutual funds (October).
- **Costs:** 4 a year, 200 names; auctions.
- **Predictions:** bounce leg +30-60 bp in 3 sessions; mostly in small and mid caps. Doubt it if the bounce is no larger than the usual monthly reversal.
- **Closest known effect:** window dressing; January effect.
- **Priority:** C — daily-horizon cousin of an intraday round; kept for the quarter-turn auction legs.

#### FL58 · `tax_loss_selling_turn` — year-to-date losers stop being sold in the last sessions of December
- **Thesis:** Tax-loss selling presses year-to-date losers through December; individual selling ends with the last trade date that settles in the tax year, and mutual funds' tax year ends on 31 October. Losers rebound once the selling stops.
- **Origin:** Roll (1983), Reinganum (1983), Poterba and Weisbenner (2001), Sikes (2014) on October (from memory).
- **Type · shape · horizon:** calendar · cross-sectional · last 5 sessions of the year (and of October) into the first 5 of the next period.
- **Instruments and universe:** all 2,000; small caps and retail-heavy names (retail share from the trade features) emphasised.
- **Inputs and timing:** year-to-date returns to the previous close; retail volume share (previous sessions).
- **Rule:** at the close 4 sessions before year end: MOC long the bottom decile of YTD return among names with above-median retail share, short IWM; exit MOC on session +5 of January. Intraday form: in the last 10 sessions of December, losers are sold intraday by retail and recover overnight: MOC long, MOO out each night.
- **Variants:** (a) the multi-day hold; (b) the overnight-only form; (c) October for mutual-fund-heavy names (13F); (d) entry dates −6, −4, −2; (e) names with large unrealised losses from 52-week highs.
- **Costs:** once or twice a year.
- **Predictions:** +1-3% over the window against IWM; variable by year (large after bad years such as 2018 and 2022). Doubt it if retail share doesn't sharpen it.
- **Closest known effect:** January effect.
- **Priority:** C — annual, daily-horizon; the overnight-only form is the intraday twist.

## D. Corporate cash flows, issuance, short-sale rules and trade prints

#### FL59 · `dividend_pay_date_reinvestment` — dividend reinvestment buys the stock on the pay date
- **Thesis:** On the pay date, dividend reinvestment plans and brokers' automatic reinvestment buy the stock with the cash just paid, whatever the price. The buying is predictable in day and rough size (yield × the share of holders who reinvest) and lifts the price on the pay date, with a reversal after.
- **Origin:** Ogden (1994); Berkman and Koch (2017), "DRIPs and the dividend pay date effect" (from memory).
- **Type · shape · horizon:** calendar · event, cross-sectional · previous close (or the open) to the pay-date close; reversal 1-3 days.
- **Instruments and universe:** all dividend payers in the universe with `pay_date`; hedge with the sector ETF.
- **Inputs and timing:** `pay_date`, `cash_amount` (declared weeks earlier; usable from the session after `declaration_date`), price, retail share of volume (previous sessions), 13F institutional ownership (low ownership means more individuals).
- **Rule:** signal = quarterly dividend yield (cash amount / price) × (1 − institutional ownership). On the pay date: MOO long names in the top quintile of the signal among that day's payers (at least 0.5% quarterly yield); exit MOC. Reversal: MOC short, cover MOC 2 sessions later.
- **Variants:** (a) enter at the previous close (MOC) or the pay-date open; (b) exit at 11:00 if brokers reinvest in the morning (many buy at the open or in the first hour: test the intraday shape); (c) special dividends (large cash, strong effect); (d) names with company-run DRIPs (not in our data; proxy: utilities, banks, consumer staples, long dividend records); (e) reversal leg only.
- **Costs:** about 4,000 pay dates a year, perhaps 800 in the top quintile; auction to auction 2.5 bp.
- **Predictions:** +5-15 bp on the pay date for the top quintile, more for yields above 1% a quarter; reversal of half over 2 days. Stronger in retail-heavy, high-yield, low-volume names. Doubt it if the return doesn't scale with yield × individual ownership.
- **Closest known effect:** the pay-date effect; we add the intraday shape and auction execution.
- **Priority:** A — price-insensitive buying with a known date and a size we can rank, thousands of events.

#### FL60 · `aggregate_dividend_payment_days` — market-wide dividend cash lifts the index
- **Thesis:** A large share of dividends is reinvested in the market on the day it is paid, through index funds and plans. Days when aggregate dividend payments are high see higher market returns; the money comes in at predictable times.
- **Origin:** Hartzmark and Solomon (2022 working paper), "Predictable price pressure" (from memory).
- **Type · shape · horizon:** calendar · time series · the pay day (previous close to close), with intraday legs tested.
- **Instruments and universe:** SPY, IWM; the cross-section as a variant (stocks with high index weight get the passive part).
- **Inputs and timing:** for each session, the sum over all payers of `cash_amount × shares outstanding` with that `pay_date` (declared in advance), as a fraction of total market cap; known days ahead.
- **Rule:** if the day's aggregate payment is in the top decile of the trailing year's daily values: MOC long SPY the session before, exit MOC on the pay day.
- **Variants:** (a) full day (main); (b) overnight leg only, open-to-close only, last hour only (index funds invest at the close); (c) top quintile, decile, top 5%; (d) the three sessions with the largest payments each quarter; (e) the day after as well (cash settles and is invested with a lag).
- **Costs:** 25 days a year at the decile; 1 bp.
- **Predictions:** +10-20 bp per top-decile day against other days; concentrated at the close if index funds drive it, at the open if retail plans do. Doubt it if top-decile days coincide with month starts and the effect vanishes after controlling for the turn of the month (FL53).
- **Closest known effect:** the paper; turn-of-month overlap must be separated.
- **Priority:** B — strong story, few days, confounded with the calendar.

#### FL61 · `ex_dividend_intraday_shape` — dividend seekers buy before the ex-date and leave at the ex-day open
- **Thesis:** Investors who want the dividend buy in the days before the ex-date, most at the last cum-dividend close, and sell from the ex-day open. So the stock is rich at the cum-day close, the ex-day open is weak (beyond the dividend) and the stock recovers part during the ex-day.
- **Origin:** adapted from Hartzmark and Solomon (2013), "The dividend month premium", and ex-day studies (Elton and Gruber 1970; Eades, Hess and Kim 1984) (from memory).
- **Type · shape · horizon:** calendar · event · cum-day 14:00 to close; ex-day open to close.
- **Instruments and universe:** payers with quarterly yield of at least 0.5%; sector-ETF hedge.
- **Inputs and timing:** `ex_dividend_date`, `cash_amount`, known from the session after `declaration_date` (2013+; missing in 2012 for most).
- **Rule:** leg 1: on the last cum-dividend session, long at 14:00 vVWAP(3), exit MOC. Leg 2: ex-day MOO long, exit MOC (the return is measured on traded prices within the session, so no dividend adjustment is needed).
- **Variants:** (a) leg 1 from the open or from 5 sessions before; (b) leg 2 exit 11:00 or close; (c) high-yield and special dividends; (d) names with heavy option open interest can't be seen: proxy large caps, where dividend arbitrage is active; (e) short at the cum-day close, cover at the ex-day open net of the dividend (pay the dividend on the short: test whether the overnight drop exceeds the dividend).
- **Costs:** 4,000 events a year; auction to auction 2.5 bp for leg 2.
- **Predictions:** leg 1 +3-8 bp; leg 2 +3-8 bp; larger with yield. Doubt it if leg 2 is zero for high-yield names.
- **Closest known effect:** ex-day premium; ours splits it into auction-traded legs.
- **Priority:** B — many events, modest size, auctions.

#### FL62 · `buyback_bid_support` — companies buying back stock lean against intraday weakness
- **Thesis:** Under the safe harbour (Rule 10b-18) an issuer can't open the stock, can't buy in the last 10 minutes (30 for less liquid names), can't pay above the highest independent bid, and may buy up to 25% of average daily volume. In practice desks and plans buy more when the stock is weak. So a company with an active programme supports its stock on down days in mid-session, outside its blackout window.
- **Origin:** new as an intraday rule; buyback execution studies (Ben-Rephael, Oded and Wohl 2014; Dittmar and Field 2015) show firms buy at below-average prices (from memory).
- **Type · shape · horizon:** flow / liquidity provision · event · 11:00 to 15:45.
- **Instruments and universe:** L1000 names whose share repurchases in the last reported quarter exceed 0.5% of market cap (fundamentals, by filing time).
- **Inputs and timing:** repurchase amounts from the latest 10-Q/10-K (public at `accepted`); earnings dates to define the blackout (from two weeks before quarter end to two sessions after the earnings release); minute bars.
- **Rule:** at 11:00, among active repurchasers outside the blackout with no news today: long those with sector-relative `r(prev close, 11:00) < −1.5 σ_w`; vVWAP(3) in, exit 15:45 vVWAP(3) (before the support must stop), sector-ETF hedge.
- **Variants:** (a) the control groups: the same trigger inside the blackout, and for non-repurchasers (the test is the difference); (b) entry 10:30, 11:00, 13:00; (c) repurchase intensity 0.5%, 1%, 2% of market cap a quarter; (d) exit MOC; (e) down-market days only (many issuers' plans scale with weakness).
- **Costs:** 10-30 a day; 3-4 bp in L1000 mid-session.
- **Predictions:** +5-10 bp against both controls. Doubt it if blackout and non-blackout windows look the same (plans under Rule 10b5-1 trade through blackouts, which would blur it).
- **Closest known effect:** intraday reversal; this conditions on an identified patient buyer.
- **Priority:** B — a named buyer with known constraints and a built-in control.

#### FL63 · `buyback_safe_harbour_gap` — the issuer's bid is absent at the open and in the last ten minutes
- **Thesis:** The same rule keeps issuers out of the opening trade and the last 10 minutes. For heavy repurchasers on weak days, support is present from just after the open to 15:50 and then vanishes: the last ten minutes and the closing auction should be relatively weak, and the next morning's support returns.
- **Origin:** new.
- **Type · shape · horizon:** flow · event · 15:50 to close; overnight rebound.
- **Instruments and universe:** as FL62.
- **Inputs and timing:** as FL62, plus `r(open, T_cut − 2)`.
- **Rule:** active repurchasers outside the blackout, down more than 1 σ_d sector-relative at `T_cut − 2`: MOC long (buy the unsupported close), exit 10:30 next session (after the issuer is back). Control: non-repurchasers with the same move.
- **Variants:** (a) exit next open or 10:30; (b) names with dollar volume under the 10-minute rule's threshold (30-minute exclusion); (c) short 15:50 → 15:59 instead (too small to pay the spread, diagnostic only); (d) intensity tiers.
- **Costs:** auction in, one morning spread out, 4-5 bp.
- **Predictions:** +3-6 bp more than the control. Doubt it if the control matches.
- **Closest known effect:** FL32 (loser overnight bounce); adds an identified absence of a buyer.
- **Priority:** C — second-order, small, but nearly free to test alongside FL62.

#### FL64 · `overnight_offering_flip_pressure` — follow-on shares sold by flippers in the first hour
- **Thesis:** A follow-on offering priced overnight is allocated at a discount; allocants who wanted the discount sell at the open and through the first hour, while short sellers who shorted before pricing can't cover with offering shares (Rule 105) and cover in the market later. The stock is pressed early on the first day and recovers.
- **Origin:** adapted from Corwin (2003) and Altinkilic and Hansen (2003) on offer-day returns; Henry and Koski (2010) on pre-offer shorting (from memory).
- **Type · shape · horizon:** event · event-triggered · first day 10:30 to close, and 1-5 days.
- **Instruments and universe:** universe names with a 424B prospectus supplement or pricing press release accepted between 16:00 and 09:30.
- **Inputs and timing:** EDGAR `accepted` for 424B2/B3/B4/B5 and 8-K pricing items; Benzinga offering articles (`published`); the offer price needs parsing or a language model (ask: offer price, shares offered, primary or secondary, bought deal or marketed). Without the offer price: use the overnight gap.
- **Rule:** on the first session after pricing, if the stock is below its open at 10:30 and sector-relative `r_on < −3%`: long at 10:30 vVWAP(3), exit MOC (main) or +3 sessions; sector-ETF hedge.
- **Variants:** (a) entry at 09:45, 10:30, 12:00; (b) only when price is at or below the offer price (underwriter stabilisation bid supports the offer price: a floor); (c) primary against secondary sellers; (d) hold 1, 3, 5 days; (e) short at the open, cover 10:30 (the flip leg).
- **Costs:** 200-400 events a year in the universe; small and mid caps, 8-12 bp.
- **Predictions:** +20-50 bp 10:30 to close; the stabilisation variant (b) strongest. Doubt it if offer-day afternoons are flat and the discount simply persists.
- **Closest known effect:** offer-day underpricing; belongs partly to the events lens.
- **Priority:** B — forced sellers, a visible floor (the offer price), many events.

#### FL65 · `lockup_expiry_supply` — insiders' shares arrive at the open of the unlock day
- **Thesis:** At the end of an IPO lock-up (usually 180 days) insiders and venture funds can sell. The supply is known in advance; prices fall into and on the unlock day, with selling concentrated at the open, and stabilise after.
- **Origin:** Field and Hanka (2001); Brav and Gompers (2003) (from memory).
- **Type · shape · horizon:** event · event-triggered · close of day −3 to the unlock-day close; intraday leg open to 11:00.
- **Instruments and universe:** universe names within 200 days of an IPO (424B4 after an S-1), which requires the stock to have reached the top 2,000 by dollar volume: mostly large, hot IPOs.
- **Inputs and timing:** IPO date from the first 424B4 `accepted` or the first daily bar; unlock = IPO date + 180 calendar days (the exact date is in the prospectus: a language model can read it; early releases happen).
- **Rule:** MOC short 3 sessions before the unlock date, cover MOC on the unlock day, hedged with the sector ETF or IWM. Intraday leg: MOO short on the unlock day, cover 11:00.
- **Variants:** (a) the multi-day leg; (b) the open-to-11:00 leg; (c) venture-backed or high run-up names only; (d) rebound: long from the unlock-day close for 5 days; (e) exact dates from prospectus text.
- **Costs:** 30-80 events a year; borrow can be expensive for recent IPOs (flag with short interest).
- **Predictions:** −1-2% over the window; −30-60 bp open to 11:00. Doubt it if the fall is fully anticipated before day −3.
- **Closest known effect:** lock-up expiry effect.
- **Priority:** C — known and borrow-constrained; kept for the intraday shape.

#### FL66 · `rule201_magnet_and_bounce` — the run to the short-sale trigger, and the relief after it
- **Thesis:** At a 10% fall from the previous close, Rule 201 bans short sales at the bid until the next day's close. Short sellers who want in must act before the trigger, so a stock at −8% to −9% is pulled toward −10% (a magnet), and once triggered, aggressive shorting stops and the stock bounces.
- **Origin:** adapted from circuit-breaker magnet studies (Subrahmanyam 1994; Goldstein and Kavajecz 2004) and Rule 201 evaluations (Jain, Jain and McInish 2012) (from memory); the intraday rule is new.
- **Type · shape · horizon:** market rule · event · minutes to the close.
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** previous close adjusted for splits and dividends (known), minute bars; trigger = first minute whose low ≤ 0.90 × adjusted previous close (complete one minute later).
- **Rule:** bounce leg: one minute after the trigger minute completes, if the trigger happened between 09:45 and 15:00 and there was no earnings release or news since the previous close (variant: any), long vVWAP(3), exit 60 minutes later (main) or MOC; sector-ETF hedge. Magnet leg: when the stock first trades at ≤ −8.5% with the last 15 minutes' return negative, short, cover at the trigger or after 30 minutes.
- **Variants:** (a) news against no-news triggers; (b) exits 15, 60 minutes, close; (c) first trigger of the day only; (d) magnet leg alone; (e) a placebo threshold at −7% (no rule there: nothing special should happen).
- **Costs:** 5-20 triggers a day in 2,000 names, more in stress; spreads 10-30 bp in falling stocks; needs 30+ bp.
- **Predictions:** bounce +20-50 bp in the hour after the trigger for no-news names, relative to the −7% placebo; magnet leg +10-20 bp. Doubt it if the placebo looks the same.
- **Closest known effect:** intraday reversal of crashes; adds a rule-based discontinuity with a placebo.
- **Priority:** B — a hard rule at a known level, testable with a placebo.

#### FL67 · `rule201_second_day_and_lift` — the restricted day, and what happens when shorts may return
- **Thesis:** The restriction lasts through the next session's close. On that day shorts can only sell passively, so downward pressure is muted and the stock drifts up; at that close the restriction lifts, and delayed shorting arrives the morning after.
- **Origin:** new.
- **Type · shape · horizon:** market rule · event · close of the trigger day to close of day +1; then close of +1 to 11:00 on +2.
- **Instruments and universe:** stocks that triggered Rule 201 on day *t* (from minute-bar lows, regular hours and pre-market: the rule also applies to pre-market trades).
- **Inputs and timing:** the trigger flag of day *t* (known when it happens).
- **Rule:** leg 1: MOC long on *t*, exit MOC on *t*+1, sector-ETF hedge. Leg 2: MOC short on *t*+1, cover 11:00 on *t*+2. Skip names that trigger again on *t*+1 (the restriction extends).
- **Variants:** (a) no-news triggers only; (b) high short-interest names (more shorts waiting); (c) leg 2 exit open, 11:00, close; (d) control: stocks down 8-10% that did not trigger; (e) only leg 1's intraday part (open to close on *t*+1).
- **Costs:** 5-20 names a day; auction entries; 6-10 bp exits for leg 2.
- **Predictions:** leg 1 +20-40 bp against the control; leg 2 +10-30 bp. Doubt it if the 8-10% control group behaves the same.
- **Closest known effect:** post-crash reversal; discontinuity design again.
- **Priority:** B — the restriction's end is a dated, mechanical change in who can sell.

#### FL68 · `halt_reopen_overshoot` — volatility pauses reopen at stretched prices
- **Thesis:** A limit-up/limit-down pause stops trading for at least 5 minutes and reopens with an auction. Liquidity is thin at the reopen and the auction often overshoots in the direction of the move; prices revert over the next 10-30 minutes when there is no news, and continue when there is.
- **Origin:** adapted from trading-halt studies (Lee, Ready and Seguin 1994; Corwin and Lipson 2000) and LULD evaluations (from memory).
- **Type · shape · horizon:** market rule · event · 5-30 minutes after the reopen.
- **Instruments and universe:** all 2,000, from 2013 (LULD fully phased in).
- **Inputs and timing:** pause proxy from minute bars: a gap of at least 5 consecutive missing minutes in a stock that normally trades every minute (median trades per minute above 20), preceded by a move of more than 4% in 5 minutes; the reopening bar is the first bar after the gap. News timestamps for the split.
- **Rule:** at the close of the reopening minute, if no article or filing appeared in the 60 minutes before the pause: enter against `r(pre-pause price, reopen bar close)` when it exceeds a further 2% in the move's direction; exit 30 minutes later. With news: enter with the move, exit 60 minutes later.
- **Variants:** (a) news split; (b) exits 10, 30, 60 minutes; (c) pauses in the first 15 minutes excluded (wider bands, many opening pauses); (d) second pause in the same stock: stand aside or double; (e) proxy thresholds.
- **Costs:** a few a day; spreads 20-50 bp after a pause; needs 50+ bp.
- **Predictions:** no-news reversion +50-100 bp; news continuation +30-60 bp. Doubt it if the proxy mostly finds news halts (regulatory halts for pending news look the same in bars).
- **Closest known effect:** halt reopening volatility.
- **Priority:** C — the proxy is rough and events are rare; true halt flags would raise it to B.

#### FL69 · `luld_band_proximity` — prices near the band are pinned or pulled
- **Thesis:** Limit-up/limit-down bands are 5% (large caps) or 10% around a 5-minute average reference price, and double in the first 15 and last 25 minutes. Near a band, liquidity providers pull back (a pause would trap them), so a fast move that has covered most of the band either runs to it (magnet) or snaps back. The band widths change at 09:45 and 15:35, which shifts where this happens.
- **Origin:** new; magnet effects as in FL66.
- **Type · shape · horizon:** market rule · event · 1-10 minutes.
- **Instruments and universe:** L1000 (5% band names: S&P 500 and Russell 1000 members, approximated by our rank and membership estimate).
- **Inputs and timing:** 1-minute bars; reference price ≈ mean price of the previous 5 minutes; band = 5% (10% for other names; doubled 09:30-09:45 and 15:35-16:00).
- **Rule:** when the last minute's close is within 1% of a band after a move of at least 3% in 5 minutes, enter against the move for 10 minutes (the reference price catches up and the band moves away, so a pause is avoided if the move slows); no-news names only.
- **Variants:** (a) fade or follow; (b) distance 0.5%, 1%, 2%; (c) just after 09:45 (bands halve: moves that were legal are suddenly near a band); (d) exits 5, 10, 30 minutes.
- **Costs:** rare; wide spreads.
- **Predictions:** +20-40 bp fade. Doubt it: this is close to plain reversal of fast moves; the test is whether the band distance matters beyond the size of the move.
- **Closest known effect:** fast-move reversal.
- **Priority:** C — speculative; included for completeness on market rules.

#### FL70 · `threshold_list_forced_buy_ins` — close-outs of delivery failures are bought at the open
- **Thesis:** Regulation SHO requires brokers to close out persistent delivery failures by buying shares, and the close-out must be done by the start of regular trading on the deadline day. Stocks on the threshold list have such failures; forced buying hits the open.
- **Origin:** new as an intraday rule; fails and close-outs follow Boni (2006), Evans, Geczy, Musto and Reed (2009), Stratmann and Welborn (2013) (from memory).
- **Type · shape · horizon:** market rule · event · previous close to 09:45-10:00.
- **Instruments and universe:** universe names on the Reg SHO threshold list (few at a time).
- **Inputs and timing:** threshold list (daily, known the next session); days on the list (close-out after 13 consecutive settlement days); fails-to-deliver arrive too late to use (2-6 weeks).
- **Rule:** for names on the list for 10-14 consecutive days: MOC long each day, exit 09:45 next session with vVWAP(3). Sector-ETF hedge.
- **Variants:** (a) any day on the list; (b) days 10-14 only (main); (c) exit at the open auction or 10:00; (d) newly listed names (day 1-2); (e) reversal after removal from the list.
- **Costs:** a handful of names; hard to borrow doesn't matter (long only); spreads wide.
- **Predictions:** +10-30 bp overnight-into-open. Doubt it: sample is very small in the top 2,000.
- **Closest known effect:** none intraday.
- **Priority:** C — tiny sample, real mechanism.

#### FL71 · `short_squeeze_cascade` — forced covering continues into the close and peaks the next morning
- **Thesis:** When a heavily shorted stock jumps on volume, shorts hit risk limits during the day and margin calls overnight; brokers buy in at the next open. The squeeze continues into the close and tops out in the first half hour of the next session.
- **Origin:** new as a rule; squeeze mechanics are in Lamont and Stein-type work and practitioner accounts.
- **Type · shape · horizon:** flow · event · trigger to close; next day's first half hour fade.
- **Instruments and universe:** all 2,000 with short interest above 15% of shares outstanding (2018+; before that, the top decile of the trailing 20-day short-volume ratio as a weak proxy).
- **Inputs and timing:** short interest by `known`; shares outstanding; minute bars; news timestamps.
- **Rule:** trigger at any 5-minute mark between 10:00 and 15:00 when `r(prev close, now) > +8%` and volume so far > 3× normal. Leg 1: long vVWAP(3), exit MOC. Leg 2: next session, short at 10:00 if the stock gapped up again by more than 3%, cover MOC.
- **Variants:** (a) with and without news; (b) threshold +6%, +8%, +12%; (c) leg 1 exit at the next open (overnight leg of the squeeze); (d) leg 2 alone; (e) high retail share on top (2020-2021 style).
- **Costs:** 1-5 a day; spreads 10-30 bp; borrow for leg 2 is expensive and may be unavailable: flag as a constraint.
- **Predictions:** leg 1 +30-60 bp; leg 2 +50-100 bp gross of borrow. Doubt it if low-short-interest names with the same jump behave alike.
- **Closest known effect:** intraday momentum of big movers.
- **Priority:** B — forced buyers on a clock; 2018+ sample only for the clean version.

#### FL72 · `block_print_pressure` — sell blocks leave a temporary dent, buy blocks a permanent mark
- **Thesis:** Large blocks demand liquidity. Classic evidence: prices recover after seller-initiated blocks (the discount was a liquidity concession) but stay up after buyer-initiated ones (buyers pick their stocks; sellers sell for many reasons).
- **Origin:** Kraus and Stoll (1972); Holthausen, Leftwich and Mayers (1990); Keim and Madhavan (1996) (from memory); minute-level use of public block prints is new here.
- **Type · shape · horizon:** liquidity provision · event · 15-60 minutes.
- **Instruments and universe:** L1000.
- **Inputs and timing:** *(build)* per minute: number and volume of block prints (at least 10,000 shares or $200,000), each signed by the tick rule against the last price-eligible trade, with the print's price gap to that trade, and a flag for off-exchange (TRF) prints. Late-reported and derivative-priced prints must be excluded by condition code.
- **Rule:** trigger when signed block volume in the last 5 minutes exceeds 2% of the stock's average daily volume, the block printed at least 10 bp through the prior price, and there is no news. After down-tick blocks: long one minute after, exit 30 minutes later. After up-tick blocks: long as well (continuation), exit 60 minutes later.
- **Variants:** (a) sell blocks only (main); (b) exchange against TRF prints; (c) size 1%, 2%, 5% of daily volume; (d) exit 15, 30, 60 minutes, close; (e) a cluster of blocks of one sign within 30 minutes (a seller in pieces: expect continuation first, FL15).
- **Costs:** 20-50 a day; 3-4 bp; needs 6 bp.
- **Predictions:** +5-10 bp recovery after sell blocks; +3-6 bp continuation after buy blocks. Doubt it if both signs revert equally (then it is bid-ask bounce on the tick rule).
- **Closest known effect:** block price effects, originally at daily and trade level.
- **Priority:** B — old asymmetry, never tested on 2012-2023 public prints at scale that I know.

#### FL73 · `odd_lot_slicing_flow` — informed algorithms hide in odd lots
- **Thesis:** Informed traders slice orders into odd lots, which were invisible on the tape before December 2013 and still don't set the national best quote. A burst of one-signed odd-lot trading carries more information per share than round-lot flow.
- **Origin:** O'Hara, Yao and Ye (2014), "What's not there: odd lots and market data" (from memory).
- **Type · shape · horizon:** flow · cross-sectional · 30-120 minutes.
- **Instruments and universe:** L1000, with emphasis on high-priced stocks (above $100), where odd lots are most of the trading.
- **Inputs and timing:** *(build)* per 5 minutes from 2014: odd-lot signed volume (tick rule; odd lots are not price-eligible, so sign each against the last price-eligible trade) and round-lot signed volume.
- **Rule:** at each half hour from 10:00 to 15:00: signal = odd-lot imbalance over the last 30 minutes minus round-lot imbalance, XS z within sector, among names with at least 100 odd-lot trades in the window. Long the top 5%, short the bottom 5%; hold 60 minutes.
- **Variants:** (a) odd-lot imbalance alone; (b) the difference (main); (c) hold 30, 60, 120 minutes, close; (d) one decision a day at 13:00, exit MOC; (e) high-priced names only.
- **Costs:** frequent if run each half hour: 100+ trades a day at 3-4 bp; needs 6 bp per trade, so variant (d) is the realistic one.
- **Predictions:** +2-5 bp per hour. Doubt it if odd-lot flow is retail noise in the zero-commission era (then the sign flips after 2019, itself useful for FL74).
- **Closest known effect:** order-flow informativeness.
- **Priority:** C — interesting feature, thin edge against costs.

#### FL74 · `retail_contrarian_absorption` — retail buying of falling stocks marks the end of a liquidity-driven fall
- **Thesis:** Retail investors are contrarian within the day: they buy what is falling. When a stock falls on no news and retail net buying is heavy, retail (through wholesalers) is absorbing an institutional seller; once the seller finishes, price recovers. When retail is not buying a faller, the fall is more likely informed.
- **Origin:** adapted from Kaniel, Saar and Titman (2008) and Boehmer et al. (2021) (retail flow predicts returns positively at daily to weekly horizons) (from memory).
- **Type · shape · horizon:** reversal / flow · cross-sectional · 15:30 to close, overnight and next day.
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** `retail_oib_1530`, `retail_volume_share_1530` (usable 15:30), sector-relative `r(prev close, 15:30)`.
- **Rule:** at 15:30 among stocks down more than 1.5 σ_d sector-relative with no news: long those in the top quintile of `retail_oib_1530`, short those in the bottom quintile (retail also selling); enter vVWAP(3) or MOC, exit MOC next session.
- **Variants:** (a) exit at today's close, next open, next close, +3 days; (b) with news names (expect the opposite: retail catches falling knives on bad news); (c) the mirror for risers; (d) signal on trades (`retail_oib_trades`) not volume; (e) 2012-2018 against 2019-2023 (the retail population changed).
- **Costs:** 30-60 names a day; MOC in and out 2.5 bp.
- **Predictions:** +10-20 bp next-day spread between retail-bought and retail-sold fallers. Doubt it if the sign is the same with and without news.
- **Closest known effect:** retail flow predictability; conditioned on a same-day price fall and news.
- **Priority:** B — same-day retail fields exist already; the news split is a clean test.

#### FL75 · `dark_share_accumulation` — a rising off-exchange share with a flat price hides an institution
- **Thesis:** Institutions that don't want to move the price route to dark pools. A jump in the off-exchange share of volume that is not retail (sub-penny retail prints stay normal) with a quiet price suggests accumulation or distribution in the dark; the lit market learns the direction over the following days.
- **Origin:** new; dark trading and information follow Zhu (2014) and Comerton-Forde and Putnins (2015) (from memory).
- **Type · shape · horizon:** flow · cross-sectional · 15:30 to 1-3 days.
- **Instruments and universe:** L1000.
- **Inputs and timing:** `trf_volume_share_1530`, `retail_volume_share_1530`, `ofi_tick_1530`, `volume_1530` (usable 15:30), each against the stock's own 20-day history.
- **Rule:** non-retail dark share = `trf_volume_share_1530 − retail_volume_share_1530`; trigger if its own-history z > 2, volume above normal and sector-relative `|r(open,15:30)| < 0.5 σ_d`. Direction = sign of `ofi_tick_1530` on the lit tape (the dark trader's hedges and the leak). MOC in that direction, exit MOC 2 sessions later.
- **Variants:** (a) direction from lit flow; (b) direction from block prints' signs (FL72 feature); (c) hold 1, 2, 5 days; (d) intraday only: enter 15:30, exit close; (e) require persistence two days running.
- **Costs:** 20-40 a day; auctions.
- **Predictions:** +5-15 bp over 2 days. Doubt it: direction is the weak link; if results are symmetric noise around zero the idea fails.
- **Closest known effect:** none direct.
- **Priority:** C — the signal is clean, the direction is a guess.

## E. Expiries, price levels, the clock and other mechanics

#### FL76 · `expiry_pinning` — optionable stocks are pulled to strikes on expiry Fridays
- **Thesis:** On option expiry days, hedging by market makers who are long options (they sell as the stock rises above the strike and buy as it falls below) and trading by option writers pull stock prices toward the nearest heavily traded strike. Closing prices cluster at strikes on expiry Fridays and not on other Fridays.
- **Origin:** Ni, Pearson and Poteshman (2005), "Stock price clustering on option expiration dates"; Golez and Jackwerth (2012) for index futures (from memory).
- **Type · shape · horizon:** calendar · event, per stock · 13:00 to close on expiry Fridays.
- **Instruments and universe:** L300 (active options), price $20-$500; sector-ETF hedge.
- **Inputs and timing:** monthly expiry calendar (third Fridays; weekly Fridays as a variant from 2012); price at the decision time; strike grid assumed from the price: $1 below $50 (variant $2.50), $5 from $50 to $200, $10 above; no option data, so the "heavily traded strike" is assumed to be the nearest multiple of $5 (main) for all prices above $25.
- **Rule:** at 13:00 on a monthly expiry Friday, for names with no news that day and `d = (P − K)/P` where K is the nearest $5 multiple: if `0.3% < |d| < 1.5%`, trade toward K (short if above, long if below), vVWAP(3); exit when the price touches K or MOC. Size ∝ 1/σ_d.
- **Variants:** (a) monthly expiries (main), weekly Fridays, non-expiry Fridays as the placebo; (b) decision at 11:00, 13:00, 14:30; (c) strike grid $5 or $10 (or $1 for low prices); (d) only stocks that have crossed K at least twice already that day (a pin in progress); (e) low-volatility days only (pins break on trend days: skip if SPY has moved more than 1 σ_d).
- **Costs:** 12 days a year (52 with weeklies), 50-100 names; 3 bp; target moves are 30-150 bp toward K but only a fraction is captured.
- **Predictions:** +5-15 bp per trade on monthly expiries against zero on placebo Fridays; stronger for high-option-activity large caps, in calm markets, and in 2012-2019 more than 2020-2021 (when customers were long gamma and dealers short, which unpins). Doubt it if placebo Fridays look the same.
- **Closest known effect:** the paper documents clustering of closes; we test whether the intraday pull is tradeable.
- **Priority:** B — documented mechanism with a clean placebo; lacking open interest costs precision.

#### FL77 · `pin_release` — pinned stocks resume their earlier trend after expiry
- **Thesis:** A stock held at a strike through expiry week has had its move suppressed by hedging. On Monday the hedges are gone and the suppressed move happens.
- **Origin:** new; a corollary of FL76.
- **Type · shape · horizon:** calendar · event · Friday close to the next 1-3 sessions.
- **Instruments and universe:** L300.
- **Inputs and timing:** Friday's minute bars (known by `T_cut − 2` for the pin test up to that time), the 10-session sector-relative return to the Thursday before expiry week.
- **Rule:** *pinned* if on the expiry Friday the stock stayed within 0.5% of a $5 multiple from 13:00 to `T_cut − 2` and its day range was under 0.6× normal. MOC on Friday in the direction of the sector-relative return over the 10 sessions before expiry week (if beyond 1 σ); exit MOC 2 sessions later.
- **Variants:** (a) direction from the prior trend (main); (b) direction from Friday's signed flow (`ofi_tick_1530`): the side that was absorbed; (c) hold 1, 2, 5 sessions; (d) monthly expiries only; (e) non-directional check: is next-week absolute return larger for pinned names (diagnostic).
- **Costs:** 12 dates, 10-30 names; auctions.
- **Predictions:** +10-30 bp over 2 sessions. Doubt it if pinned names' next-week volatility is no higher than others'.
- **Closest known effect:** none.
- **Priority:** C — direction is uncertain even if the release is real.

#### FL78 · `expiry_week_shape` — large caps drift up in expiry week; find the leg
- **Thesis:** Returns of large, heavily optioned stocks are higher in the week of the third Friday, attributed to dealers' hedge rebalancing as options decay. If hedging drives it, it should sit in specific legs of the day (hedges are adjusted near the close and at the open).
- **Origin:** Stivers and Sun (2013), "Returns and option activity over the option-expiration week for S&P 100 stocks" (from memory).
- **Type · shape · horizon:** calendar · time series · Monday open to Friday open of expiry week, by leg.
- **Instruments and universe:** SPY, QQQ; the top 100 stocks by market cap against ranks 500-1,000.
- **Inputs and timing:** the calendar.
- **Rule:** long the top-100 basket (or SPY) from the close of the Friday before expiry week to the open of expiry Friday; test overnight-only, intraday-only and last-hour-only legs; trade the legs that carry it. Long-short against mid caps as the hedge.
- **Variants:** (a) all legs; (b) overnight only; (c) last hour only; (d) top 100 minus mid caps; (e) the week after expiry short (the reported give-back).
- **Costs:** 12 weeks a year; small.
- **Predictions:** +20-40 bp per expiry week for the top 100 over mid caps, mostly overnight. Doubt it if it is absent after 2012 (weekly and daily expiries spread the effect across all weeks).
- **Closest known effect:** the paper.
- **Priority:** C — likely diluted by the growth of weekly options.

#### FL79 · `index_expiry_mean_reversion` — the index is sticky on expiry afternoons when dealers are long gamma
- **Thesis:** On expiry afternoons the gamma of at-the-money index options is at its highest. If dealers are long it (calm, rising markets), their hedging sells every rise and buys every dip, and SPY mean-reverts around round strikes.
- **Origin:** adapted from Golez and Jackwerth (2012) and FL5 (from memory).
- **Type · shape · horizon:** reversal · time series · 30 minutes, 12:00-15:30 on expiry days.
- **Instruments and universe:** SPY, QQQ, IWM.
- **Inputs and timing:** expiry calendar: monthly Fridays throughout; weekly Fridays; Monday and Wednesday SPY expiries from 2016-2018 (dates by rule); the FL5 regime proxy; minute bars.
- **Rule:** on expiry days in the long-gamma regime, from 12:00 to 15:00: when SPY's 30-minute return exceeds 0.75 σ_w, enter against it; exit after 30 minutes. In the short-gamma regime do nothing (variant: follow the move).
- **Variants:** (a) monthly, weekly, all expiries; (b) non-expiry days as the control; (c) threshold 0.5, 0.75, 1 σ; (d) anchored to the nearest $5 SPY strike: fade moves away from it; (e) hold to close.
- **Costs:** 1-3 trades on 12-100 days a year; 1 bp.
- **Predictions:** +2-4 bp per trade on expiry days, zero on control days. Doubt it if control days are the same (then it is ordinary intraday mean reversion in calm markets).
- **Closest known effect:** FL5.
- **Priority:** C — small edge, needs the regime proxy to be right.

#### FL80 · `round_number_barrier` — whole-dollar and ten-dollar levels hold on first touch
- **Thesis:** Limit orders and option strikes cluster at round prices; investors buy just below and sell just above them. A stock approaching a major round number for the first time in days meets resting supply (from below) or demand (from above) and stalls or bounces, unless news and volume carry it through, in which case stop orders beyond the level extend the move.
- **Origin:** Bhattacharya, Holden and Jacobsen (2012), "Penny wise, dollar foolish"; Harris (1991) and Osler (2003, currencies) on clustering and stops (from memory).
- **Type · shape · horizon:** price level · event · 15-60 minutes.
- **Instruments and universe:** L1000; levels: multiples of $10 for prices $20-$200, $50 above, and $5 for prices under $50.
- **Inputs and timing:** 1-minute bars; the level must not have been touched in the previous 10 sessions (daily highs and lows); news timestamps.
- **Rule:** first touch from below (minute high ≥ level − 0.05% while the previous close was at least 1% below): if no news and volume in the approach is under 2× normal, short at the touch with a limit at the level (fill if a later trade prints at or above it), exit after 30 minutes or at a stop 0.5% above. Mirror from above. Breakout variant: if the price closes a 5-minute bar beyond the level by 0.2% on volume above 3× normal, follow for 60 minutes.
- **Variants:** (a) barrier or breakout; (b) levels $5, $10, $50, $100; (c) hold 15, 30, 60 minutes; (d) expiry weeks only (strikes add to the level); (e) quote-based: depth at the level from NBBO (build, only if the bar version shows promise).
- **Costs:** 20-60 a day; limit entry, marketable exit, about 2-3 bp in L300.
- **Predictions:** barrier +3-6 bp; breakout +5-10 bp. Doubt it if a placebo level (multiples of $10 plus $3.70) gives the same.
- **Closest known effect:** round-number clustering; support and resistance.
- **Priority:** C — weak expected edge, simple placebo.

#### FL81 · `prior_extreme_first_touch` — yesterday's high and low and the 52-week high as stop and limit clusters
- **Thesis:** Traders anchor on the previous day's high and low and on the 52-week high: profit-taking limits sit just below them, stop and breakout orders just beyond. A first touch without news stalls; a break on volume triggers the stops and runs.
- **Origin:** George and Hwang (2004) on the 52-week high; Osler (2003) on stop clusters (from memory); intraday rule new.
- **Type · shape · horizon:** price level · event · 15-60 minutes (stall) or to the close (break).
- **Instruments and universe:** L1000.
- **Inputs and timing:** previous session's high and low, the 252-day high (split-adjusted, from daily bars to yesterday), 1-minute bars, news timestamps.
- **Rule:** as FL80 with the level = the 52-week high (main), yesterday's high, yesterday's low. Stall: first touch after 10:00 with no news and normal volume: fade for 30 minutes. Break: a 5-minute close 0.3% beyond on volume above 3× normal: follow to MOC.
- **Variants:** (a) the three levels; (b) stall or break; (c) time of day (morning breaks against afternoon breaks); (d) days with the stock within 2% of the level at the open only; (e) hold the break overnight (the 52-week-high effect is slow).
- **Costs:** 30-80 a day; 3-4 bp.
- **Predictions:** stall +3-5 bp; break +8-15 bp to the close for 52-week highs with volume. Doubt it if levels shifted by 1% do as well.
- **Closest known effect:** breakout trading; overlaps the time-series lens, kept here for the order-cluster story.
- **Priority:** C — overlap with another lens; modest prior.

#### FL82 · `vwap_gap_afternoon` — distance from the day's VWAP shapes afternoon flow
- **Thesis:** Institutional orders are benchmarked to the day's VWAP. A buyer working an order in a stock that has run far above VWAP is behind the benchmark and slows down; sellers benchmarked to VWAP are ahead and speed up. Net: without news, a large gap to VWAP at 14:00 partly closes by the close.
- **Origin:** new; VWAP-benchmark behaviour follows Madhavan (2002) and practitioner literature (from memory).
- **Type · shape · horizon:** reversal · cross-sectional · 14:00 to close.
- **Instruments and universe:** L1000 (exact bar VWAP exists for ranks 1-1,000 in 2012-2021; elsewhere the hlc3 approximation).
- **Inputs and timing:** running VWAP from 09:30 to 14:00 (bars complete at 14:00), price at 14:00, volume against normal, news timestamps.
- **Rule:** `g = P_1400 / VWAP_(09:30-14:00) − 1`, sector-relative, XS z. Among no-news names with normal volume (0.7-1.5× the usual): long the bottom decile, short the top; vVWAP(3) in, MOC out.
- **Variants:** (a) low-volume names (reversal expected) against high-volume names (continuation expected, FL15); (b) decision 13:00, 14:00, 15:00; (c) exit 15:30 or close; (d) signal scaled by σ_w; (e) news names as the control.
- **Costs:** 200 names a day; 3-4 bp; needs 5 bp.
- **Predictions:** +2-5 bp in normal-volume names; sign flips with volume above 2×. Doubt it if the volume split doesn't matter.
- **Closest known effect:** intraday reversal; here the anchor is the benchmark institutions are measured against.
- **Priority:** C — the sign depends on a split that needs to work.

#### FL83 · `round_time_order_start` — a new algorithmic order starts on the hour or half hour
- **Thesis:** Scheduled execution algorithms are launched at round clock times and slice evenly from there. A jump in volume with one-signed flow in the first minutes after :00 or :30, absent just before, marks a new parent order that will keep trading for the next half hour or more.
- **Origin:** new; clock-time periodicity in trading is documented by Hasbrouck and Saar (2013) and in practitioner studies of volume spikes at round times (from memory).
- **Type · shape · horizon:** flow · event, per stock · 25-55 minutes.
- **Instruments and universe:** L1000, no news in the last hour.
- **Inputs and timing:** *(build)* per-minute signed volume (tick rule) and volume; the trigger uses minutes :00-:04 after a round time T ∈ {10:00, 10:30, …, 15:00} against :50-:59 before it.
- **Rule:** at T + 5 min: trigger if volume in [T, T+5) ≥ 2.5× volume in [T−10, T−5) and [T−5, T) averaged, signed-flow imbalance in [T, T+5) beyond ±0.4, and imbalance in the 10 minutes before below 0.15 in absolute value. Enter in the flow's direction, vVWAP(2); exit at T + 30 (main) or T + 60.
- **Variants:** (a) hours only, half hours, or both; (b) exit T+30, T+60, or when 5-minute flow flips; (c) placebo: the same trigger at T + 13 minutes; (d) volume threshold 2×, 2.5×, 4×; (e) bars only (no build): use price change sign in place of signed flow.
- **Costs:** 30-100 triggers a day; 3-4 bp; needs 6 bp, so thresholds must be strict.
- **Predictions:** +3-8 bp over the next 25 minutes; nothing at placebo times. Doubt it if placebo times give the same continuation (then it is generic flow momentum).
- **Closest known effect:** order-flow persistence; adds the clock as the identifier of a fresh order.
- **Priority:** B — a specific, falsifiable footprint that needs the per-minute flow build.

#### FL84 · `clockwork_child_orders` — second-level periodicity reveals a time-sliced order and when it will stop
- **Thesis:** Time-slicing algorithms send child orders at fixed intervals, so their trades bunch in the first second or two of each minute (or every 30 seconds). A stock whose share of volume in those seconds jumps is being worked by such an algorithm; its direction is the sign of those prints, and the order usually ends at a round time or the close.
- **Origin:** adapted from Hasbrouck and Saar (2013), who show clock-time periodicity in message activity (from memory); the directional use is new.
- **Type · shape · horizon:** flow · event, per stock · 15-60 minutes.
- **Instruments and universe:** L1000 names with enough trades per minute (median above 30).
- **Inputs and timing:** *(build)* per stock and 5-minute bucket: the share of volume and the signed volume printed in seconds 0-1 of each minute (and at second 30), against the expected 2/60 share.
- **Rule:** every 15 minutes: `clock share` over the last 15 minutes ≥ 3× the expected share and ≥ 3× the stock's own 20-day median for that time of day, with signed volume of those prints beyond ±0.5. Enter with the sign, vVWAP(2); exit at the next round half hour at least 15 minutes away, or when the clock share drops back for 10 minutes.
- **Variants:** (a) seconds 0-1; (b) 30-second cycle; (c) exits; (d) combined with FL83; (e) reversal after the order ends (enter against it when the clock share drops; hold 30 minutes).
- **Costs:** unknown trigger rate (probably 20-50 a day at strict thresholds); 3-4 bp.
- **Predictions:** +3-6 bp while the order runs; +3-5 bp reversal after it stops. Doubt it if clock prints are market-wide bursts (index arbitrage at minute boundaries), not stock-specific.
- **Closest known effect:** none tradeable that I know.
- **Priority:** C — the most speculative build in this file; cheap once per-second features exist.

#### FL85 · `lunch_liquidity_vacuum` — midday moves on thin volume come back
- **Thesis:** Between about 11:30 and 13:30 volume and depth are at the day's low, so a moderately sized order moves the price more than at other times. Such moves, when not on news and not on unusual volume, are liquidity concessions and revert within the hour.
- **Origin:** new as a time-of-day rule; intraday liquidity provision returns follow Hendershott and Menkveld-style inventory models and Nagel (2012) at daily frequency (from memory).
- **Type · shape · horizon:** liquidity provision · cross-sectional event · 30-60 minutes.
- **Instruments and universe:** L1000, sector-neutral.
- **Inputs and timing:** 5-minute panel; volume in the move against the same clock window's 20-day median; news timestamps.
- **Rule:** every 15 minutes from 11:45 to 13:30: sector-relative `r(t − 30, t)`; trigger if `|r| > 2.5 σ_w(30 min, that time of day)`, volume in those 30 minutes under 1.5× normal, no news in the last 2 hours. Enter against the move by limit order at the last price (filled if a trade prints at or through it in the next 3 minutes; else cancel), exit after 45 minutes with vVWAP(3). One position per name per day.
- **Variants:** (a) the same trigger at 10:00-11:00 and 14:30-15:30 as controls (expect weaker reversion: more informed flow); (b) exit 30, 45, 90 minutes, close; (c) high-volume moves (expect continuation); (d) marketable entry; (e) thresholds 2, 2.5, 3 σ.
- **Costs:** 20-50 a day; limit entry halves the cost, about 2-3 bp in L300; needs 5 bp.
- **Predictions:** +5-10 bp per trade at midday, half that in the controls. Doubt it if time of day doesn't matter.
- **Closest known effect:** intraday reversal (time-series lens); this version rests on the clock.
- **Priority:** B — a clear who-pays-whom story and a control by time of day.

#### FL86 · `early_close_and_pre_holiday` — thin half days and the session before a holiday
- **Thesis:** Returns before holidays have been abnormally high, and on 13:00-close days the usual close mechanics (rebalancing, hedging, auctions) are compressed into a thin market. Both shift where the day's return is earned, and make close-related trades (FL1, FL4, FL11) behave differently.
- **Origin:** Ariel (1990), Lakonishok and Smidt (1988) on pre-holiday returns (from memory); the early-close mechanics are new.
- **Type · shape · horizon:** calendar · time series · the pre-holiday session by legs; on early closes 12:30 to 13:00.
- **Instruments and universe:** SPY, IWM; small caps against large.
- **Inputs and timing:** the exchange calendar (known years ahead).
- **Rule:** (i) MOC long IWM and SPY two sessions before a market holiday, exit MOC on the pre-holiday session; legs tested separately (overnight, intraday, last hour). (ii) On early-close days run FL4 at 12:30 with the 09:30-10:00 signal and exit at the 13:00 auction.
- **Variants:** (a) all holidays or only Thanksgiving, Christmas, Independence Day; (b) small minus large; (c) the last hour only; (d) the session after the holiday short; (e) the last five sessions of the year as a block.
- **Costs:** about 9 holidays a year; negligible.
- **Predictions:** +10-20 bp on pre-holiday sessions (it was larger historically); mostly in the last hour and overnight. Doubt it if absent since 2012.
- **Closest known effect:** pre-holiday effect.
- **Priority:** C — old and probably decayed; more useful as a conditioner.

#### FL87 · `pre_fomc_drift` — stocks rise in the 24 hours before the FOMC statement
- **Thesis:** The index has earned a large part of its premium in the 24 hours before scheduled FOMC announcements, with no matching move in bonds; one reading is that positioning and hedges are unwound as the uncertainty nears its end.
- **Origin:** Lucca and Moench (2015), "The pre-FOMC announcement drift" (from memory).
- **Type · shape · horizon:** calendar · time series · 14:00 the day before to 13:55 on the day.
- **Instruments and universe:** SPY, QQQ, IWM; high-beta against low-beta stocks.
- **Inputs and timing:** `fomc.parquet`: scheduled meeting statement dates and times (use only scheduled meetings: exclude unscheduled statements, which were not known in advance).
- **Rule:** long SPY at 14:00 on the day before a scheduled statement, exit 13:55 on the day (10 minutes before for 14:15 and 12:30 statements). Legs: afternoon before, overnight, morning of.
- **Variants:** (a) the three legs separately; (b) only meetings with a press conference or projections (`sep`); (c) high-beta minus low-beta basket; (d) only when VIX rose over the previous 5 sessions (more hedges to unwind); (e) 2012-2015 against later (reported to have weakened).
- **Costs:** 8 a year; 1 bp.
- **Predictions:** +15-30 bp per meeting, most of it overnight and in the morning; larger with elevated VIX. Doubt it if 2016-2023 shows nothing.
- **Closest known effect:** the paper; shared with the events lens.
- **Priority:** B — few events but one of the largest documented calendar premia.

#### FL88 · `gold_fix_window` — gold is pressed into the London afternoon fix and recovers after
- **Thesis:** Producers and funds sell at the London PM benchmark (15:00 London, 10:00 New York), and dealers hedge ahead of it. Gold has tended to fall into the fix and rebound after it.
- **Origin:** Caminschi and Heaney (2014); Abrantes-Metz and Metz (working paper) (from memory).
- **Type · shape · horizon:** calendar · time series · 09:45 to 10:45.
- **Instruments and universe:** GLD, GDX.
- **Inputs and timing:** the clock; in weeks when UK and US daylight-saving time differ the fix is at 11:00 New York (natural experiment); the fix became an electronic auction in March 2015 (regime split).
- **Rule:** short GLD at 09:45, cover 10:00; long at 10:02, exit 10:45. Conditional form: if `r(09:30, 10:00) < −0.5 σ_w`, long at 10:02, exit 10:45.
- **Variants:** (a) unconditional or conditional; (b) GDX (leveraged to gold); (c) before and after March 2015; (d) the clock-mismatch weeks at 11:00; (e) exits 10:30, 10:45, 12:00.
- **Costs:** daily if unconditional (1-2 bp in GLD, so only the conditional form can pay); 50-80 a year conditional.
- **Predictions:** +2-5 bp conditional rebound before 2015, less after. Doubt it if the mismatch weeks show the effect at 10:00 and not at 11:00.
- **Closest known effect:** the papers.
- **Priority:** C — one instrument, likely weakened by the 2015 reform.

#### FL89 · `oil_settlement_window` — flows into the 14:30 crude settlement reverse after it
- **Thesis:** Crude futures settle on trading between 14:28 and 14:30 New York; index funds, the oil fund itself and hedgers who need the settlement price trade into it. A push into the settlement on no news reverses after.
- **Origin:** new as a rule; settlement-window effects in commodities are documented in practitioner and regulatory studies (from memory).
- **Type · shape · horizon:** calendar · time series · 14:30 to 15:15.
- **Instruments and universe:** USO; XOP, OIH and XLE as slower followers.
- **Inputs and timing:** minute bars of USO; the clock; USO's roll days (public schedule: roughly two weeks before the front contract expires; exact dates in the fund's roll calendar, not in our data).
- **Rule:** `p = r(14:00, 14:30)` for USO; if `|p| > 1.5 σ_w`, enter against it at 14:31 vVWAP(2); exit 15:15. Energy-stock form: trade XOP against the move with the same timing.
- **Variants:** (a) USO; (b) XOP or OIH; (c) roll-window days only (inferred from spikes in USO's own volume until the fund's roll calendar is acquired); (d) threshold 1, 1.5, 2 σ; (e) exit 15:00, 15:15, close.
- **Costs:** 40-60 a year; 2-3 bp.
- **Predictions:** +5-10 bp. Doubt it if the move into settlement continues after it (information, for example inventory headlines).
- **Closest known effect:** benchmark-fixing reversals (FL88).
- **Priority:** C — few instruments; plausible.

#### FL90 · `large_tick_liquidity_provision` — earn the spread where one cent is wide
- **Thesis:** For low-priced, liquid stocks the one-cent tick is a large spread in basis points (10 bp at $10), queues are long, and the price bounces between bid and ask for long stretches. A patient limit order that joins the queue after a small adverse move earns most of a tick when the bounce comes; the tick is wider than the adverse selection for names with heavy two-way retail flow.
- **Origin:** new as a rule; tick-size constraints follow O'Hara, Saar and Zhong (2019) and Yao and Ye (2018) (from memory).
- **Type · shape · horizon:** liquidity provision · per stock · minutes.
- **Instruments and universe:** universe names priced $5-$15 with high dollar volume and a spread locked at one cent (the data card's cost table: about 5.8 bp effective half-spread under $10).
- **Inputs and timing:** *(build, quotes)* NBBO at 1-second resolution for these names (a subset, so the job is smaller): bid, ask, sizes; trades with size and time. Fill rule: a buy limit at the bid placed at time *t* is filled when cumulative trade volume at that price after *t* exceeds the displayed size at *t* (queue-behind assumption), or when a trade prints below it.
- **Rule:** when the mid has fallen two ticks in the last 5 minutes with no news and the bid size is at least 2× the ask size, post a buy at the bid; if filled, post the sale one tick higher; cancel the entry after 5 minutes; stop out with a marketable order if the bid drops one tick below entry. Mirror on the sell side.
- **Variants:** (a) the queue-imbalance condition on or off; (b) midday only; (c) retail-heavy names (uninformed flow); (d) hold for two ticks; (e) trade-data-only approximation: enter when trades print at a new low price level for 3 minutes in a row, fill if later volume at that price exceeds a threshold.
- **Costs:** no spread paid on winners; one tick lost on stops; exchange rebates ignored (conservative). Needs a win rate above about 55% at one tick each way.
- **Predictions:** +2-4 bp per round trip net of stops in the most tick-constrained, retail-heavy names; negative in names with informed flow. Doubt it if the queue model's fills are mostly adverse (filled only when the price is about to drop).
- **Closest known effect:** market making; at our size the queue position is the whole question.
- **Priority:** B — the only frequent-trading idea here I believe in; needs the quote build and an honest fill model.

#### FL91 · `after_hours_no_news_dislocation` — thin after-hours prints away from the close revert by the open
- **Thesis:** After 16:00 a few hundred shares can move a stock's last price by a percent. When there is no news or filing, an after-hours price far from the close is a liquidity artefact, and a resting limit order there gets paid by the next open.
- **Origin:** new; after-hours price discovery follows Barclay and Hendershott (2003) (from memory).
- **Type · shape · horizon:** liquidity provision · per stock · after hours to the next open.
- **Instruments and universe:** L1000 without earnings that evening or the next morning and with no article or filing after 15:00.
- **Inputs and timing:** after-hours minute bars (16:00-20:00), `close_auction_price` or the daily close (physically public minutes after 16:00), Benzinga `published` and EDGAR `accepted` up to the decision minute; SPY's after-hours move for adjustment.
- **Rule:** at 16:10 place limit orders for each eligible name: buy at close × (1 − 1%) adjusted for beta × SPY's move since 16:00 (re-priced every 15 minutes until 19:45), sell at close × (1 + 1%). Filled if an after-hours trade prints at or through the limit after the order time (assume a fill of at most the printed volume). Cancel a name as soon as any article or filing appears. Exit MOO.
- **Variants:** (a) offsets 0.5%, 1%, 2%; (b) pre-market version, 07:00-09:25, exit at 10:00; (c) exit at the open or at 10:00; (d) exclude names whose peers report that evening; (e) only names with at least 5 after-hours trades (some liquidity).
- **Costs:** entry at our price; MOO exit 1.2 bp; fills are rare and small, so capacity is low. Main risk: news that Benzinga carries late or not at all (the wire time is not in our data).
- **Predictions:** fill-conditional +30-60 bp to the open. Doubt it if fill-conditional returns are negative, which would mean fills are news we can't see.
- **Closest known effect:** none tradeable; FL12 and FL28 in the thinnest session.
- **Priority:** C — small capacity and a news-timing risk, but large edge per fill.

#### FL92 · `index_member_excess_comovement` — index members overshoot on big index-flow days
- **Thesis:** When the index is driven by futures and ETF flow, arbitrage transmits the flow to member stocks in proportion to index weight, whatever their own news. Members move more than matched non-members on such days, and the excess reverts once the flow stops.
- **Origin:** adapted from Barberis, Shleifer and Wurgler (2005) and Ben-David et al. (2018) (from memory); the intraday matched-pair design is new.
- **Type · shape · horizon:** relative value · cross-sectional · `T_cut` to the next open or close.
- **Instruments and universe:** estimated S&P 500 members ranked 300-500 by market cap against non-members of similar size, sector and beta in L1000 (the membership estimate is least reliable exactly here: see open questions); for IWM, estimated Russell 2000 members against Russell 1000 names near the boundary.
- **Inputs and timing:** SPY's `r(prev close, T_cut − 2)`, SPY `ofi_tick_1530` and volume against normal; membership estimate (`sp500_members_pit`), betas (previous session).
- **Rule:** on days when `|SPY move| > 1.5 σ_d` and SPY volume is above 1.5× normal: MOC short members and long matched non-members if SPY is up (reverse if down), beta-neutral; exit MOO (main) or MOC next session.
- **Variants:** (a) exit open or close; (b) intraday leg instead: at 15:30 go with the flow (long members on up days) to the close, on the view that index funds' closing basket adds to the excess; (c) trigger on SPY signed flow, not return; (d) Russell 2000 version with IWM; (e) weight by passive ownership.
- **Costs:** 30-50 days a year, 100-200 names a side; auctions; 2.5 bp.
- **Predictions:** +3-6 bp reversal overnight. Doubt it if members and non-members can't be told apart even on the largest flow days (then the membership estimate is too noisy, or arbitrage spreads flow to all correlated names).
- **Closest known effect:** index comovement.
- **Priority:** B — tests a core premise of the whole flow lens with an internal control.

#### FL93 · `first_and_last_hour_divergence` — the "smart money" gap between the last hour and the first half hour
- **Thesis:** The first half hour reflects overnight retail orders and emotion; the last hour reflects institutions. When the index keeps rising in the first half hour but falling in the last hour for days, informed money is leaving, and the reverse.
- **Origin:** the Smart Money Index (Don Hays; popular among practitioners) (from memory); stock-level use is new.
- **Type · shape · horizon:** time-of-day flow · time series and cross-sectional · days.
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs; stocks in L1000 as a cross-sectional variant.
- **Inputs and timing:** for each past session, `r(09:30, 10:00)` and `r(15:00, 16:00 close)`; all known by the next session.
- **Rule:** `SMI_t = Σ over the last 10 sessions of [r(15:00, close) − r(09:30, 10:00)]`, standardised on its own 1-year history. If z > 1.5, MOC long and hold 5 sessions; if z < −1.5, short. Stock version: XS z of the same quantity within sector, long top decile and short bottom, 5-session hold.
- **Variants:** (a) lookback 5, 10, 20 sessions; (b) last hour alone; (c) the overnight return in place of the first half hour; (d) stock version; (e) hold 1, 5, 10 sessions.
- **Costs:** low turnover; auctions.
- **Predictions:** +10-30 bp over 5 sessions for the index after extreme readings. Doubt it: the published track record is anecdotal; the stock-level version is the fresher test.
- **Closest known effect:** FL23-FL24 (clientele by time of day), which is the academic form of the same idea.
- **Priority:** C — folklore with a testable core.

#### FL94 · `friday_afternoon_derisking` — risk is cut before weekends in stressed markets
- **Thesis:** In stressed periods dealers and leveraged funds reduce positions before the weekend, when they can't trade. On Friday afternoons after a volatile week the index is sold into the close and the selling is given back at Monday's open if nothing happened.
- **Origin:** new; weekend effects follow French (1980) and later work (from memory).
- **Type · shape · horizon:** calendar · time series · Friday 14:00 to close; close to Monday open.
- **Instruments and universe:** SPY, IWM, HYG.
- **Inputs and timing:** VIX previous close against its 1-year median; the week's return to Friday 14:00.
- **Rule:** on Fridays with VIX above 1.3× its 1-year median and a negative week-to-date return: short SPY at 14:00, cover MOC; then MOC long, exit Monday MOO.
- **Variants:** (a) the afternoon leg; (b) the weekend leg; (c) long weekends; (d) VIX threshold 1.2×, 1.3×, 1.5×; (e) HYG, where weekend risk aversion should be strongest.
- **Costs:** 5-10 Fridays a year; 1 bp.
- **Predictions:** −10-20 bp Friday afternoon, +10-20 bp over the weekend. Doubt it if Thursdays show the same pattern.
- **Closest known effect:** weekend effect, FL20.
- **Priority:** C — few events; overlaps FL20 and FL4.

#### FL95 · `unexplained_auction_volume` — a closing-auction spike we can't explain marks an index trade we can't see
- **Thesis:** We lack S&P 400/600, MSCI, FTSE and ETF-specific change lists. But their trades show up as a closing-auction volume many times normal in a single stock on a day with no calendar event for the market as a whole. The price pressure of that auction reverts over the following days, as in FL40.
- **Origin:** new.
- **Type · shape · horizon:** reversal · event · next open to 3-5 sessions.
- **Instruments and universe:** all 2,000 (the events are in mid and small caps).
- **Inputs and timing:** yesterday's `close_auction_volume` and `close_auction_share` (known today), `close_auction_price`, `vwap_last30`, the 3-session sector-relative return before the event; flags to exclude market-wide event days and known S&P 500 and Russell events; earnings dates.
- **Rule:** event if `close_auction_volume` ≥ 8× its 60-session median and ≥ 30% of the day's volume, on a session where fewer than 5% of names have such a spike, no earnings within 2 sessions. Direction of the index trade = sign of the sector-relative return over the event day and the 3 sessions before it (positioning ahead of the close). Next session MOO against that direction; exit MOC 3 sessions later; sector-ETF hedge.
- **Variants:** (a) thresholds 5×, 8×, 12×; (b) direction from the event day's `r(15:30, close)` only; (c) hold 1, 3, 5 sessions; (d) market-wide event days included with the same single-stock threshold relative to that day's median spike; (e) follow instead of fade for 1 session (multi-day index trades).
- **Costs:** 2-6 events a day; auctions; 2.5 bp.
- **Predictions:** +30-60 bp reversal over 3 sessions. Doubt it if the direction rule is no better than a coin (check: the pre-event run-up should be positive for known S&P 500 additions when the rule is run on them as a test set).
- **Closest known effect:** index-inclusion reversal, extended to indices we have no lists for.
- **Priority:** B — turns our tick features into a detector for many more index events than the tables hold.

#### FL96 · `after_hours_announcement_detector` — find index announcements from the evening tape
- **Thesis:** S&P announces additions to all its indices around 17:15. A stock that suddenly trades heavy volume with a jump between 17:10 and 18:00, without an earnings release, has very likely been added to an index (S&P 400 and 600 changes are not in our tables). The drift to the effective date is larger for smaller indices' additions.
- **Origin:** new.
- **Type · shape · horizon:** event · event-triggered · next open to 3-5 sessions (the effective date is unknown: usually 3-7 sessions later).
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** after-hours minute bars; Benzinga articles after 16:00 (to exclude earnings, guidance and deals: a language model can classify the evening's articles for the stock as index-related or not: ask "is this an index inclusion or deletion announcement, and for which index and effective date?"); earnings calendar.
- **Rule:** trigger if volume between 17:10 and 18:00 ≥ 20× the stock's median for that window, the price at 18:00 is ≥ 2% above (below) the close, and there is no earnings release, filing or non-index article since 16:00. Additions (jump up): MOO long next session, exit MOC 3 sessions later; deletions the reverse. Hedge with IWM.
- **Variants:** (a) bars only; (b) bars plus the language-model classification, with the effective date read from the article to time the exit at the effective close; (c) entry in the after-hours session at 18:00 by limit; (d) hold 1, 3, 5 sessions; (e) apply FL40's reversal after the effective close when the date is known.
- **Costs:** 50-150 events a year; mid and small caps; auctions.
- **Predictions:** +50-150 bp from the next open over 3 sessions for small-index additions in 2012-2019, less later. Doubt it if most triggers turn out to be deal news or guidance that Benzinga missed.
- **Closest known effect:** index effect for the S&P 600 and 400.
- **Priority:** B — recovers an event family the data card says we don't have.

#### FL97 · `etf_open_dislocation` — sector ETFs are mispriced in the first minutes, before their stocks have opened
- **Thesis:** ETFs open at 09:30:00, but their constituents open over the next seconds and minutes. Until then market makers quote the ETF wide and its first prints can sit away from fair value; the gap closes within minutes as the stocks open.
- **Origin:** new as a rule; opening ETF mispricing was studied after 24 August 2015 (SEC staff note) (from memory).
- **Type · shape · horizon:** relative value · time series per ETF · 2-15 minutes.
- **Instruments and universe:** sector and industry ETFs against SPY (and against their own basket, once it is open).
- **Inputs and timing:** ETF and SPY 1-minute bars; `open_auction_price` of each; pre-market last prices; betas of each ETF on SPY from the previous 60 sessions of open-to-10:00 returns.
- **Rule:** at 09:32: `e = r_ETF(prev close, 09:32) − beta × r_SPY(prev close, 09:32) − [the same quantity measured at 09:27 pre-market, if the ETF traded]`. If `|e| > 3×` its trailing standard deviation, trade the ETF against `e` and hedge with SPY; exit 09:45.
- **Variants:** (a) the pre-market adjustment on or off; (b) decision at 09:31, 09:32, 09:35; (c) exits 09:40, 09:45, 10:00; (d) high-volatility opens only (overnight SPY move above 1 σ); (e) industry ETFs with slow-opening small constituents (XBI, KRE).
- **Costs:** a few a week; open spreads in sector ETFs 2-5 bp; needs 8-10 bp.
- **Predictions:** +5-15 bp per trigger; much more on disorderly opens. Doubt it if the residual is information about the sector's own overnight news (then it doesn't revert).
- **Closest known effect:** ETF arbitrage; overlaps the lead-lag lens.
- **Priority:** B — a structural cause, liquid instruments, quick test.

#### FL98 · `five_dollar_threshold` — crossing below five dollars forces some holders out
- **Thesis:** Below $5 a stock loses margin eligibility at many brokers and falls outside many institutional mandates. A stock that crosses below $5 faces forced selling for a day or two, and then a relief bounce; crossing back above brings buyers back.
- **Origin:** new as an intraday rule; price-level institutional constraints are documented in studies of low-priced stocks and reverse splits (from memory).
- **Type · shape · horizon:** price level · event · trigger to the close; 1-3 sessions.
- **Instruments and universe:** universe members (priced at least $5 at the monthly rebuild) that fall through $5 within the month.
- **Inputs and timing:** minute bars; the previous 20 sessions' lows (to require a first cross).
- **Rule:** trigger: first 5-minute close below $4.95 after 20 sessions above $5. Short at the trigger (borrow permitting), cover MOC; then MOC long on the second session after the cross, exit 3 sessions later. Placebo: the same rule at $6 and $4.
- **Variants:** (a) the pressure leg; (b) the bounce leg; (c) the cross back above $5.05; (d) thresholds $5 against the placebos; (e) the daily-close version (margin rules apply to closing prices).
- **Costs:** a few events a week; spreads 10-20 bp (one cent at $5 is 20 bp); borrow uncertain.
- **Predictions:** −30-60 bp on the pressure leg relative to placebos; bounce +50 bp. Doubt it if $6 and $4 look the same.
- **Closest known effect:** none specific.
- **Priority:** C — few events at the edge of the universe; a clean placebo.

#### FL99 · `late_market_move_stale_auction` — closing auctions can't fully absorb a market move that comes after the cut-off
- **Thesis:** After the cut-off no new market-on-close orders can enter, and the auction book was built at earlier prices. When the index moves sharply in the last ten minutes, stocks with a large share of their volume in the auction close at prices that under-react to the move; they catch up after hours and at the next open.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional · close to next open.
- **Instruments and universe:** L1000, sorted by trailing closing-auction share and beta.
- **Inputs and timing:** SPY `r(T_cut, 15:59)` (known 15:59); stock beta and trailing `close_auction_share` (previous sessions); `close_auction_price` and the stock's price at 15:59 for the after-hours variant.
- **Rule:** if `|SPY r(T_cut, 15:59)| > 0.4%`: at 16:05, for each stock compute the shortfall `u = beta × SPY move (T_cut → 16:00) − [close_auction_price / P(T_cut) − 1]`; place after-hours limit orders at the closing price in the direction of `u` for the top decile of `|u|` among high auction-share names; exit MOO. Bars-only variant: at 15:59 buy (sell) with marketable orders the high-beta, high-auction-share names in the direction of the SPY move and exit MOO.
- **Variants:** (a) after-hours limit entry (main, if the card's timing rule allows the closing print at 16:05); (b) 15:59 marketable entry; (c) threshold 0.3%, 0.4%, 0.6%; (d) NYSE against Nasdaq names (different auction rules); (e) before and after the 2019 cut-off change.
- **Costs:** 10-20 days a year; after-hours fills uncertain.
- **Predictions:** +5-15 bp to the next open in the direction of the late move, for high auction-share names over low. Doubt it if the auction price tracks the late move fully (likely for NYSE, where floor orders can still enter).
- **Closest known effect:** index-to-stock lead-lag at the close.
- **Priority:** C — speculative; rests on auction mechanics I can't verify from here.

---

## 1. Conditioners

Variables that may not predict returns alone but should change how well the rules above work. All are known at the stated time.

| Conditioner | How computed, when known | Should strengthen / weaken |
|---|---|---|
| **Calendar flags** | option expiry (monthly, quarterly, weekly), month and quarter end, Russell, MSCI days (`calendar.calendar`; not `sp_change`); known years ahead | close-dislocation rules (FL9-FL13, FL44) stronger; momentum-into-close rules (FL1, FL4) stronger on quarterly expiries; pinning (FL76) only on expiries |
| **Days to the next expiry** | from the calendar | gamma effects (FL5, FL79) grow as expiry nears |
| **Gamma-regime proxy** | VIX against its 1-year median, SPY distance from its 20-day high, VIX9D/VIX (previous close) | short gamma: FL1, FL4, FL6 stronger; long gamma: reversal and liquidity-provision rules (FL79, FL85, FL76) stronger |
| **VIX level and its 5-day change** | previous close | all liquidity-provision and reversal rules pay more when VIX is high (FL11, FL12, FL32, FL85); overnight drift (FL20) larger |
| **Day's market move by the decision time** | SPY return and volume so far against normal | leveraged-ETF and hedging flows scale with it (FL1-FL3); limit-order rules (FL12, FL28) should widen offsets |
| **Leveraged-ETF demand proxy** | Σ leveraged-ETF trailing dollar volume × L(L−1) × the index's day return, over last-half-hour index volume | FL1-FL3 |
| **Closing-auction share (trailing)** | `close_auction_share` 60-session median per stock (previous session); the market's average has risen over 2012-2023 | FL10-FL13, FL99 stronger for high-share names; continuous-session rules after 15:30 weaker as liquidity moves to the auction |
| **Passive ownership** | 13F share held by the three largest index managers (lagged); N-PORT from 2019 | index-flow rules (FL45, FL46, FL92), close reversals |
| **Estimated index membership** | `sp500_members_pit`; Russell proxy | FL33, FL92; any close rule on index-event days |
| **Listing exchange** | `listing_exchange` | cut-off and publication times (FL9), auction mechanics (FL12, FL30, FL99) |
| **Retail share of volume** | `retail_volume_share` (previous session) and `_1530` (same day) | FL18, FL26, FL27, FL74 stronger; FL90 better (uninformed flow); attention-driven opens |
| **Off-exchange share** | `trf_volume_share_1530` against own history | FL75; a high share means lit-market signals (tick-rule flow) are less complete |
| **News state** | count of Benzinga articles and filings for the stock since the previous close and in the last 1-2 hours (by `published` / `accepted`) | every pressure-reversal rule should work without news and fail or flip with news; this is the single most important filter in the file |
| **Earnings proximity** | earnings date within ±1 session | switch off overnight rules (FL11, FL23, FL32) for names reporting that night |
| **Buyback blackout window** | from two weeks before quarter end to two sessions after the earnings release | FL62, FL63; also market-wide: the share of market cap in blackout weakens dip support for SPY |
| **Short interest and short-volume ratio** | short interest by `known` (2018+); short-volume ratio z (previous session) | FL19, FL35, FL66, FL67, FL71 |
| **Rule 201 state** | trigger flag from minute lows today or yesterday | shorts restricted: avoid short entries by marketable order (they would not be allowed at the bid); FL18's short leg |
| **Relative tick size** | $0.01 / price | FL90; reversal rules have more bid-ask bounce in large-tick names: check that edges are not bounce |
| **Time of day** | the clock | liquidity provision best at midday (FL85); spreads lowest after 15:30 |
| **Day of week, pre-holiday, early close** | calendar | FL17, FL35, FL86, FL94; thin sessions pay liquidity providers more |
| **Turn of month and dividend-payment intensity** | calendar; aggregate dividends paid that day | FL53, FL60; long-biased overnight rules |
| **Macro and FOMC days** | release calendar (scheduled times) | FL4 stronger on release days; FL87; pinning and reversal rules weaker |
| **Quarter-end balance-sheet dates** | last 2 sessions of each quarter | dealers provide less liquidity: closing dislocations larger (FL12, FL21) |
| **Stock's own overnight-versus-intraday history** | Σ `r_on` − Σ `r_oc` over 21-63 sessions | marks which clientele dominates the stock: FL26, FL27 stronger in "overnight" names |
| **Volume so far against the usual curve** | cumulative volume to the decision time / same-window 20-day median | separates pressure (high volume: reverses later) from noise; flips the sign in FL29, FL82 |

## 2. Execution ideas

1. **Trade in the auctions whenever the signal allows.** About 1.2 bp a side against 1.5-5 bp for crossing a spread. Most A and B theses here are built as auction-to-auction (MOC in, MOO out) or one auction plus one crossing.
2. **Decide at `T_cut − 2 min`, per exchange and date.** The MOC cut-off moved (NYSE 15:45 → 15:50 in 2019; Nasdaq 15:50 → 15:55); a rule that decides at 15:30 for everything wastes 15-25 minutes of information.
3. **Limit-on-close and limit-on-open as free options.** A priced auction order only trades at our price or better; FL12 and FL28 are built on it. Fills are known exactly from the auction print.
4. **Net across signals before sending.** Many close rules (FL1, FL4, FL6, FL7, FL11, FL14, FL17, FL32) fire at the same minutes in the same names with different signs. Net the target positions and trade the difference once.
5. **Flip books without trading twice.** FL23-FL25 hold opposite books by night and by day; one auction order moves from one to the other.
6. **Short VWAP over 1-3 minutes for entries after a trigger**, never a single marketable order in the trigger minute; for sparse event rules, test entry delays of 1, 3 and 5 minutes, since the first minute after a trigger is the most expensive.
7. **Avoid 09:30-09:45 for spread-crossing entries** (4.5 bp effective half-spread in the first half hour, and LULD bands are doubled). Enter in the opening auction or wait.
8. **Passive entry for reversal rules.** A reversal rule buys what is falling: a limit order at the last price is filled by the same flow it is fading. Judge fills from later trades at or through the limit, and report the cost of missed trades.
9. **Hedge with the ETF in the same auction** (MOC SPY or the sector ETF against a stock book) so the hedge leg costs an auction fee, not a spread.
10. **Rule 201 awareness.** A marketable short is not allowed at the bid in a triggered stock; model shorts there as fills at the ask (passive) or skip.
11. **Early closes.** Shift every time by three hours and expect thinner auctions; test them separately before including.
12. **Exit rules by condition.** For event rules (FL66, FL68, FL83) test "exit when signed flow flips" and "exit when the move stalls for 10 minutes" against fixed times; flow-based exits should cut the losers that are news.

## 3. Data we lack

| Missing data | What it would enable | Where to get it |
|---|---|---|
| **Closing and opening auction imbalance feeds** (NYSE and Nasdaq order-imbalance messages) | direct versions of FL9-FL12: imbalance size and side from the first publication; the standard professional close trade | exchange historical data products (NYSE Integrated or Imbalances feed, Nasdaq TotalView NOII); expensive, but the single most valuable addition for this lens |
| **Options: open interest by strike, volume, implied volatility** | true gamma exposure for FL5, FL76-FL79; the pinning strike; dividend and expiry flows | OPRA end-of-day summaries (several vendors), 2012-2023 |
| **Index futures (ES, NQ, RTY) intraday** | overnight session for FL20, FL87; cleaner hedging-flow tests; futures roll effects | CME data or a vendor |
| **ETF shares outstanding and assets, daily** | exact leveraged-ETF rebalance demand (FL1-FL3), creations and redemptions (FL50), equal-weight fund size (FL46) | fund sponsors' files, or vendor data; the daily bars already give prices and volume for all ETFs, but not assets |
| **ETF and index constituents with weights, point in time** | true baskets for FL2, FL46, FL50, FL51, FL92; S&P 400/600, Nasdaq-100, MSCI changes with announcement and effective dates (FL48, FL95, FL96) | index providers' press releases (S&P publishes them), fund holdings files, N-PORT before 2019 is absent |
| **Halt and LULD pause messages** | exact triggers for FL68-FL69 | Nasdaq and NYSE trade-halt history (public web pages; SIP administrative messages) |
| **Rule 201 and threshold-list timestamps intraday** | exact trigger times for FL66-FL67 | exchange short-sale circuit-breaker lists (public daily files with trigger times) |
| **Intraday short-sale volume** | who is selling in FL18, FL19, FL66, FL71 | exchange short-sale files (Cboe and Nasdaq publish trade-level short sale data, some free with a lag) |
| **Tick Size Pilot lists (2016-2018)** | a natural experiment for FL90 and for all liquidity-provision rules | FINRA's public pilot lists |
| **Company-run DRIP lists and reinvestment timing** | sharper FL59 | transfer agents' plan lists |
| **Buyback execution data** | FL62-FL63 (monthly repurchase tables are in 10-Q/10-K text; daily data only exists from 2023 rule changes, which were vacated) | parse Item 2 / Part II Item 2 tables with a language model |
| **USO and other commodity funds' roll calendars** | FL89 | fund prospectuses and websites |
| **Real-time wires** | cleaner no-news filters for every pressure rule (Benzinga can lag the wire) | already listed in the data card |
| **Depth of book** | queue position for FL90, resting interest at round numbers (FL80) | exchange depth feeds |

## 4. Open questions

1. **When is the closing-auction print usable?** The trade features mark whole-session fields as known the next session, but `close_auction_price` is public within seconds of 16:00. FL13, FL91 and FL99 have after-hours variants that need it at about 16:05. Is that allowed if the rule only uses the auction print (not the other whole-session fields)?
2. **Tick-trade feature coverage.** The intraday round-3 card says the tick features cover all 2,000 names from 2005; `cards/intraday.md` (16 December) says ranks 1,001-2,000 were only done for early 2023 and the download was running. Many theses here (auction fields, same-day flow, retail fields) need them for S1000, where the flows are largest relative to liquidity. Which is current?
3. **Imbalance publication and cut-off times.** The card gives cut-offs ("Nasdaq 15:50-15:55") but not the times the exchanges begin publishing imbalances, which is what FL9 and FL10 key on, nor the date of Nasdaq's change. `calendar.moc_cutoff` should be confirmed to carry both by exchange and date, including NYSE Arca and NYSE American.
4. **Auction orders after the cut-off.** Can we assume access to closing-offset or imbalance-only orders (which may enter after the cut-off, only against the imbalance)? If yes, FL10 can enter in the auction itself, which is a much better trade.
5. **Spreads for ranks 1,001-2,000, for ETFs, and outside regular hours** are not measured. Several theses live there (FL2, FL50, FL41, FL91, FL96). A quote sample for those would settle whether they are tradeable.
6. **Opening-auction fields.** How reliable is `open_auction_time` as the time of the primary exchange's opening print (FL30), and does `open_auction_price` come from the primary listing exchange's auction for NYSE names in all years (2016 has a 4% fallback)?
7. **S&P 500 announcement minute.** `announced` is a date. FL41 needs the minute: is the S&P press release reliably in Benzinga within minutes?
8. **Index membership precision.** FL33, FL45 and FL92 compare members with non-members. The estimate fills unknown members by market cap; for mid-sized names the error may be large. Would a one-off purchase or scrape of historical constituents be acceptable?
9. **Leveraged-ETF size.** Daily bars exist for all ETFs but not assets. Is trailing dollar volume an acceptable proxy for assets in FL1-FL3, or can shares outstanding be obtained?
10. **Repurchase amounts.** Are quarterly repurchases (cash-flow statement line) in the fundamentals table point in time? FL62-FL63 and the blackout conditioner need them.
11. **Dividend declaration dates** are missing before mid-2012 for most rows; FL59-FL61 treat 2012 as partly unusable. Pay dates: are they present for all rows from 2012?
12. **Fill assumptions for limit and auction orders** should be fixed once for the whole round (FL12, FL28, FL80, FL85, FL90, FL91): equality with the limit counts as unfilled; fill size capped at a share of the printed volume; auction orders assumed not to move the auction price at $1M of capital (true for L1000, doubtful for the smallest names on ordinary days).
13. **Per-minute and per-second trade features.** FL8, FL15, FL72, FL73, FL83 and FL84 each define a build. They share one pass over the trade files: per stock and minute, signed volume by size class (odd lot, round lot, block), retail and off-exchange volume, and the share of volume in seconds 0-1 and 30-31. One job would serve all of them.
14. **Borrow.** Short legs in FL18, FL26, FL65, FL71 and FL98 fall on hard-to-borrow names. Without lending data, should such legs be reported both with a flat borrow assumption and long-only against a hedge?
