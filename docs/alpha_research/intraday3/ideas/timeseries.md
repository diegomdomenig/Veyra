# Intraday round 3 · ideas · lens: single-instrument time series, liquidity provision and market timing (TS)

*Written 2026-12-20 by the `timeseries` ideation agent, from a clean slate. No prices or returns were analysed. Designed as if at the end of 2023; no source published in 2024 or later was used.*

**106 theses** (TS1-TS106): 20 priority A, 59 priority B, 27 priority C.

**By type**

| type | count |
|---|---|
| reversal | 31 |
| momentum | 27 |
| flow | 18 |
| other (regime selection, clientele persistence, reference prices) | 12 |
| liquidity provision | 10 |
| calendar | 7 |
| lead-lag | 1 |
| event | 0 (left to the events lens; news is used here only as a filter) |
| relative value | 0 (left to the lead-lag lens) |

**By main holding horizon**

| horizon | count |
|---|---|
| minutes (under 30 minutes) | 13 |
| hours (30 minutes to a few hours, inside the session) | 47 |
| to the close | 26 |
| overnight (close to the next open or morning) | 11 |
| days | 9 |

102 theses are time-series rules on one instrument; 4 are cross-sectional sorts (TS94, TS95, TS98, TS99) that belong here because they split returns into night and day or are built from a stock's own intraday path. 25 are on the ETFs (Part 1), the rest on single stocks.

**How the file is organised**

| part | theses | content |
|---|---|---|
| 1 | TS1-TS25 | timing the index and sector ETFs |
| 2 | TS26-TS40 | single stocks at and after the open |
| 3 | TS41-TS66 | inside the session: what continues and what reverts |
| 4 | TS67-TS84 | order flow and trade mix (most need one new trade-feature build) |
| 5 | TS85-TS99 | the close, the night and the next morning |
| 6 | TS100-TS106 | passive strategies and long shots |

**Deliberate opposites.** Several theses make opposite predictions on overlapping events, separated by one stated variable. The pairs are worth reading together, because the variable that separates them is the finding:

| pair | separating variable |
|---|---|
| TS26 (gap fade) and TS28 (gap drift) | opening-auction volume |
| TS44 (thin move reverts) and TS45 (volume burst continues) | trades and volume in the move |
| TS43's two arms | smoothness of the morning path |
| TS49 (breakout) and TS50 (failed breakout) | volume on the break |
| TS85 (close momentum) and TS86 (day-trader unwind) | retail share of the day's volume |
| TS90 (winners fade overnight) and TS91 (strong close continues) | volume and close location |
| TS6/TS9 (stress trends) and TS11 (stress reverts) | horizon: hours against 30 minutes |
| TS67 (join the flow) and TS68 (price beats flow) | whether the price has responded to the flow |

## Conventions used in every rule

These definitions keep the rules short and exact. All times are New York time. On early closes, shift every afternoon time by three hours (15:30 becomes 12:30, the close is 13:00).

- **Decision at time T** means the signal uses only minute bars with `ts` ≤ T − 1 minute (complete at T), and events public before T (Benzinga `published` < T; EDGAR `accepted` + 1 minute < T).
- **V3(T):** entry or exit at the volume-weighted price of the minute bars T, T+1, T+2 (the owner's likely 1-3 minute VWAP). **MKT(T):** the VWAP of bar T plus the effective half-spread for that rank and time of day.
- **MOO / LOO:** market or limit order in the opening auction, decided at 09:25 with information before 09:25, filled at `open_auction_price`. A LOO buy fills only if the auction price is at or below the limit (sell: at or above).
- **MOC / LOC:** market or limit order in the closing auction, decided at 15:40 (bars up to 15:39) so that the NYSE cut-off of 15:45 before April 2019 is always met; filled at the official close (`close_auction_price`, or the daily close). A LOC buy fills only if the official close is at or below the limit.
- **σd:** standard deviation of the last 20 daily close-to-close returns, known the previous session. **σtod(a,b):** median absolute return of the same clock window [a,b] over the previous 20 sessions (a volatility unit that already contains the time-of-day pattern). Thresholds are in these units so that they mean the same thing in calm and stressed markets.
- **RVOL(a,b):** volume in the window divided by the median volume of the same window over the previous 20 sessions.
- **SVWAP(T):** the session's volume-weighted average price from 09:30 to T (bar VWAP where it exists, else volume-weighted (high+low+close)/3).
- **Gap:** `open_auction_price` against the previous adjusted close (splits and dividends handled with the daily factors). Before the open, the indicative gap is the last pre-market trade before 09:25 against the previous close.
- **No-news:** no Benzinga article or analyst action carrying the ticker published from the previous 16:00 to T, no 8-K accepted in that window, and no earnings release since the previous close or scheduled for today. Benzinga lags the wires, so "no news" is "no news we can see"; every no-news rule should also be tested with a 15-minute waiting period.
- **β-SPY hedge:** short (or long) β × notional of SPY over exactly the same interval, β from the daily library (known the previous session).
- **L100 / L300 / L1000:** the liquidity ranks 1-100, 1-300, 1-1,000 by 21-day dollar volume. **S2000:** ranks 1,001-2,000.
- **Horizon labels** in the type line: `minutes` (under 30 minutes), `hours` (30 minutes to a few hours inside the session), `to close`, `overnight` (close to next open or next morning), `days`.
- **Costs** quoted are the round trip: about 3-4 bp in L300 mid-session with marketable orders, about 6-8 bp before 10:00, about 2 bp with both legs in auctions, well under 1 bp of spread in SPY and QQQ (a one-cent spread), more for sector ETFs and for S2000 (unmeasured, assume 10-20 bp).

---

## Part 1 · Timing the index and sector ETFs

#### TS1 · `etf_first_half_hour_to_last` — the first half hour predicts the last
- **Thesis:** The return from the previous close to 10:00 predicts the return of 15:30-16:00 with the same sign. Investors who rebalance once a day, and traders who learnt the overnight news late, trade in the same direction near the close, when liquidity is best.
- **Origin:** Gao, Han, Li and Zhou (2018, JFE), *checked*. Extended here to all 33 ETFs, to auction exits, and to the split of the first half hour into gap and 09:30-10:00.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** SPY, QQQ, IWM, DIA, MDY, the sector ETFs, and TLT, HYG, GLD, USO, each on its own.
- **Inputs and timing:** previous adjusted close (previous session); minute bars to 09:59 (known 10:00); minute bars to 15:29 for the optional mid-day term.
- **Rule:** At 15:30 compute r1 = price(10:00)/previous close − 1. If |r1| > 0.25 σtod(prev close, 10:00), take the position sign(r1): enter V3(15:30), exit MOC. No hedge. Size by r1/σtod, capped at 2.
- **Variants:** (a) add the sign of the 15:00-15:30 return, trade only when both agree (expected strongest: Gao et al. report a higher R² with the twelfth half hour); (b) split r1 into gap and 09:30-10:00 and trade only when they agree; (c) only on days with RVOL(09:30,10:00) > 1.3 or VIX above its one-year median; (d) enter at 15:00 instead of 15:30; (e) exit at 15:55 V3 instead of the auction.
- **Costs:** one trade a day per ETF. SPY/QQQ/IWM need about 1.5 bp gross; sector ETFs 3-5 bp. Lever: exit in the closing auction; skip small signals.
- **Predictions:** positive, about 2-4 bp per trade unconditionally in SPY and 6-10 bp on high-volatility days; stronger on macro days, in down markets, for IWM and the volatile ETFs (XBI, GDX, XOP). Doubt it if the sign flips between 2012-2017 and 2018-2023, or if the whole effect sits in 2020.
- **Closest known effect:** market intraday momentum. Added: the gap-versus-first-half-hour split, auction exit, the full ETF panel.
- **Priority:** A — the best-documented intraday timing effect, at almost no cost in SPY.

#### TS2 · `etf_rest_of_day_to_last30` — the day so far predicts the last half hour
- **Thesis:** The return from the previous close to 15:30 predicts the last half hour, because dealers who are short gamma, and leveraged ETFs, must trade in the direction of the day's move before the close. The effect should grow with the size of the move and with the amount of short-gamma hedging.
- **Origin:** Baltussen, Da, Lammers and Martens (2021, JFE), *checked*. Added: a convex (threshold) form, proxies for gamma we can build without options data, and the unwinding leg (TS3).
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** SPY, QQQ, IWM and the sector ETFs with large leveraged products on them (XLF, XLE, SMH, XBI, GDX, XOP, KRE).
- **Inputs and timing:** previous close; bars to 15:29; VIX close of the previous session; option expiry calendar.
- **Rule:** At 15:30 compute rd = price(15:30)/previous close − 1 and z = rd/σd. If |z| > 1, position sign(z): enter V3(15:30), exit MOC. Size ∝ min(|z|, 3).
- **Variants:** (a) thresholds |z| > 0.5, 1, 1.5, 2 (expect the edge per trade to rise with the threshold: leveraged-ETF rebalancing is proportional to the move); (b) only when the previous VIX is above 20, as a short-gamma proxy; (c) exclude the 10:00 leg to separate this from TS1 (use 10:00-15:30 only); (d) weight down days more (put hedging is one-sided); (e) skip monthly expiry Fridays, when gamma is often long and pinning dominates.
- **Costs:** 60-90 trades a year per ETF at |z| > 1. SPY needs about 1.5 bp; sector ETFs 3-6 bp. Lever: MOC exit, high threshold.
- **Predictions:** positive, 5-10 bp at |z| > 1, 15 bp or more at |z| > 2; stronger on down days, at high VIX, in ETFs with large leveraged assets relative to volume. Doubt it if the edge does not rise with |z|.
- **Closest known effect:** the same paper. Added: convexity, gamma proxies, sector ETFs with leveraged products.
- **Priority:** A — a forced-trading story with a clear size prediction.

#### TS3 · `etf_close_pressure_overnight_reversal` — fade the late push overnight
- **Thesis:** If the last half hour is pushed by hedging and rebalancing flows rather than news, part of it should reverse once the flows stop: overnight and in the next morning.
- **Origin:** adapted from Baltussen et al. (2021), who report that the last-half-hour effect reverts over the following days (*checked*). The overnight split and the auction entry are new.
- **Type · shape · horizon:** reversal · time series · overnight
- **Instruments and universe:** as TS2.
- **Inputs and timing:** bars to 15:39; previous close.
- **Rule:** At 15:40, if |z| > 1.5 (z as in TS2, measured to 15:39) and the 15:30-15:39 return has the same sign as z and exceeds 0.5 σtod(15:30,15:40), take the opposite side MOC. Exit MOO next session.
- **Variants:** (a) exit at 10:00 V3 or at the next close; (b) require z < 0 only (buy panic closes; expected strongest because the overnight premium helps the long side); (c) enter after hours at 16:05-16:15 V3 in SPY and QQQ, using the realised 15:30-16:00 return as the signal (cleaner signal, thinner market); (d) skip days with an after-close macro or large earnings cluster.
- **Costs:** 30-50 trades a year per ETF; both legs at auctions, about 2 bp. Needs 3 bp gross.
- **Predictions:** positive 5-15 bp for the long side after down days; the short side after up days weak or zero. Doubt it if the overnight return has the same sign as the late push (then the push is information).
- **Closest known effect:** close-to-open reversal after end-of-day price pressure. Added: conditioning on the size of the day and of the late push.
- **Priority:** B — logical twin of TS2; the short side fights the overnight premium.

#### TS4 · `etf_overnight_after_intraday_selloff` — the night after a weak day
- **Thesis:** Most of the equity premium has been earned overnight, and more of it after days when intraday sellers pushed prices down: liquidity providers who absorbed the selling demand a higher overnight return, and buyers return at the next open.
- **Origin:** adapted from the overnight-return literature (Cooper, Cliff and Gulen 2008; Bondarenko and Muravyev 2023; Hendershott, Livdan and Rösch 2020), *from memory*. The conditional form is new.
- **Type · shape · horizon:** reversal · time series · overnight
- **Instruments and universe:** SPY, QQQ, IWM, the sector ETFs.
- **Inputs and timing:** open auction price, bars to 15:39, previous VIX.
- **Rule:** At 15:40 compute ri = price(15:39)/open − 1. If ri < −0.75 σtod(open,15:40), buy MOC, sell MOO next session. Size ∝ |ri|/σd, capped.
- **Variants:** (a) unconditional long overnight as the baseline; (b) condition on VIX above its 3-month median (expected strongest); (c) condition on the session's low being made after 15:00; (d) exit at 09:45 V3 or 10:30 instead of the open; (e) the mirror: after a strong intraday rally, stay flat overnight rather than short.
- **Costs:** 40-70 trades a year per ETF, 2 bp round trip at auctions. Needs 3 bp.
- **Predictions:** positive, 8-15 bp against an unconditional overnight mean of 2-4 bp. Stronger at high VIX and in QQQ and IWM. Doubt it if the conditional return is no higher than the unconditional one.
- **Closest known effect:** the overnight premium. Added: timing it by the intraday path.
- **Priority:** B — cheap to trade, but the overnight premium has varied by period.

#### TS5 · `etf_gap_fade_or_follow` — which opening gaps fill
- **Thesis:** Small overnight gaps in the index are mostly noise from thin overnight trading and tend to fill in the first hours; large gaps carry real news and tend to extend. The boundary moves with volatility.
- **Origin:** new as a volatility-scaled two-sided rule; gap filling is trader lore.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM, DIA, sector ETFs.
- **Inputs and timing:** gap at the open; σtod(prev close, open); pre-market volume before 09:25; macro calendar.
- **Rule:** g = gap/σtod(prev close, open). If 0.3 < |g| < 1: fade, enter V3(09:35) against the gap, exit when price reaches the previous close (gap filled) or at 12:00, whichever is first. If |g| > 2: follow, enter V3(09:35) with the gap, exit MOC.
- **Variants:** (a) fade entered MOO (cheaper, but includes the open's noise); (b) no fade on days with an 08:30 macro release (the gap is news); (c) fade only when the gap is against the previous day's direction; (d) exit the fade at 10:30 fixed; (e) boundaries 0.5/1.5.
- **Costs:** up to one trade a day; SPY needs about 2 bp in the first minutes. Lever: skip 09:30-09:35.
- **Predictions:** fade: +3-6 bp; follow: +5-15 bp with a wide spread of outcomes. Stronger fade at low VIX. Doubt it if the fill probability does not fall with |g|.
- **Closest known effect:** the negative overnight-intraday correlation of index returns. Added: scaling and the news-day split.
- **Priority:** B — simple, liquid, but well known to day traders.

#### TS6 · `etf_vol_scaled_intraday_trend` — follow abnormal moves from the open
- **Thesis:** When an ETF has moved further from its open than is normal for that time of day, the move reflects a real imbalance (hedging, redemptions, a macro repricing) that keeps going until the close. Small moves are noise and are ignored.
- **Origin:** adapted from the intraday time-series momentum literature (Gao et al. 2018; Elaut, Frömmel and Lampaert 2018), *from memory* for the latter. The time-of-day band is my own construction.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** SPY, QQQ, IWM; then sector ETFs, TLT, GLD.
- **Inputs and timing:** open; bars to T; for each minute m, band(m) = mean over the last 14 sessions of |price(m)/open − 1|.
- **Rule:** Check every 30 minutes from 10:00 to 15:30. If price > open × (1 + k × band) go long, if price < open × (1 − k × band) go short, k = 1. Entry V3. Exit when price crosses back over SVWAP (trailing stop), or MOC. At most two entries a day. Size inversely to σd.
- **Variants:** (a) k = 0.75, 1, 1.5; (b) anchor the band on the higher of open and previous close for longs (and the lower for shorts), so that a gap does not count as a move; (c) checks every 5 minutes; (d) time exit only (MOC); (e) only when the previous VIX is above 15.
- **Costs:** about 0.5-1 trade a day; SPY needs 1.5-2 bp, QQQ 2 bp. Lever: half-hour checks, few entries.
- **Predictions:** positive, 5-10 bp per trade, with a positively skewed distribution (many small losses, a few trend days). Stronger at high volatility. Doubt it if profits come only from the last half hour (then it is TS2).
- **Closest known effect:** intraday time-series momentum. Added: time-of-day-specific noise band and a VWAP stop.
- **Priority:** A — convex pay-off that should pay most on stress days, when other rules struggle.

#### TS7 · `etf_opening_range_breakout` — the first minutes set the day's direction
- **Thesis:** The first 5-15 minutes absorb the overnight order backlog. The side that wins that auction-like period often keeps control, and stops placed at the range's edge accelerate the break.
- **Origin:** Crabel (1990), *from memory*; Zarattini and Aziz (2023, SSRN), *checked*.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** QQQ, SPY, IWM, and the volatile ETFs (SMH, XBI, XOP, GDX, KRE).
- **Inputs and timing:** bars 09:30-09:34 (known 09:35); 14-day average true range from daily bars.
- **Rule:** At 09:35, if close(09:34) > open(09:30) go long, if below go short: enter MKT(09:35). Stop at the low (high) of the first 5 minutes; target 10 × the stop distance; else exit MOC.
- **Variants:** (a) 15- and 30-minute ranges with a breakout entry (stop order at the range high or low) instead of the candle's direction (expected more robust); (b) trade only if the first range is between 0.2 and 0.6 of the average true range; (c) stop at 10% of the average true range; (d) no target, MOC exit only.
- **Costs:** one trade a day. Stops execute as market orders in fast markets: assume 1-2 bp of slippage on each stop in QQQ. Needs about 3 bp gross per trade.
- **Predictions:** positive but modest, 3-8 bp per trade with a win rate under 40%. Stronger at high VIX and on gap days. Doubt it if results depend on the zero-slippage stop.
- **Closest known effect:** opening range breakout. Added: realistic stop slippage, range-size filter, more ETFs.
- **Priority:** B — popular, so judge it on realistic fills.

#### TS8 · `etf_lunch_drift_fade` — midday moves on thin volume revert
- **Thesis:** Between 12:00 and 13:30 volume is lowest and a modest flow moves the price. Moves made then, without a volume increase, are more likely pressure than information and revert as volume returns.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs.
- **Inputs and timing:** bars 12:00-13:29; RVOL(12:00,13:30).
- **Rule:** At 13:30, r = price(13:30)/price(12:00) − 1. If |r| > 1.5 σtod(12:00,13:30) and RVOL(12:00,13:30) < 1.1 and no scheduled release fell in the window, take −sign(r): enter V3(13:30), exit V3(15:00).
- **Variants:** (a) exit at 14:30 or MOC; (b) windows 11:30-13:00; (c) require the morning trend to be opposite to the lunch move (the lunch move is a pullback: expected strongest, though then it is partly trend continuation); (d) threshold 1 and 2.
- **Costs:** 30-50 trades a year per ETF; SPY 1 bp, sector ETFs 3-4 bp.
- **Predictions:** positive 2-5 bp; stronger at low VIX. Doubt it if the lunch move continues on high-volume lunch days and on low-volume days alike.
- **Closest known effect:** none published that I know. 
- **Priority:** C — a small effect, plausibly real only in calm regimes.

#### TS9 · `etf_morning_vol_shock_afternoon` — a violent, falling morning keeps falling
- **Thesis:** Realised volatility far above normal in the first hour, together with a negative return, triggers risk limits, volatility-targeting funds and margin calls that sell through the afternoon. A violent morning with a positive return has no such forced seller.
- **Origin:** new; related to volatility-managed portfolios (Moreira and Muir 2017), *from memory*.
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM; sector ETFs as a check.
- **Inputs and timing:** 1-minute returns 09:30-10:29; the same statistic over 20 sessions.
- **Rule:** At 10:30, RV1 = sum of squared 1-minute returns 09:30-10:29, ratio = RV1/median(RV1 over 20 sessions). If ratio > 2.5 and return(open to 10:30) < −0.5 σtod: short V3(10:30), cover V3(15:00). If ratio > 2.5 and the return is positive: no trade (test as a control).
- **Variants:** (a) exit MOC (adds TS2); (b) ratio thresholds 2 and 4; (c) measure the return from the previous close; (d) cover at 14:00 to avoid late squeezes.
- **Costs:** 15-30 trades a year; negligible in SPY.
- **Predictions:** negative afternoon return of 10-20 bp after violent down mornings, with fat tails both ways. Doubt it if the long control performs the same (then it is plain momentum) or if returns bounce (liquidity provision wins).
- **Closest known effect:** volatility feedback. Added: intraday form with an asymmetric prediction.
- **Priority:** B — few trades, but these are the days that matter most to a portfolio.

#### TS10 · `etf_recovery_day_trend` — a reclaimed morning sell-off trends up
- **Thesis:** When the index sells off after the open, makes its low before 11:00, and then climbs back above its session VWAP by early afternoon, the sellers are done and those who sold are underinvested. The recovery tends to continue into the close.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs.
- **Inputs and timing:** bars to 12:59; SVWAP.
- **Rule:** At 13:00, require: session low made before 11:00 and at least 1 σtod(open,11:00) below the open; price(13:00) > SVWAP(13:00); price above the open is not required. Long V3(13:00), exit MOC; stop if price falls 0.5 σtod below SVWAP.
- **Variants:** (a) mirror for failed morning rallies (expected weaker); (b) decision at 12:00 or 14:00; (c) require the low to be below the previous day's low (a failed breakdown on the daily chart: expected strongest); (d) no stop.
- **Costs:** 30-50 trades a year per ETF; small.
- **Predictions:** +5-10 bp; stronger after several down days (oversold). Doubt it if the plain rule "price above VWAP at 13:00" does as well (then the path adds nothing).
- **Closest known effect:** intraday momentum. Added: the path (low early, VWAP reclaimed).
- **Priority:** B — tests whether path shape adds to the return so far.

#### TS11 · `etf_stress_reversal` — liquidity provision pays when VIX is high
- **Thesis:** Short-horizon reversal is the return to providing liquidity, and it rises when market makers' capital is scarce. In stressed markets, 30-minute index moves overshoot and partly revert within the next 30-60 minutes; in calm markets they do not.
- **Origin:** adapted from Nagel (2012), "Evaporating liquidity", *from memory* (he used daily stock reversals; the intraday ETF form is new).
- **Type · shape · horizon:** liquidity provision · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM, HYG.
- **Inputs and timing:** previous VIX close and its 1-year percentile; 30-minute returns.
- **Rule:** Only if the previous VIX is above its 80th one-year percentile. At each half hour from 10:30 to 14:30: r = last 30-minute return; if |r| > 2 σtod of that half hour, take −sign(r): enter V3, exit V3 30 minutes later. No trade within 30 minutes after a scheduled release.
- **Variants:** (a) hold 60 minutes; (b) only fade down moves; (c) VIX percentile 60/90; (d) the same rule in calm markets as a control (expected zero or negative); (e) limit-order entry at the extreme of the last 5-minute bar.
- **Costs:** 50-100 trades a year, in stress periods only; SPY 1-2 bp (spreads widen in stress).
- **Predictions:** +5-15 bp per trade in stress, zero in calm. Doubt it if it conflicts with TS9 on the same days (it will sometimes: the owner should see both).
- **Closest known effect:** reversal as liquidity provision. Added: intraday horizon on the index.
- **Priority:** B — opposite bet to TS6/TS9 at a shorter horizon; the pair tells us the horizon at which stress moves flip from reverting to trending.

#### TS12 · `etf_minute_dislocation_fade` — fade one-minute air pockets
- **Thesis:** A one-minute move in a liquid ETF many times larger than normal, with no scheduled release, is usually a large order hitting a thin book. Arbitrageurs restore the price within minutes.
- **Origin:** new.
- **Type · shape · horizon:** liquidity provision · time series · minutes
- **Instruments and universe:** all 33 ETFs; expect most events in the less liquid ones (XHB, XRT, OIH, KBE, ITB, MDY).
- **Inputs and timing:** 1-minute bars; σ1 = median absolute 1-minute return over the last 20 sessions for that half hour; macro calendar.
- **Rule:** If |1-minute return| > 6 σ1, not within 10 minutes after a scheduled release, and SPY's same-minute move explains less than half of it (β-adjusted): take the other side MKT at the next minute, exit V3 after 10 minutes. For SPY itself, drop the SPY condition and require that QQQ and IWM did not move as much.
- **Variants:** (a) thresholds 4 and 8; (b) exit after 5 or 30 minutes; (c) resting limit orders instead (see TS25); (d) require the bar's trade count to be low relative to its volume (one big print).
- **Costs:** a few trades a week across the panel; 3-6 bp in the less liquid ETFs.
- **Predictions:** +10-30 bp per trade with a retracement of a third to a half of the move. Doubt it if most events are bad prints that we could not have traded against (check the next trades' prices).
- **Closest known effect:** price pressure and its reversal. Added: ETF residual against SPY.
- **Priority:** B — rare but large; data-quality checks matter.

#### TS13 · `etf_time_of_day_periodicity` — yesterday's same half hour
- **Thesis:** Flows that repeat at the same time each day (systematic rebalancing, funds that trade at fixed times) make an ETF's return in a given half hour predict its return in the same half hour on the following days.
- **Origin:** adapted from Heston, Korajczyk and Sadka (2010, JF), *checked*; they studied the cross-section of stocks, the ETF time-series form is new.
- **Type · shape · horizon:** calendar · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs, TLT, GLD.
- **Inputs and timing:** half-hour returns of the previous 1-20 sessions.
- **Rule:** For each half hour h, signal = mean of the same half hour's return over the previous 5 sessions, in σtod units. If |signal| > 0.5, hold sign(signal) over half hour h: V3 at its start and end. For the first and last half hours use MOO entry and MOC exit.
- **Variants:** (a) only the first and last half hours (expected strongest and cheapest); (b) lookback 1, 5, 20 days; (c) subtract SPY's same signal for sector ETFs.
- **Costs:** up to several trades a day; needs 1.5 bp in SPY, 4 bp in sector ETFs. Lever: auctions for the end intervals.
- **Predictions:** +1-2 bp per half hour; too small outside SPY/QQQ unless concentrated at the open and close. Doubt it if absent at lag 1 but present at odd lags.
- **Closest known effect:** intraday periodicity. Added: time-series ETF form.
- **Priority:** C — small effect, but nearly free to test.

#### TS14 · `etf_premarket_move_and_open` — how the pre-market move resolves
- **Thesis:** SPY and QQQ trade from 04:00. The part of the overnight move made in the last pre-market hour on rising volume reflects US participants and tends to continue through the first half hour; a move made overnight in thin trade that stalls before the open tends to be faded.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · minutes
- **Instruments and universe:** SPY, QQQ, IWM (pre-market bars are dense only in these).
- **Inputs and timing:** pre-market minute bars 04:00-09:24; previous close.
- **Rule:** At 09:25: a = return previous close to 08:30 (overnight part), b = return 08:30 to 09:25 (US pre-market part). If sign(a) = sign(b) and |b| > 0.3 σtod(prev close, open): go with them, MOO, exit V3(10:00). If sign(b) ≠ sign(a) and |b| > 0.3 σ: go with b (the late reversal), same entry and exit.
- **Variants:** (a) exit 09:45 or 10:30; (b) require pre-market volume 08:30-09:25 above its 20-day median; (c) treat 08:30 macro days separately (b is then the news reaction: expected strongest, as an under-reaction to the release); (d) enter V3(09:31) instead of the auction.
- **Costs:** up to one trade a day; 1.5-2 bp in SPY at the open.
- **Predictions:** +2-5 bp; stronger on macro days. Doubt it if b predicts the first 30 minutes negatively (then pre-market moves overshoot, which is also tradable).
- **Closest known effect:** none specific.
- **Priority:** B — uses pre-market bars that few studies use.

#### TS15 · `commodity_bond_settlement_windows` — pressure into futures settlements
- **Thesis:** USO, GLD and TLT track futures with fixed settlement windows (crude oil 14:28-14:30, gold 13:25-13:30, Treasury futures 15:00). Funds that must trade at settlement push the price into the window, and the push reverts afterwards.
- **Origin:** new for these ETFs; settlement-window pressure is documented in commodity futures (*from memory*).
- **Type · shape · horizon:** calendar · time series · minutes
- **Instruments and universe:** USO (and XOP, OIH as followers), GLD (and GDX), TLT.
- **Inputs and timing:** minute bars around the window.
- **Rule:** For USO: r = return 14:00-14:25. If |r| > 1 σtod(14:00,14:25): continuation leg, enter V3(14:25) with sign(r), exit MKT(14:30); reversal leg, enter V3(14:31) against the 14:00-14:30 return, exit V3(15:00). Same design at 13:00-13:30 for GLD and 14:30-15:00 for TLT.
- **Variants:** (a) reversal leg only (expected strongest and cheaper); (b) on index-roll days of commodity funds (5th-9th business day) only; (c) also the 10:00 window for GLD (afternoon London fix).
- **Costs:** up to one trade a day each; USO and GLD 1-3 bp, TLT 1 bp.
- **Predictions:** +2-5 bp for the reversal leg; stronger on roll days and month ends for TLT. Doubt it if the pattern is no different from the same clock window in SPY.
- **Closest known effect:** settlement-price effects in futures. Added: the ETF as the instrument.
- **Priority:** C — speculative, but mechanical and cheap to test.

#### TS16 · `european_close_inflection` — the morning trend ends at 11:30
- **Thesis:** European markets close at 11:30 New York time. European investors who trade US stocks while their market is open stop then, so the morning's flow direction loses a source of pressure and the trend pauses or reverses.
- **Origin:** new (a desk folk rule).
- **Type · shape · horizon:** calendar · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM.
- **Inputs and timing:** bars 09:30-11:29. Account for the weeks when US and European daylight-saving dates differ (the European close is then 12:30).
- **Rule:** At 11:30, r = return(open to 11:30). If |r| > 1 σtod(open,11:30): take −sign(r), enter V3(11:30), exit V3(13:00).
- **Variants:** (a) exit at 12:30 or 14:00; (b) use only 10:30-11:30 as the signal; (c) the placebo: the same rule at 11:00 and 12:00 (the effect should peak at 11:30, and shift by an hour in the mismatch weeks: this is the decisive test).
- **Costs:** 60-90 trades a year; SPY 1 bp.
- **Predictions:** +2-4 bp. Doubt it if the placebo times do as well.
- **Closest known effect:** none published that I know.
- **Priority:** C — the daylight-saving mismatch gives an unusually clean test.

#### TS17 · `credit_etf_slow_momentum` — HYG and LQD digest news slowly
- **Thesis:** The bonds inside HYG and LQD trade rarely, and the ETF's own market makers price off stale bond quotes plus hedges. A morning move in HYG is therefore incomplete and continues through the day and into the next open.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** HYG, LQD; TLT as a control (Treasuries are liquid, so no effect is expected).
- **Inputs and timing:** bars to 10:59; previous close.
- **Rule:** At 11:00, r = price(11:00)/previous close − 1. If |r| > 1 σtod(prev close, 11:00): position sign(r), enter V3(11:00), exit MOC.
- **Variants:** (a) hold to the next open or next close (expected strongest for the overnight extension); (b) only negative moves (credit sells off slowly); (c) condition on SPY having moved the same way (HYG lagging equities belongs to the lead-lag lens; here it is a filter); (d) decision at 10:00.
- **Costs:** 60 trades a year each; HYG and LQD spread about 1 cent on $80-110: 1-1.5 bp round trip.
- **Predictions:** +3-6 bp intraday, similar again overnight. Doubt it if TLT shows the same pattern.
- **Closest known effect:** stale pricing in bond ETFs. Added: an intraday momentum rule.
- **Priority:** B — a structural reason for slow price discovery.

#### TS18 · `after_shock_day_morning` — the morning after a rout
- **Thesis:** After a large down day that closed near its low, margin calls and fund redemptions are met the next morning: selling continues in the first half hour, then stops, and the market bounces from about 10:00.
- **Origin:** new ("turnaround Tuesday" lore).
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs.
- **Inputs and timing:** previous day's return and close location (daily bars); bars to 09:59.
- **Rule:** Previous day's return < −1.5 σd and close in the lowest 20% of the day's range. At 10:00, if price(10:00) < open (selling continued): long V3(10:00), exit MOC. If price(10:00) > open: no trade.
- **Variants:** (a) enter regardless of the first half hour; (b) exit at 13:00; (c) hold to the next open; (d) require two down days in a row (expected strongest); (e) the mirror after melt-up days (expected nil).
- **Costs:** 10-25 trades a year per ETF; negligible.
- **Predictions:** +15-30 bp per trade with large dispersion. Doubt it if the mean comes from a handful of days in 2020.
- **Closest known effect:** daily index reversal after sell-offs. Added: the intraday entry time.
- **Priority:** B — few events, large pay-offs.

#### TS19 · `pre_fomc_drift_window` — the 24 hours before the FOMC
- **Thesis:** Equities drifted up in the 24 hours before scheduled FOMC announcements, as uncertainty was resolved or risk was avoided until the last moment. With intraday data the window can be cut exactly, and the overnight and intraday parts separated.
- **Origin:** Lucca and Moench (2015, JF), *from memory*. They note the drift is weaker in later samples, so this is a check with exact windows rather than a strong claim.
- **Type · shape · horizon:** calendar · time series · overnight
- **Instruments and universe:** SPY, QQQ, IWM; TLT as a contrast.
- **Inputs and timing:** FOMC calendar (scheduled dates known long in advance); announcement at 14:00 (earlier years 12:30 or 14:15: use the table's time).
- **Rule:** Enter V3(14:00) on the day before the announcement, exit V3 five minutes before the announcement time.
- **Variants:** (a) only the overnight part (MOC to MOO); (b) only the announcement morning (MOO to 13:55; expected strongest); (c) extend to CPI and payrolls: MOC the day before to 09:45 after (Savor and Wilson 2013 report announcement-day premia, *from memory*); (d) condition on VIX having risen over the prior 5 days.
- **Costs:** 8 trades a year; nil.
- **Predictions:** +10-25 bp per event in 2012-2015, possibly near zero later. Doubt it if the mean is one or two meetings.
- **Closest known effect:** pre-FOMC announcement drift.
- **Priority:** C — few events and a known decay; belongs mostly to the events lens.

#### TS20 · `smart_money_index` — first half hour against last hour
- **Thesis:** The first half hour is dominated by overnight retail orders and reactions to news, the last hour by institutions. A run of days with weak opens and strong closes means institutions are accumulating, and the index rises over the next days; the opposite pattern warns of distribution.
- **Origin:** the "Smart Money Index" of Don Hays, *from memory*; never tested rigorously that I know.
- **Type · shape · horizon:** other · time series · days
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs.
- **Inputs and timing:** for each past session d: a(d) = return 09:30-10:00, b(d) = return 15:00-16:00 (official close). Known after each close.
- **Rule:** S = sum over the last 10 sessions of (b − a), in σd units. At 15:40 (using the first 40 minutes of today's last hour as a proxy, or S through yesterday only): if S > +1 go long MOC, if S < −1 go short MOC; hold 5 sessions or until S changes sign, exit MOC.
- **Variants:** (a) lookback 5, 10, 20; (b) hold overnight only; (c) use the last half hour; (d) long side only.
- **Costs:** 10-20 round trips a year; nil.
- **Predictions:** weakly positive, 10-20 bp over 5 days. Doubt it if a − b (the reverse) works as well.
- **Closest known effect:** the tug of war between overnight and intraday clienteles (Lou, Polk and Skouras 2019).
- **Priority:** C — folk indicator; worth one clean test.

#### TS21 · `breadth_divergence_spy` — the index against its own members
- **Thesis:** SPY is carried by its largest stocks. When SPY makes a new session high while the share of stocks above their own session VWAP is falling, the move is narrow and fragile; when breadth leads and SPY lags, SPY catches up.
- **Origin:** new as an intraday rule built from a 2,000-stock panel; breadth divergence is a classic daily technical idea.
- **Type · shape · horizon:** lead-lag · time series · hours
- **Instruments and universe:** SPY (or QQQ, IWM with the matching subsets: L100 for QQQ-like, S2000 for IWM).
- **Inputs and timing:** 5-minute panel for L1000: B(t) = share of names with price above SVWAP; A(t) = share with a positive return since the open.
- **Rule:** Every 30 minutes from 11:00 to 14:30: if SPY is within 0.1 σd of its session high and B has fallen by more than 10 points from its value when SPY last made a session high at least 30 minutes earlier: short SPY V3, cover V3 after 90 minutes or MOC. Mirror at session lows with rising breadth.
- **Variants:** (a) equal-weight return of L1000 minus SPY over the last hour as the divergence measure; (b) exit MOC; (c) only the bullish divergence at lows (expected strongest: panics end with fewer names making new lows); (d) use aggregate signed order flow of the top 500 (needs the per-5-minute flow build) instead of breadth.
- **Costs:** 1-2 trades a week; 1 bp.
- **Predictions:** +3-8 bp per trade. Doubt it if divergences simply persist (narrow rallies keep going), which is plausible in mega-cap-led years.
- **Closest known effect:** breadth indicators. Added: intraday breadth from our own panel.
- **Priority:** B — uses the cross-section to time one instrument, which most intraday index studies cannot.

#### TS22 · `aggregate_flow_exhaustion_spy` — market-wide retail and signed flow extremes
- **Thesis:** When retail investors across hundreds of stocks sell heavily at the same time, or the market-wide tick-rule flow is at an extreme while the index has stopped moving, the pressure is close to exhausted and the index turns.
- **Origin:** new. Boehmer et al. (2021, *checked*) found aggregate retail flow does not predict the market at weekly horizons; this tests intraday extremes instead.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** SPY, IWM.
- **Inputs and timing:** needs the per-5-minute trade features (signed tick flow, retail buys and sells) for L1000, aggregated in dollars. A day-level version uses the existing `retail_oib_1530` and `ofi_tick_1530` at 15:30.
- **Rule:** Intraday version: every 30 minutes, Z = z-score (against the same clock window over 20 sessions) of aggregate retail net dollar flow over the last hour. If Z < −2 and SPY's last 15-minute return > −0.25 σtod: long SPY V3, exit after 2 hours or MOC. Day version: at 15:30 if aggregate `retail_oib_1530` Z < −2, long SPY V3(15:30) to MOC and to the next open.
- **Variants:** (a) mirror for retail buying extremes (expected weaker: retail buys dips routinely); (b) aggregate tick flow instead of retail; (c) hold overnight (expected strongest for the day version); (d) IWM with S2000 flows.
- **Costs:** 20-40 trades a year; nil.
- **Predictions:** +5-15 bp after selling extremes. Doubt it if the sub-penny retail measure is dominated by a few names or changes character after 2020.
- **Closest known effect:** retail capitulation as a contrarian sign.
- **Priority:** C — interesting, but the retail measure is noisy in aggregate.

#### TS23 · `autocorr_regime_switch` — let yesterday say whether to follow or fade
- **Thesis:** Whether intraday index moves trend or revert depends on who dominates: hedgers who chase (positive autocorrelation) or liquidity providers with ample capital (negative). The regime persists for days, so recent autocorrelation tells which rule to run today.
- **Origin:** new.
- **Type · shape · horizon:** other · time series · hours
- **Instruments and universe:** SPY, QQQ, IWM.
- **Inputs and timing:** 30-minute returns of the previous 5 sessions (12 intraday pairs a day).
- **Rule:** ρ = first-order autocorrelation of 30-minute returns within sessions over the last 5 sessions. At each half hour 10:30-15:00: if ρ > +0.1, position = sign(last 30-minute return); if ρ < −0.1, position = −sign; hold 30 minutes, V3 at both ends; trade only when |last return| > 1 σtod.
- **Variants:** (a) lookback 3, 10, 20 sessions; (b) 15-minute bars; (c) use the variance ratio (30-minute against 5-minute variance) instead of ρ; (d) regime from the previous VIX change instead.
- **Costs:** 1-3 trades a day; needs 1.5 bp in SPY.
- **Predictions:** +1-3 bp per trade if regimes persist. Doubt it if ρ has no day-to-day persistence (check that first; it needs no returns forecast).
- **Closest known effect:** none specific.
- **Priority:** C — adaptive, but estimated on few observations.

#### TS24 · `trend_day_classifier` — predict the kind of day, then pick the rule
- **Thesis:** Days are either trend days (the close near one extreme, far from the open) or range days. The type is partly predictable before 10:00 from the gap, pre-market volume, yesterday's compression, the macro calendar and the first half hour. Breakout rules should run only on likely trend days and fade rules only on likely range days.
- **Origin:** new; trend and range days are from Crabel (1990) and market-profile practice.
- **Type · shape · horizon:** other · time series · to close
- **Instruments and universe:** SPY, QQQ, IWM; later single stocks in L300.
- **Inputs and timing:** known by 10:00: |gap|/σd, pre-market volume ratio, yesterday's range/average true range, an inside-day flag, macro-day flag, previous VIX and its change, first-30-minute range/average true range, RVOL(09:30,10:00), whether the first half hour closed in its top or bottom fifth.
- **Rule:** A score P = number of trend conditions met among: |gap| > 0.75 σd; yesterday's range < 0.7 × average true range; macro release at 08:30 or 10:00; RVOL(09:30,10:00) > 1.3; first half hour closed in its extreme fifth. If P ≥ 3: run TS6 from 10:00 with k = 0.5. If P ≤ 1: run a fade of moves beyond 1.5 σtod from SVWAP back to SVWAP (TS47's rule on the ETF). Later the hand-built score is replaced by a model fitted on trend-day labels (the label, |close − open|/(high − low) > 0.6, is not a return forecast).
- **Variants:** (a) P thresholds; (b) the score without first-half-hour inputs, decided at 09:25, to allow MOO entries; (c) only the trend arm; (d) only the range arm.
- **Costs:** about one trade a day; small.
- **Predictions:** the trend arm earns 8-15 bp on P ≥ 3 days and loses on P ≤ 1 days; the fade arm the reverse. Doubt it if both arms earn the same in both groups (the score does not separate).
- **Closest known effect:** none published.
- **Priority:** B — the output is most valuable as a conditioner for every other rule.

#### TS25 · `deep_resting_bids` — stand ready far below the market
- **Thesis:** A few times a year a liquid ETF or stock prints far from fair value for seconds or minutes (a large stop cascade, a stressed open, a single-name air pocket). A resting limit order deep below the market buys from forced sellers and sells back within minutes.
- **Origin:** new; related to stub quotes and the events of May 2010 and August 2015.
- **Type · shape · horizon:** liquidity provision · time series · minutes
- **Instruments and universe:** the 33 ETFs and L300 stocks without news.
- **Inputs and timing:** previous 5-minute VWAP; σtod; minute lows.
- **Rule:** From 09:35 to 15:50 keep a buy limit at L = (VWAP of the previous 5 minutes) × (1 − max(1.5%, 8 σ5)), σ5 = median absolute 5-minute return for that half hour; refresh each minute. Cancel for 60 minutes after any news on the name and when SPY has fallen more than 1 σd in 30 minutes (for stocks). Fill is assumed only if a later minute's low is below L by at least one tick and the bar is not later corrected. Exit at V3 five minutes after the fill, or at the next minute if price is back above the pre-drop VWAP.
- **Variants:** (a) depth 1%, 2%, 3%; (b) ETFs only (expected cleanest: arbitrage restores them); (c) sell-side mirror; (d) keep for 30 minutes.
- **Costs:** a handful of fills a year per name; cost is irrelevant against a 100+ bp dislocation, but **erroneous prints are busted** by the exchanges (trades more than a few percent away can be cancelled). The fill rule must use corrected-trade flags from the tick files.
- **Predictions:** +50-150 bp per fill on ETFs; on stocks a mix of large wins and news-driven losses. Doubt it if most fills come in the first seconds of real news that Benzinga timestamps later.
- **Closest known effect:** flash-crash liquidity provision.
- **Priority:** B — rare and hard to model honestly, but the pay-off per fill is the largest in this file.

---

## Part 2 · Single stocks at and after the open

#### TS26 · `no_news_gap_fade` — gaps without news fill
- **Thesis:** A stock that opens far from its previous close with no news has been moved by thin pre-market trading and by overnight retail orders executed at the open. Market makers set the opening price to be paid for absorbing them, and the price drifts back during the first hours.
- **Origin:** new in this form; related to Berkman, Koch, Tuttle and Zhang (2012), *from memory*.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000 single stocks; S2000 as a variant (larger gaps, larger costs).
- **Inputs and timing:** gap at the open (first minute); `open_auction_volume` and pre-market volume (known at the open); the no-news flag to 09:35; SPY's and the sector ETF's gap.
- **Rule:** Residual gap g = gap − β × SPY gap, in units of the stock's σtod(prev close, open) (overnight volatility). At 09:35, if |g| > 2, no-news, and open-auction volume is below 1.5 × its 20-day median: take −sign(g), enter V3(09:35), exit when half of the gap is retraced or at V3(11:00). β-SPY hedge.
- **Variants:** (a) exit at 10:00, 12:00 or MOC; (b) threshold 1.5, 3; (c) fade only gaps up (retail buys at the open; expected strongest but needs borrow); (d) subtract the sector ETF's gap as well; (e) require tiny pre-market volume (under 0.2% of average daily volume).
- **Costs:** 5-20 trades a day across L1000; 8-10 bp round trip at 09:35 in L1000. Lever: use TS27's auction entry; exit with a limit at the target.
- **Predictions:** +10-25 bp per trade gross; stronger in smaller names, at low auction volume, for up-gaps in retail-heavy names. Doubt it if the edge vanishes when entry moves from the open to 09:35 (then it is only the auction that pays: use TS27).
- **Closest known effect:** overnight return reversal intraday. Added: the news filter, auction-volume filter and market residual.
- **Priority:** A — clear story about who is on the other side, many events.

#### TS27 · `limit_on_open_gap_provision` — provide liquidity in the opening auction
- **Thesis:** Instead of chasing a gap after the open, rest limit-on-open orders away from the previous close in stocks without news. They fill only when the auction clears at an extreme price, which is exactly when overnight order imbalances need a counterparty, and the fill costs no spread.
- **Origin:** new.
- **Type · shape · horizon:** liquidity provision · time series · hours
- **Instruments and universe:** L1000 without news; the 33 ETFs as a control.
- **Inputs and timing:** previous close; SPY's indicative gap at 09:25 (pre-market bars); the no-news flag at 09:25; σtod(prev close, open).
- **Rule:** At 09:25 for each no-news stock set a fair open F = previous close × (1 + β × SPY indicative gap). Place LOO buy at F × (1 − 2σ) and LOO sell at F × (1 + 2σ). If filled, exit V3(10:30); β-SPY hedge from the open (SPY bought or sold MOO in the size implied by fills, which is not known until the open, so hedge V3(09:31) instead).
- **Variants:** (a) limits at 1.5σ and 3σ; (b) exit at 10:00, MOC, or with a limit at F; (c) buy side only; (d) include the sector ETF's indicative gap in F (sector ETFs trade thinly pre-market; use only those with pre-market trades after 09:00); (e) skip stocks whose own pre-market volume is above 1% of average daily volume (somebody knows something).
- **Costs:** fills on perhaps 1-3% of names a day; 1 bp at the auction plus 2-3 bp for the exit: about 4 bp. Lever: exit MOC for a 2 bp round trip.
- **Predictions:** +15-30 bp per fill; stronger on Mondays and after holidays (more accumulated retail orders), in mid caps. Doubt it if fills cluster on days when Benzinga shows news published 09:25-10:00 (the gap was news we could not see).
- **Closest known effect:** opening price reversal (Stoll and Whaley 1990; Amihud and Mendelson 1987, *from memory*). Added: conditional limit orders as the entry.
- **Priority:** A — signal and cheap execution are the same order.

#### TS28 · `heavy_open_auction_drift` — a crowded opening auction marks real information
- **Thesis:** When the opening auction is unusually large and the stock gaps, institutions have chosen to trade size at the open, which they do when they have a reason. Their orders are rarely complete at the open, so the move continues for the next 30-60 minutes.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** `open_auction_volume`, `open_auction_price`, `open_auction_time` (known when the auction prints); 20-day median of auction volume.
- **Rule:** At 09:35 (or 2 minutes after `open_auction_time` if later): if open-auction volume > 4 × its 20-day median and |residual gap| > 1σ: position sign(gap), enter V3, exit V3(10:30). β-SPY hedge. Exclude index-rebalance, expiry and Russell reconstitution days (auction volume is mechanical then).
- **Variants:** (a) split by news and no-news (both should work if the auction itself is the information); (b) exit 10:00 or MOC; (c) threshold 3× and 6×; (d) require the first 5 minutes to trade on the gap side of the auction price (expected strongest).
- **Costs:** 5-15 trades a day; 8 bp at the open. Lever: liquid subset, wait for 09:40 when spreads have narrowed.
- **Predictions:** +8-15 bp; stronger with news. This is the opposite bet to TS26 on high-auction-volume names, by design. Doubt it if high-volume gaps revert as much as low-volume ones.
- **Closest known effect:** volume-confirmed gaps. Added: the auction's size as the measure of conviction.
- **Priority:** B — a clean interaction with TS26.

#### TS29 · `attention_open_overpricing` — yesterday's attention inflates today's open
- **Thesis:** Stocks that grabbed retail attention yesterday (extreme return, extreme volume, heavy retail buying) receive a wave of retail buy orders overnight. These execute at the open at inflated prices, and the stock then falls during the day.
- **Origin:** Berkman, Koch, Tuttle and Zhang (2012, JFQA), *from memory*; Barber and Odean (2008) for attention buying. Added: retail flow measured directly, and auction entry.
- **Type · shape · horizon:** reversal · time series · to close
- **Instruments and universe:** all 2,000, with the effect expected mostly in retail-heavy names (high `retail_volume_share`).
- **Inputs and timing:** yesterday's return, volume ratio, `retail_oib` and `retail_volume_share` (whole-session fields, known at today's open); gap at the open.
- **Rule:** Attention score A = average of the cross-sectional ranks of |yesterday's return|/σd, yesterday's volume/20-day median, and yesterday's `retail_volume_share` relative to its own 60-day mean. At 09:25, if A is in the top 3% and the indicative gap is positive: short MOO, cover MOC. β-SPY hedge.
- **Variants:** (a) cover at 10:30 or 12:00; (b) enter V3(09:35) only if the stock is still above the previous close; (c) drop the gap condition; (d) only names with yesterday's `retail_oib` > 0; (e) 2018-2023 only, when retail activity was largest.
- **Costs:** up to 60 names a day at the 3% cut; 2 bp with both auctions; borrow matters for some names (exclude the Reg SHO threshold list as a variant).
- **Predictions:** short side +10-20 bp open to close; stronger in small, volatile, high-retail names and in 2020-2021. Doubt it if the loss is all in the first minute after the open (then only the auction entry captures it, which is still fine) or if short squeezes dominate.
- **Closest known effect:** attention-driven overnight returns.
- **Priority:** B — a well-argued effect; the short side carries squeeze risk.

#### TS30 · `stock_orb_in_play` — opening range breakout in stocks that are in play
- **Thesis:** A stock with several times its normal volume in the first minutes has a real imbalance behind it. The direction of the first minutes shows which side is larger, and the imbalance takes hours to clear.
- **Origin:** adapted from Crabel (1990) and day-trading practice ("stocks in play"), *from memory*; Zarattini and Aziz (2023) for the ETF form, *checked*.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** all 2,000, price above $10; each day only names with RVOL(09:30,09:35) in the top 20 of the day and above 3.
- **Inputs and timing:** bars 09:30-09:34; 14-day average true range; RVOL.
- **Rule:** At 09:35, direction = sign(close(09:34) − open(09:30)). Place a stop entry at the first 5 minutes' high (long) or low (short), valid until 10:30. Stop-loss at 10% of the average true range from entry; exit MOC otherwise. Assume 3 bp of slippage on each stop order in L1000 and 8 bp in S2000.
- **Variants:** (a) 15-minute range; (b) split by news and no-news (expected stronger with news); (c) only in the direction of the gap; (d) trailing stop at SVWAP; (e) time exit at 12:00.
- **Costs:** up to 20 trades a day; 10-20 bp round trip with stop slippage in the names this picks. Needs 20 bp gross.
- **Predictions:** +20-40 bp per trade gross with a 20-30% win rate and a long right tail. Stronger at high relative volume and in mid and small caps. Doubt it if the result needs zero slippage, or reverses sign when the entry is delayed by one minute.
- **Closest known effect:** opening range breakout. Added: the in-play filter and honest stops.
- **Priority:** A — large gross edge per trade claimed by practitioners; decisive to test with real costs.

#### TS31 · `nr7_compression_orb` — breakouts after quiet days
- **Thesis:** Volatility clusters, but very narrow days are followed by expansion. After the narrowest day in seven, or an inside day, a break of the opening range is more likely to run because positions built in the quiet period are trapped on the wrong side.
- **Origin:** Crabel (1990), *from memory*.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** daily highs and lows of the previous 7 sessions; bars 09:30-09:59.
- **Rule:** If yesterday's range is the smallest of the last 7 sessions (and optionally inside the day before): place stop entries at the 30-minute opening range's high and low from 10:00, valid to 13:00; first one triggered is taken. Stop at the range's midpoint; exit MOC.
- **Variants:** (a) NR4 and inside day; (b) 15-minute range; (c) also require a 20-day low in σd (a longer squeeze); (d) exit at the next open.
- **Costs:** 10-30 trades a day; 6-10 bp with stop slippage.
- **Predictions:** +8-15 bp against about zero for breakouts on ordinary days (the comparison is the test). Doubt it if compression days are simply pre-event days (earnings tomorrow), in which case exclude them.
- **Closest known effect:** volatility contraction and expansion.
- **Priority:** B — old idea, rarely tested at scale with minute data.

#### TS32 · `failed_gap_continuation` — a gap that cannot hold keeps failing
- **Thesis:** When a stock gaps up, then trades below its opening price and below the low of its first minutes, everyone who bought the open is losing. Their exits push the price towards the previous close, and often through it.
- **Origin:** new (trader lore: "gap and crap", "gap fill").
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** L1000; S2000 as a variant.
- **Inputs and timing:** gap; bars to the trigger.
- **Rule:** Gap up > 1.5σ (overnight units). Between 09:45 and 11:00, the first 1-minute close below min(open auction price, low of 09:30-09:44): short V3; target the previous close (limit); stop above SVWAP; time exit 13:00. Mirror for gaps down.
- **Variants:** (a) split news and no-news; (b) hold through the target to MOC; (c) require RVOL > 2; (d) for gaps on earnings news only (the "failed earnings gap").
- **Costs:** 5-15 trades a day; 5-7 bp.
- **Predictions:** +10-20 bp; stronger for up-gaps and in retail-heavy names. Doubt it if the price typically bounces from the previous close level back up before the entry can be exited at a profit.
- **Closest known effect:** gap fill. Added: the failure trigger instead of fading at the open.
- **Priority:** B — complements TS26: same direction, later and confirmed entry.

#### TS33 · `ten_oclock_exhaustion` — the opening drive ends around 10:00
- **Thesis:** The opening rush of orders is mostly complete within 30-45 minutes, and the 10:00 economic releases mark a natural pause. Stocks with an extreme first-half-hour move and no news have been pushed by order backlog, and retrace part of it between 10:00 and 11:30.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** bars 09:30-09:59 (the minute-bar return and RVOL; `ofi_tick_first30` exists as a field); the no-news flag to 10:00.
- **Rule:** At 10:00, r = price(10:00)/open − 1 minus β × SPY's. If |r| > 2.5 σtod(09:30,10:00), no-news, and the last 10 minutes' volume is below the first 10 minutes' volume (the drive is fading): take −sign(r), enter V3(10:00), exit V3(11:30). β-SPY hedge.
- **Variants:** (a) exit 10:30 or 13:00; (b) threshold 2 and 3; (c) no volume-fading condition; (d) require `ofi_tick_first30` to be less extreme than the price move suggests (price moved more than flow explains: expected strongest); (e) the opposite rule with news (continuation).
- **Costs:** 10-30 trades a day; 5-6 bp at 10:00.
- **Predictions:** +6-12 bp; stronger in mid caps. Doubt it if TS37 (flow follow-through) dominates in the same names; the two disagree where flow is strong, which is the interesting test.
- **Closest known effect:** intraday reversal after the open.
- **Priority:** B — plausible, needs the flow split to be convincing.

#### TS34 · `delayed_nyse_open_signal` — a late opening print signals a strained auction
- **Thesis:** NYSE stocks open when the market maker finds a clearing price. A print several minutes after 09:30 means a large imbalance that was hard to match. The opening price is then set to attract the other side, and tends to be an extreme that partly reverts.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · minutes
- **Instruments and universe:** NYSE-listed stocks in the 2,000 (`listing_exchange`).
- **Inputs and timing:** `open_auction_time`, `open_auction_price`, `open_auction_volume` (known at the print); trades on other venues between 09:30 and the print (minute bars).
- **Rule:** If `open_auction_time` > 09:32:00 and no-news: d = open auction price / last trade before the auction on other venues − 1, and gap as usual. Take −sign(gap) if |gap| > 1.5σ: enter V3 at the minute after the print, exit 30 minutes later.
- **Variants:** (a) delay thresholds 1, 2, 5 minutes; (b) sign by d instead of the gap (the auction's jump relative to pre-auction trading); (c) exit 60 minutes; (d) with news: follow instead.
- **Costs:** a few trades a day; 8 bp.
- **Predictions:** +10-20 bp; stronger with large auction volume. Doubt it if delays are mostly data artefacts (2016 has fallback opens for about 4% of rows; exclude `first_print` sources).
- **Closest known effect:** specialist opening price reversal (Stoll and Whaley 1990, *from memory*).
- **Priority:** C — small sample and a field whose quirks need checking.

#### TS35 · `premarket_levels_breakout` — the pre-market high and low as triggers
- **Thesis:** In stocks active before the open, the pre-market high and low are the prices at which the early participants were willing to stop trading. A break of the pre-market high after the open on volume shows new buyers and runs further; a rejection there traps buyers.
- **Origin:** new (day-trading practice).
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** stocks with pre-market volume (04:00-09:29) above 1% of average daily volume; typically 20-80 names a day.
- **Inputs and timing:** pre-market bars; regular bars to the trigger.
- **Rule:** PH, PL = pre-market high and low from bars with at least 500 shares. Between 09:35 and 11:00, the first 1-minute close above PH with that minute's RVOL > 2: long V3; stop at SVWAP; exit V3(12:00). Mirror at PL.
- **Variants:** (a) exit MOC; (b) the failure form: a touch within 0.1% of PH followed by a close below the open → short; (c) news and no-news separately; (d) only gap-ups breaking PH.
- **Costs:** 10-30 trades a day; 8-12 bp (these are volatile names).
- **Predictions:** +10-20 bp. Doubt it if PH and PL are no better than random levels at the same distance (run that placebo).
- **Closest known effect:** breakouts of reference levels.
- **Priority:** C — lore; the placebo test will settle it.

#### TS36 · `overnight_component_split` — after-hours moves hold, pre-market moves fade
- **Thesis:** The overnight return has two parts. The after-hours part (16:00-20:00) usually follows scheduled news such as earnings and is traded by informed participants. The pre-market part (04:00-09:30), without news, is thin and driven by retail orders and European hours, so it reverts after the open.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000 with at least 10 pre-market trades.
- **Inputs and timing:** after-hours and pre-market minute bars; news timestamps.
- **Rule:** p = last pre-market trade before 09:25 / last trade before 20:00 the previous evening − 1, less β × SPY's same-window return. If |p| > 1.5 σ(pre-market, own 60-day history) and no news was published 20:00-09:25: take −sign(p), enter MOO, exit V3(10:30).
- **Variants:** (a) enter V3(09:35); (b) the after-hours component with news: follow at MOO (events lens overlap; kept as a control); (c) pre-market window 07:00-09:25 only; (d) weight by the inverse of pre-market volume (thinner is less informative).
- **Costs:** 10-30 trades a day; 4-5 bp with MOO entry.
- **Predictions:** +8-15 bp. Doubt it if pre-market moves on no visible news continue (then they are leaks of news that Benzinga timestamps late).
- **Closest known effect:** overnight return reversal. Added: splitting the night by session and news.
- **Priority:** B — uses extended-hours bars that are rarely studied.

#### TS37 · `first30_ofi_followthrough` — the first half hour's signed flow keeps going
- **Thesis:** Institutions split large orders over the whole day. A strong one-sided signed flow in the first half hour is the start of such an order, and the rest of it arrives over the following hours and moves the price the same way.
- **Origin:** new as a rule; order-flow persistence is from Chordia, Roll and Subrahmanyam (2002, 2005), *from memory*.
- **Type · shape · horizon:** flow · time series · to close
- **Instruments and universe:** L1000 now (ranks 1,001-2,000 when their tick features exist).
- **Inputs and timing:** `ofi_tick_first30` (trades 09:30-10:00, usable at 10:00); its own 60-day mean and standard deviation; return 09:30-10:00.
- **Rule:** At 10:00, z = (ofi_first30 − own mean)/own sd. If |z| > 2: position sign(z), enter V3(10:00), exit MOC. β-SPY hedge. Size ∝ |z| capped at 3.
- **Variants:** (a) exit 12:00 or 13:00 (parent orders may complete early); (b) require RVOL(09:30,10:00) > 1.5 (a real order, not noise: expected strongest); (c) condition on price having moved little relative to flow (room left to move); (d) rank cross-sectionally at 10:00 and trade the top and bottom 5%; (e) no-news only.
- **Costs:** 30-60 trades a day at |z| > 2; 4-5 bp with MOC exit. Needs 6 bp gross.
- **Predictions:** +5-10 bp; stronger in mid caps and with high volume. Doubt it if the sign is negative (flow in the first half hour is retail and uninformed: then it joins TS33).
- **Closest known effect:** persistence of order imbalance. Added: the first-half-hour field as a same-day trigger.
- **Priority:** A — the field already exists and is usable on the day.

#### TS38 · `first30_retail_flow` — retail orders at the open
- **Thesis:** Retail market orders entered overnight execute in the first minutes, internalised by wholesalers who then hedge. Heavy net retail buying in the first half hour, without news, is absorbed at prices that later drift down as wholesalers lay off inventory; contrarian retail buying of a down open is, on the other hand, mildly informed.
- **Origin:** new; identification from Boehmer, Jones, Zhang and Zhang (2021), *checked*.
- **Type · shape · horizon:** flow · time series · to close
- **Instruments and universe:** all 2,000 where tick features exist; price above $1 is implied. Sub-penny identification is weaker for stocks with one-cent spreads and many midpoint trades.
- **Inputs and timing:** **new feature:** retail buy and sell volume 09:30-10:00 by the sub-penny rule (to be built from the trade files, usable at 10:00); return 09:30-10:00.
- **Rule:** At 10:00, R = (retail buys − retail sells)/(retail buys + retail sells) over 09:30-10:00, z-scored on the stock's own 60 days. Case A (herding): z > 2 and return since the previous close > +1σ → short V3(10:00), cover MOC. Case B (contrarian): z > 2 and return < −1σ → long V3(10:00), exit MOC.
- **Variants:** (a) hold case B for 5 days (the weekly horizon of the paper); (b) retail volume share above its own norm as an extra condition; (c) trade counts instead of volume (`retail_oib_trades` style); (d) 2019-2023 only.
- **Costs:** 20-40 trades a day; 5 bp.
- **Predictions:** case A −5 to −15 bp for the stock (short profits), case B +5-10 bp. Doubt it if both cases have the same sign (then retail flow has one meaning, and the price condition adds nothing).
- **Closest known effect:** retail order imbalance predicting returns. Added: the first half hour and the split by price direction.
- **Priority:** B — needs a feature build; the split is a sharp test.

#### TS39 · `small_cap_gap_and_fade` — large promotional gaps in small names deflate
- **Thesis:** Small stocks that gap up 10% or more on a press release attract retail momentum buyers at the open, while insiders, lenders and the company itself (at-the-market offerings) sell into the strength. The opening price is the day's high more often than chance.
- **Origin:** new (practitioner lore).
- **Type · shape · horizon:** reversal · time series · to close
- **Instruments and universe:** S2000 and the lower half of L1000; price $5-30.
- **Inputs and timing:** gap; pre-market volume; whether the news is an earnings release (exclude) or other (keep); recent S-3 or 424B filings (a shelf in place, from `filings_events`) known before today.
- **Rule:** At 09:25, if the indicative gap > +10%, pre-market volume > 5% of average daily volume, and the news is not earnings, not a takeover (excluded by an 8-K item or a language-model tag): short MOO, cover MOC. No hedge (idiosyncratic).
- **Variants:** (a) enter V3(09:45) only if price < open (confirmation; fewer squeezes); (b) cover at 11:00; (c) only names with an effective shelf registration or a 424B in the last 90 days (expected strongest: the company can sell); (d) stop at +10% above entry.
- **Costs:** 1-5 trades a day; 20-40 bp including spread, and borrow can be unavailable or expensive on exactly these names. Lever: only names not on the threshold list and with short interest below 20% of float.
- **Predictions:** short profit +50-150 bp per trade with a fat left tail (squeezes of +30%). Doubt it if the mean is positive but the median is negative, or borrow is unrealistic.
- **Closest known effect:** overreaction to promotional news in small caps.
- **Priority:** B — large gross edge, real implementation questions (borrow, halts).

#### TS40 · `day_two_runner_fade` — the day after a vertical day
- **Thesis:** A stock that rose 20% or more on huge volume draws next-morning buyers who saw it overnight. The morning push is the last buying wave; once it fails, the stock gives back a large part of the previous day's gain.
- **Origin:** new (lore: "first red day").
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** all 2,000; mostly S2000.
- **Inputs and timing:** yesterday's return and volume (daily); bars to the trigger.
- **Rule:** Yesterday's return > +20% on volume > 5 × median, not a takeover. Today between 09:45 and 11:30: first 5-minute close below SVWAP after the stock traded above yesterday's close → short V3; cover MOC; stop at the session high.
- **Variants:** (a) short MOO if the gap is up more than 5%; (b) hold 3 days; (c) threshold 30%; (d) mirror for −20% days (bounce; expected weaker, news is usually real).
- **Costs:** under 1 trade a day; 20-40 bp and borrow.
- **Predictions:** +50-100 bp per trade. Doubt it if results depend on 2020-2021.
- **Closest known effect:** short-term reversal of extreme winners; the "MAX" effect.
- **Priority:** C — few events and hard borrow.

---

## Part 3 · Inside the session: what continues and what reverts

#### TS41 · `stock_first30_to_last30` — single-stock intraday momentum
- **Thesis:** The mechanism of TS1 (late rebalancers, late-informed traders) should also work stock by stock, on the stock's own first-half-hour return net of the market, especially on days with stock-specific news.
- **Origin:** adapted from Gao et al. (2018), *checked*; the residual single-stock form is new.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** L1000.
- **Inputs and timing:** previous close, bars to 09:59 and to 15:29, β.
- **Rule:** At 15:30, e1 = stock return (previous close to 10:00) − β × SPY's. If |e1| > 1.5 σtod (residual, own history): position sign(e1), enter V3(15:30), exit MOC; β-SPY hedge.
- **Variants:** (a) require the residual 10:00-15:30 return to have the same sign (the move held all day); (b) require it to be near zero (the first move has not been extended: tests whether the late buyers are responding to the morning); (c) news days only (expected strongest); (d) rank cross-sectionally at 15:30, top and bottom 5%.
- **Costs:** 50-100 trades a day; 3 bp (1.4 bp half-spread at 15:30 plus the auction). Needs 4 bp.
- **Predictions:** +2-5 bp, about +8 bp on news days. Doubt it if the residual effect is zero while the market-wide one exists (then it is an index-flow effect).
- **Closest known effect:** market intraday momentum.
- **Priority:** B — cheap window (tightest spreads of the day, auction exit).

#### TS42 · `morning_trend_afternoon_continuation` — does the morning predict the afternoon?
- **Thesis:** Large institutional orders take most of a day. A stock's residual return over the morning (to 12:00), when made on above-normal volume, reflects an order still in progress and should extend from 13:00 to the close.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** bars 09:30-11:59; RVOL(09:30,12:00); β; no-news flag.
- **Rule:** At 12:00, e = residual return open to 12:00 in σtod units. If |e| > 1.5 and RVOL > 1.5: position sign(e), enter V3(12:30) (lunch spreads are near their low), exit MOC. β-SPY hedge.
- **Variants:** (a) measure from 10:00 to 12:00 to drop the open; (b) exit 15:00; (c) no-news only (a pure flow story) against news days; (d) require signed tick flow over the morning to agree (needs `ofi` to 12:00: a new field, or approximate with bar-level tick sign).
- **Costs:** 40-80 trades a day; 4 bp.
- **Predictions:** +4-8 bp. Doubt it if low-volume moves continue as much as high-volume ones.
- **Closest known effect:** intraday momentum; persistence of institutional flow.
- **Priority:** B — a plain test that anchors the more refined TS43 and TS67.

#### TS43 · `smooth_vs_jumpy_morning` — gradual moves continue, jumps revert
- **Thesis:** A move made in many small steps goes unnoticed and is under-reacted to; it is also how a patient institution trades. A move made in one or two big bars draws attention and overshoots. So the morning's return predicts the afternoon positively when it was smooth and negatively when it was jumpy.
- **Origin:** adapted from Da, Gurun and Warachka (2014, RFS), "Frog in the pan", *from memory* (monthly horizon, daily data). The intraday form is new.
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** 5-minute returns 09:35-12:00 (skip the opening bucket).
- **Rule:** At 12:00, r = return 09:35-12:00; ID = sign(r) × (share of 5-minute bars with a negative return − share with a positive return) (information discreteness: low means smooth); also E = |r| / sum of |5-minute returns| (efficiency ratio). If |r| > 1.5 σtod and E > 0.5 (smooth): position sign(r), enter V3(12:30), exit MOC. If |r| > 1.5 σtod and the largest single 5-minute bar is more than 60% of r (jumpy) and no-news: position −sign(r), same entry, exit V3(14:30).
- **Variants:** (a) thresholds E 0.4, 0.6; (b) 1-minute bars; (c) residual returns; (d) smooth arm only (expected strongest); (e) carry the smooth arm overnight.
- **Costs:** 30-60 trades a day; 4 bp.
- **Predictions:** smooth arm +6-10 bp, jumpy arm +3-6 bp. Doubt it if the two arms have the same sign of continuation: then path shape carries no information beyond the return.
- **Closest known effect:** continuous information and momentum. Added: intraday paths, two-sided prediction.
- **Priority:** A — sharp, falsifiable, and built from bars we already have.

#### TS44 · `thin_move_reversal` — moves made by few trades revert
- **Thesis:** A 5-minute move several times the normal size, made by few trades and little volume, is one impatient order walking through a thin book. No information arrived, so other participants refill the book and the price returns.
- **Origin:** new; the logic is price pressure (Grossman and Miller 1988).
- **Type · shape · horizon:** liquidity provision · time series · minutes
- **Instruments and universe:** L1000 between 10:00 and 15:30; S2000 as a variant (more events, wider spreads).
- **Inputs and timing:** 5-minute bars: return, `volume`, `trades`; the same bucket's medians over 20 sessions; no-news flag; SPY and sector ETF returns for the residual.
- **Rule:** For a 5-minute bucket ending at T: residual return e (net of β × SPY). If |e| > 4 σ5 (median absolute residual 5-minute return for that half hour), trades in the bucket < 1.5 × the bucket's median, volume < 2 × median, no-news for the last 60 minutes: take −sign(e), enter MKT(T) or a limit at the last price (fill if a later trade prints through it within 2 minutes), exit V3(T+20).
- **Variants:** (a) exit after 10, 30, 60 minutes; (b) threshold 3 and 5; (c) passive entry only; (d) the contrast group with trades > 4 × median (expected to continue: see TS45); (e) require that the next minute does not extend the move (a one-minute confirmation).
- **Costs:** 50-200 events a day across L1000; 4 bp marketable, 2 bp with a passive entry. Needs 6 bp.
- **Predictions:** +8-15 bp with a retracement of 30-50% of the move. Stronger in mid caps, at midday, at high VIX. Doubt it if events cluster just before Benzinga news (news leaking into prices before our timestamp).
- **Closest known effect:** intraday reversal. Added: trade count and volume separate pressure from information.
- **Priority:** A — many events, a mechanism with a clear discriminating variable.

#### TS45 · `volume_burst_no_news_drift` — a sudden crowd of trades is information
- **Thesis:** A sudden burst of trades and volume many times the normal level, with a price move and no public news, means someone knows or has inferred something. The price adjusts only partly at first and continues for hours, sometimes days, until the news is public.
- **Origin:** new; related to informed trading before announcements and to the high-volume return premium (Gervais, Kaniel and Mingelgrin 2001, *from memory*).
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** all 2,000; expected strongest in mid and small caps.
- **Inputs and timing:** 5-minute volume and trades against the bucket's 20-day medians; no-news flag over the previous 2 hours; residual return.
- **Rule:** Trigger at T when, over the last 15 minutes, volume > 8 × and trades > 5 × the same window's median, |residual return| > 3 σtod(15 minutes), no-news, and the market's 15-minute move is under 1 σ. Position sign(return): enter V3(T), exit MOC. β-SPY hedge.
- **Variants:** (a) hold to the next open or 3 days (expected strongest if the story is pre-news trading); (b) wait 15 minutes and enter only if the move has held at least half (filters TS44 cases); (c) triggers before 11:00 only; (d) exit when a news item appears (sell the news); (e) ask a language model, for the events where news arrives within 24 hours, what kind of news it was (diagnostic, not a signal).
- **Costs:** 10-30 trades a day; 5-8 bp.
- **Predictions:** +10-20 bp to the close, +20-40 bp over 3 days. Doubt it if the move reverts when no news follows within a day (then bursts are mostly liquidity events).
- **Closest known effect:** abnormal volume as a sign of informed trading.
- **Priority:** A — the mirror image of TS44; together they map the volume axis.

#### TS46 · `residual_move_reversal` — stock-specific moves without news revert
- **Thesis:** When a stock moves against its market and sector over 15-60 minutes and nothing has been published, the likeliest cause is a large order. Its impact decays once the order is finished. The same move with the market is information about the market and does not revert.
- **Origin:** new at this horizon; the daily analogue is residual reversal (Blitz, Huij, Lansdorp and Verbeek 2013, *from memory*).
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000, 10:00-15:00.
- **Inputs and timing:** 5-minute returns of the stock, SPY and the mapped sector ETF; β to both from 60 days of daily returns (or 20 days of 30-minute returns); no-news flag.
- **Rule:** Every 30 minutes T from 10:30 to 14:30: e = stock's last-30-minute return − βm × SPY − βs × (sector ETF − SPY). If |e| > 2.5 σtod(residual), no-news for 2 hours: take −sign(e), enter V3(T), exit V3(T+60). Hedge with SPY and the sector ETF.
- **Variants:** (a) signal windows 15 and 60 minutes, holds 30 and 120 minutes; (b) exit MOC; (c) add TS44's low-trade-count condition; (d) skip names whose 5-minute variance ratio is above 1 (trending names: see TS66); (e) limit entry at the extreme.
- **Costs:** 50-150 trades a day; 4 bp plus hedge costs netted across names.
- **Predictions:** +4-8 bp; stronger at high VIX and in less liquid names. Doubt it if the reversal is found only in the first 5 minutes after the signal (bid-ask bounce in bar closes): test with a one-bar skip.
- **Closest known effect:** short-term residual reversal.
- **Priority:** A — the base rate for all liquidity-provision rules in single stocks.

#### TS47 · `vwap_distance_reversion` — stretched from the day's VWAP
- **Thesis:** Execution algorithms benchmark to the day's VWAP. When the price is far above it, VWAP sellers become aggressive (they are beating their benchmark) and VWAP buyers wait, which pulls the price back. On range days this makes the VWAP a magnet.
- **Origin:** new as a tested rule; VWAP bands are practitioner lore.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L300 and the ETFs (where algorithmic execution dominates).
- **Inputs and timing:** SVWAP(T); the standard deviation of price around SVWAP so far today (volume-weighted); RVOL of the day so far.
- **Rule:** Between 11:00 and 14:30, if price is more than 2.5 volume-weighted standard deviations from SVWAP, the day's RVOL < 1.5 and no-news: take the side towards SVWAP, enter V3, exit with a limit at SVWAP or V3 at 15:30. Stop if the distance reaches 4 standard deviations.
- **Variants:** (a) bands 2 and 3; (b) only when the SVWAP slope over the last hour is flat (a range day: expected strongest); (c) use the volume point of control (the price with the most volume today, from minute bars) instead of the VWAP; (d) no stop.
- **Costs:** 20-50 trades a day; 3-4 bp, 2 bp with the limit exit.
- **Predictions:** +4-8 bp on range days, negative on trend days (so TS24's classifier matters). Doubt it if the result is the same as fading any 2.5σ move (VWAP itself adds nothing).
- **Closest known effect:** intraday mean reversion. Added: the benchmark-driven mechanism.
- **Priority:** B — depends on telling trend days apart.

#### TS48 · `vwap_side_trend_day` — a stock that never revisits its VWAP
- **Thesis:** If a stock stays on one side of its session VWAP from the open to late morning, every pullback has been bought: a persistent buyer is at work. Such days tend to end near their extremes.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** 5-minute closes and SVWAP from 09:45 to 11:30.
- **Rule:** At 11:30, if every 5-minute close since 09:45 is above SVWAP, SVWAP itself is rising, RVOL(09:30,11:30) > 1.2 and the return since the open > 1 σtod: long V3(11:30), exit MOC; stop on a 5-minute close below SVWAP. Mirror for shorts.
- **Variants:** (a) decision at 11:00 or 12:30; (b) allow one touch; (c) residual prices (stock/SPY ratio against its own VWAP); (d) enter on the first pullback to within 0.25 standard deviations of SVWAP with a limit order (cheaper, and a better price).
- **Costs:** 30-60 trades a day; 4 bp.
- **Predictions:** +6-12 bp; positive skew. Doubt it if the stop is hit on most days (the pattern does not persist past 11:30).
- **Closest known effect:** intraday trend persistence.
- **Priority:** B — a simple trend-day detector at the stock level.

#### TS49 · `prior_day_high_low_break` — breaking yesterday's range
- **Thesis:** Yesterday's high and low are the most watched levels in any stock. Stop and breakout orders gather just beyond them, so a break on real volume triggers a burst of orders and marks a shift in the balance of supply and demand that lasts the session.
- **Origin:** new as a large-sample test; a classic technical rule.
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** yesterday's high and low (as traded, adjusted for a split today); bars to the trigger.
- **Rule:** From 09:45, the first 5-minute close above yesterday's high with that bucket's RVOL > 2, the stock not gapped above it at the open: long V3; stop at yesterday's high minus 0.25 × average true range; exit MOC. Mirror at the low.
- **Variants:** (a) breaks before 11:00 only; (b) require yesterday's range to be narrow (TS31's condition); (c) hold to the next open or 3 days; (d) breaks in the direction of the 20-day trend only; (e) placebo levels at the same distance from the open.
- **Costs:** 50-100 trades a day; 5-6 bp.
- **Predictions:** +5-10 bp, better with the trend. Doubt it if the placebo levels do as well (then it is plain momentum).
- **Closest known effect:** breakout trading; support and resistance (Osler 2000 for currencies, *from memory*).
- **Priority:** B — the placebo makes the test meaningful.

#### TS50 · `failed_breakout_fade` — a break that does not hold is a trap
- **Thesis:** When price pokes above yesterday's high on weak volume and falls back inside within minutes, breakout buyers are trapped and their stops lie just below. The failure sends the price back into the range, often to its other side.
- **Origin:** new (lore: "2B reversal", "turtle soup", Raschke and Connors 1995, *from memory*).
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** yesterday's high and low; 1-minute bars.
- **Rule:** If price trades above yesterday's high by less than 0.3 × average true range, with RVOL of the breaking 5-minute bucket < 1.2, and within 15 minutes a 1-minute bar closes back below yesterday's high: short V3; stop at the session high; target SVWAP; time exit V3 after 2 hours.
- **Variants:** (a) the 20-day high instead of yesterday's; (b) exit MOC; (c) only against the 20-day trend; (d) session high or low of the first hour as the level (failed opening-range breakout).
- **Costs:** 30-60 trades a day; 4-5 bp.
- **Predictions:** +5-10 bp. Doubt it if failed breaks are followed by a second, successful break as often as by a reversal.
- **Closest known effect:** false breakouts.
- **Priority:** B — pairs with TS49: volume decides which of the two to run.

#### TS51 · `multi_day_high_first_touch` — the first touch of a 52-week high
- **Thesis:** Investors anchor on the 52-week high and are reluctant to buy near it, so good news is under-reacted to there. Intraday, the first approach is often rejected (holders sell at the anchor), but once the stock trades through it on volume the resistance is gone and it drifts up for days.
- **Origin:** adapted from George and Hwang (2004, JF), *from memory*; the intraday trigger is new.
- **Type · shape · horizon:** momentum · time series · days
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** the 52-week high of adjusted daily highs through yesterday; today's bars.
- **Rule:** Stocks that start the day within 3% of the 52-week high and have not made a new one for at least 20 sessions. First 5-minute close above the old high with RVOL > 1.5: long V3, hold 5 sessions, exit MOC. β-SPY hedge.
- **Variants:** (a) exit MOC the same day; (b) the rejection trade: first touch within 0.2% without a close above → short for 60 minutes; (c) 20-day and 60-day highs; (d) entry MOC on the break day instead of intraday (tests whether the intraday timing adds anything).
- **Costs:** 10-30 trades a day; 5 bp over a 5-day hold is small.
- **Predictions:** +30-60 bp over 5 days; the rejection trade +5 bp. Doubt it if entering at the close does as well as the intraday entry.
- **Closest known effect:** the 52-week-high effect.
- **Priority:** B — a well-documented anchor with a precise intraday trigger.

#### TS52 · `round_number_cross` — whole-dollar barriers
- **Thesis:** Limit orders cluster at round prices ($50.00, $100.00) and buyers act just below them. The cluster stalls the price at the first approach; once it is consumed, stop orders just beyond add momentum for a few minutes.
- **Origin:** adapted from Bhattacharya, Holden and Jacobsen (2012, Management Science) and Osler (2003), *from memory*.
- **Type · shape · horizon:** momentum · time series · minutes
- **Instruments and universe:** L300, price above $20; levels are multiples of $10 (and of $5 below $50), $100 levels weighted more.
- **Inputs and timing:** 1-minute bars; the level must not have been crossed in the last 5 sessions.
- **Rule:** When a 1-minute bar closes above a level that it opened below, with the bar's volume > 2 × the bucket's median: long MKT, exit V3 after 15 minutes. Mirror below. Reversal variant: price reaches within 3 cents of the level from below and the next two bars close lower → short for 15 minutes.
- **Variants:** (a) hold 5 or 30 minutes; (b) only $100 multiples; (c) levels fresh for 20 sessions; (d) placebo: levels ending in $3.
- **Costs:** 20-50 trades a day; 3-4 bp in L300. Needs 5 bp.
- **Predictions:** +2-5 bp, likely below costs unless restricted to fresh $100 levels. Doubt it if the placebo performs equally.
- **Closest known effect:** price clustering and barriers.
- **Priority:** C — probably small, but the placebo test is cheap.

#### TS53 · `stop_run_spring` — a brief break of the day's low that is bought back
- **Thesis:** After a long sideways stretch, resting stop orders pile up just below the session low. A dip that takes them out and is reclaimed within minutes has removed the weak holders; the buyers who absorbed the stops were patient and large, and the price rises afterwards.
- **Origin:** new (Wyckoff's "spring"; stop-loss cascades are from Osler 2005, *from memory*).
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** 1- and 5-minute bars.
- **Rule:** Session low L was set at least 90 minutes ago and price has stayed within 1.5 σtod of it since. If price trades below L by 0.1-0.5 × average true range and a 5-minute bar then closes back above L within 10 minutes, with the flush bar's RVOL > 2: long V3; stop at the flush low; exit V3 after 2 hours or MOC.
- **Variants:** (a) mirror at session highs ("upthrust"); (b) level = yesterday's low; (c) target the session VWAP; (d) no volume condition.
- **Costs:** 20-40 trades a day; 4-5 bp.
- **Predictions:** +8-15 bp. Doubt it if a flush without reclaim (the control) is followed by no further fall (then the reclaim is not informative).
- **Closest known effect:** stop-loss cascades.
- **Priority:** B — path-dependent pattern with a forced-seller story.

#### TS54 · `midday_compression_breakout` — a tight midday range resolves in the afternoon
- **Thesis:** A very narrow range through the middle of the day means buyers and sellers are balanced and waiting. When afternoon volume returns, the first decisive break of that range shows which side has more to do before the close.
- **Origin:** new (volatility squeeze logic, Bollinger).
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** bars 11:30-13:59.
- **Rule:** Range R = high − low over 11:30-14:00. If R < 0.5 × the median of the same window's range over 20 sessions: from 14:00, on the first 5-minute close outside the range with bucket RVOL > 1.5: enter V3 in that direction; stop at the range midpoint; exit MOC.
- **Variants:** (a) window 12:00-13:30; (b) only breaks in the direction of the morning's move (expected strongest); (c) only against it; (d) threshold 0.35.
- **Costs:** 30-60 trades a day; 3-4 bp (afternoon spreads are tight, auction exit).
- **Predictions:** +4-8 bp. Doubt it if breaks of normal-width ranges do as well.
- **Closest known effect:** volatility contraction and expansion.
- **Priority:** B — sits in the cheapest part of the day.

#### TS55 · `daily_range_exhaustion` — a stock that has used up its range
- **Thesis:** A stock that has already travelled well beyond its normal daily range by midday, without news, has exhausted the order that drove it, and intraday traders take profits. The afternoon retraces part of the move.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** session high and low to 12:30; 20-day average true range; no-news flag.
- **Rule:** At 12:30, if (high − low) > 1.8 × average true range, price is within the extreme 20% of the day's range in the direction of the move, no-news, and the last 30 minutes' volume is below the session's average pace: take the opposite side V3(12:30), exit V3(15:00). β-SPY hedge.
- **Variants:** (a) thresholds 1.5 and 2.5; (b) exit MOC; (c) with news as the control (expected continuation); (d) scale by residual range (net of the market).
- **Costs:** 5-20 trades a day; 5 bp.
- **Predictions:** +10-20 bp. Doubt it if no-news large-range days turn out to have news published later the same day (a leak).
- **Closest known effect:** intraday reversal of extreme movers.
- **Priority:** B — opposite to TS48 on a different subset: here the move is large and volume is fading.

#### TS56 · `climax_volume_reversal` — the day's biggest volume at a new extreme
- **Thesis:** An accelerating move that ends in the highest-volume bar of the day at a new extreme is the last impatient buyers meeting large patient sellers. After such a climax the price falls back.
- **Origin:** new (Wyckoff buying and selling climaxes).
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** 5-minute bars after 10:00.
- **Rule:** A bucket ending at T qualifies if: it makes a new session high; its volume is the largest of the session excluding the first 15 minutes and > 4 × the bucket median; the previous three 5-minute returns are all positive and rising in size; and the bucket closes in the lower half of its own range. Short V3(T), cover V3(T+45); stop above the bucket's high. Mirror for selling climaxes.
- **Variants:** (a) drop the lower-half-close condition; (b) hold to the close; (c) selling climaxes only (capitulation: expected strongest, and no borrow needed); (d) no-news only.
- **Costs:** 10-30 trades a day; 5 bp.
- **Predictions:** +10-20 bp. Doubt it if high-volume new highs continue on average (TS45 says some should: the close-in-lower-half condition is what separates them).
- **Closest known effect:** volume climaxes.
- **Priority:** B — tests whether bar shape plus volume identifies exhaustion.

#### TS57 · `churn_bar_breakout` — heavy volume with no progress
- **Thesis:** Very high volume in a very narrow price range means a large passive order is absorbing everything at that level. When the level finally gives way, the passive order is done and the aggressive side moves the price quickly; if it holds, the aggressors give up and the price turns.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · minutes
- **Instruments and universe:** L300 (enough volume for the ratio to mean something).
- **Inputs and timing:** 5-minute volume and range.
- **Rule:** Churn = two consecutive 5-minute buckets with volume > 3 × median and combined range < 0.5 × the bucket's median range. Mark the churn zone's high and low. Within the next 30 minutes, on the first 1-minute close outside the zone: enter MKT in that direction, exit V3 after 30 minutes.
- **Variants:** (a) at session extremes only; (b) the fade: if price leaves the zone against the prior trend, hold 2 hours; (c) define churn with 1-minute bars; (d) use quote depth (NBBO build) to confirm that one side was repeatedly refilled.
- **Costs:** 10-30 trades a day; 3-4 bp.
- **Predictions:** +3-6 bp. Doubt it if the direction of the break has no relation to the next 30 minutes.
- **Closest known effect:** absorption in order-flow trading; hidden liquidity.
- **Priority:** C — bars are a blunt tool for this; quotes would sharpen it.

#### TS58 · `stock_lunch_drift_fade` — thin midday moves in single stocks
- **Thesis:** As for TS8, in single names: a residual move between 12:00 and 13:30 on below-normal volume and no news is one participant in an empty room, and it reverts when volume returns after 14:00.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** bars 12:00-13:29; residual to SPY; no-news flag.
- **Rule:** At 13:30, e = residual return 12:00-13:30. If |e| > 2 σtod(residual, 12:00-13:30), RVOL(12:00,13:30) < 1 and no-news: take −sign(e), enter V3(13:30), exit V3(15:00).
- **Variants:** (a) exit MOC; (b) RVOL > 2 as the contrast (expected continuation); (c) threshold 1.5 and 3.
- **Costs:** 30-60 trades a day; 4 bp (midday spreads about 2 bp a side).
- **Predictions:** +3-6 bp. Doubt it if the low- and high-volume groups behave alike.
- **Closest known effect:** residual reversal (TS46) restricted to its best window.
- **Priority:** C — a special case of TS46; kept because lunch is where the mechanism should be cleanest.

#### TS59 · `dip_resilience` — stocks that shrug off a market dip
- **Thesis:** When the market drops sharply within the session, stocks that fall much less than their beta implies, or recover first, have buyers waiting. Once the market stabilises these stocks lead; stocks that fell more than beta implies have sellers using any liquidity.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · hours
- **Instruments and universe:** L1000; trigger from SPY.
- **Inputs and timing:** SPY 30-minute return; each stock's return over the same window; β.
- **Rule:** Trigger at T (10:30-14:30) when SPY's last 30-minute return < −2 σtod. For each stock e = its return − β × SPY's over the window, in own residual σ units. Long stocks with e > +1.5, short those with e < −1.5; enter V3(T+15) (after the dip has paused: SPY's last 5-minute return ≥ 0), exit MOC. Dollar-neutral, β-neutral.
- **Variants:** (a) hold 60 minutes; (b) long leg only with SPY hedge; (c) no-news only (so that e is not simply a news reaction); (d) mirror on sharp market rallies (laggards keep lagging).
- **Costs:** 20-40 dip events a year, 50-150 names each; 4-5 bp.
- **Predictions:** +5-10 bp per name on the spread. Doubt it if e reverts (then residuals during dips are noise from stale prices: use a one-bar skip).
- **Closest known effect:** relative strength; residual momentum.
- **Priority:** B — a market-stress trigger makes residuals more informative than usual.

#### TS60 · `ssr_trigger_bounce` — the short-sale price test switches on
- **Thesis:** When a stock falls 10% below its previous close, SEC Rule 201 allows short sales only above the best bid for the rest of that day and the next day. Aggressive short selling is removed exactly when the stock is most oversold, so the fall slows and partly reverses.
- **Origin:** new as a trading rule; the rule's effects are studied in the Rule 201 literature (*from memory*, with mixed findings on price effects).
- **Type · shape · horizon:** reversal · time series · to close
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** previous close adjusted for today's split or dividend; 1-minute lows (the trigger is the first trade at or below 0.90 × previous close; with minute bars, the first bar whose low is at or below it).
- **Rule:** At the first minute T (after 09:35) in which low ≤ 0.90 × previous close and the stock opened above that level: long V3(T+2), exit MOC. β-SPY hedge. Separate no-news from news.
- **Variants:** (a) exit after 60 minutes; (b) hold through the next day's close, when the restriction still applies (expected strongest for no-news drops); (c) stocks that opened already below the trigger (gapped down 10% or more): buy V3(09:35); (d) only names with high short interest or a high recent short-volume ratio (more shorting to remove); (e) the placebo: stocks down 8-9.9% that never trigger.
- **Costs:** 2-10 trades a day, more in stress; 10-20 bp in these names. Needs 20 bp.
- **Predictions:** +20-50 bp to the close for no-news triggers, zero or negative for news triggers. Doubt it if the placebo group bounces as much (then it is ordinary reversal of big losers).
- **Closest known effect:** reversal of extreme intraday losers. Added: a regulatory threshold with a sharp placebo.
- **Priority:** A — a hard-coded change in who may sell, testable against a near-miss control.

#### TS61 · `luld_pause_resumption` — after a trading pause
- **Thesis:** A limit-up-limit-down pause halts a stock for 5 minutes after an extreme move. Pauses without news are mostly liquidity events, and the reopening auction brings in the other side, so the price retraces; pauses with news resume in the direction of the move.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · minutes
- **Instruments and universe:** all 2,000 from 2013 (the plan was phased in during 2013).
- **Inputs and timing:** we have no halt flags. Proxy: a stock that normally trades every minute has no bar for at least 5 consecutive minutes right after a move beyond 5% in under 5 minutes (the band is 5% for the large index names and 10% for other stocks above $3, and doubles in the first 15 and last 25 minutes).
- **Rule:** At the first bar after the gap (T): if no-news: take the side against the pre-pause move, enter MKT(T+1), exit V3 after 30 minutes. With news: follow.
- **Variants:** (a) wait 5 minutes after resumption; (b) up-pauses and down-pauses separately; (c) hold to the close.
- **Costs:** under 1 trade a day outside stress days; 20-50 bp spreads after a pause.
- **Predictions:** +30-80 bp for no-news pauses. Doubt it if the proxy catches mostly news halts (regulatory halts for pending news look the same in bars, and Benzinga's timestamp may come later).
- **Closest known effect:** price discovery around trading halts (Lee, Ready and Seguin 1994, *from memory*).
- **Priority:** C — needs halt data to be done properly (see "Data we lack").

#### TS62 · `squeeze_day_continuation` — a short squeeze feeds on itself during the day
- **Thesis:** In a heavily shorted stock, a sharp morning rise on volume forces shorts to cover through risk limits and margin calls, and covering continues to the close because losses are marked then. The rise reverses over the following days once covering ends.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** stocks with short interest above 15% of float (2018 on), or, before 2018, a 20-day average short-volume ratio in the top decile.
- **Inputs and timing:** short interest (known with its publication lag), short volume (previous session); bars to 11:00.
- **Rule:** At 11:00, if the return since the previous close > +2σd and RVOL(09:30,11:00) > 2.5: long V3(11:00), exit MOC. Then short MOC and cover 3 sessions later MOC (reversal leg). β-SPY hedge.
- **Variants:** (a) continuation leg only; (b) reversal leg only (expected stronger, but needs borrow in hard-to-borrow names); (c) thresholds 3σd; (d) no-news only (a pure squeeze) against news.
- **Costs:** 2-8 trades a day; 10-15 bp, borrow fees on the reversal leg.
- **Predictions:** continuation +20-40 bp, reversal leg +50-100 bp over 3 days. Doubt it if highly shorted stocks continue no more than lightly shorted ones with the same morning move.
- **Closest known effect:** short squeezes; short-interest effects.
- **Priority:** B — a forced-buyer story with a natural control group.

#### TS63 · `opex_strike_pinning` — pinned to the strike on expiry Friday
- **Thesis:** On option expiry days, hedging by holders of long option positions pushes an optionable stock towards the nearest strike in the last hours. Moves away from a nearby strike in the afternoon tend to be pulled back.
- **Origin:** Ni, Pearson and Poteshman (2005, JFE), *from memory*. We lack open interest, but strike grids are known ($1 steps below about $50 for many names, $2.50 or $5 above), so the test uses proximity to grid points.
- **Type · shape · horizon:** reversal · time series · to close
- **Instruments and universe:** L300 on monthly expiry Fridays (and weekly expiries as a variant for L100, where weeklies exist).
- **Inputs and timing:** expiry calendar; price at 14:00; strike grid: multiples of $5 for prices above $50 and $2.50 or $1 below (take $5 and $10 multiples as the safe set).
- **Rule:** At 14:00, K = nearest $5 multiple. If |price − K|/price is between 0.3% and 1.0%: take the side towards K, enter V3(14:00), exit MOC, or with a limit at K. β-SPY hedge.
- **Variants:** (a) decision at 13:00 or 15:00; (b) $10 multiples only for prices above $100; (c) non-expiry Fridays as the placebo; (d) enter only after price has moved away from K during 13:00-14:00.
- **Costs:** 12 days a year × 50-100 names; 3 bp with MOC exit.
- **Predictions:** +3-8 bp towards the strike; zero on placebo Fridays. Doubt it if there is no difference from placebo days.
- **Closest known effect:** option-expiry pinning.
- **Priority:** B — documented mechanism, clean placebo; real open interest would sharpen it.

#### TS64 · `liquidity_drought_reversal` — buy when the market for a stock has dried up
- **Thesis:** After a sharp fall, liquidity in a stock can vanish: spreads widen and each trade moves the price more. The price then includes a discount for illiquidity that disappears within hours as market makers return. Buying when measured illiquidity spikes earns that discount.
- **Origin:** adapted from Nagel (2012) and the liquidity-premium literature, *from memory*; the intraday trigger is new.
- **Type · shape · horizon:** liquidity provision · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** an intraday illiquidity measure per 30 minutes: ILL = sum of |5-minute return| / dollar volume (Amihud form) relative to the same half hour's 20-day median; optionally the Abdi-Ranaldo spread inputs in the 5-minute panel, or quoted spreads from the NBBO build.
- **Rule:** At each half hour 10:30-14:30: if the stock's residual return over the last 60 minutes < −2 σtod, ILL ratio > 3, and no-news: long with a limit at the last trade price (fill if traded through within 5 minutes; else cancel), exit V3 after 90 minutes. β-SPY hedge.
- **Variants:** (a) marketable entry; (b) mirror for up moves (expected weaker); (c) ILL from quoted spreads; (d) exit MOC.
- **Costs:** 10-30 trades a day; the spread is wide by construction (perhaps 5-10 bp a side), hence the limit entry.
- **Predictions:** +15-30 bp. Doubt it if high-ILL falls keep falling (illiquidity as a sign of informed selling).
- **Closest known effect:** returns to liquidity provision in illiquid states.
- **Priority:** B — pays for bearing a risk others avoid; adverse selection is the question.

#### TS65 · `impact_asymmetry_resilience` — which way does the stock move more easily?
- **Thesis:** If, over the morning, a unit of buying volume moves the price up more than a unit of selling volume moves it down, the offer side is thin and the bid side deep: patient buyers are present. The stock should rise in the afternoon as that hidden demand keeps absorbing sellers.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L300.
- **Inputs and timing:** 1-minute bars 09:45-12:30: for up minutes, λ+ = sum of returns / sum of dollar volume; for down minutes, λ− likewise.
- **Rule:** At 12:30, A = log(λ+/λ−), z-scored against the stock's own 60 days. If z > 2: long V3(12:30); if z < −2: short; exit MOC. β-SPY hedge.
- **Variants:** (a) use tick-signed volume per minute from the trade files; (b) exit 14:30; (c) only when the morning return is near zero (asymmetry without a trend: expected cleanest).
- **Costs:** 20-40 trades a day; 3-4 bp.
- **Predictions:** +3-6 bp. Doubt it if A is just a noisy copy of the morning return.
- **Closest known effect:** asymmetric price impact (Kyle's lambda by side).
- **Priority:** C — an original measure with a real chance of being noise.

#### TS66 · `variance_ratio_mode_select` — some stocks trend, some revert
- **Thesis:** Stocks differ persistently in whether their intraday moves trend or revert: it depends on who trades them (momentum-chasing retail and hedgers against dealers with inventory). A stock's recent variance ratio tells which rule fits it.
- **Origin:** new; variance ratios from Lo and MacKinlay (1988).
- **Type · shape · horizon:** other · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** residual 5-minute and 30-minute returns over the previous 20 sessions (10:00-15:30 only): VR = variance(30-minute)/(6 × variance(5-minute)).
- **Rule:** Each day, for stocks with VR in their own top quintile of the cross-section (trending) apply TS42's continuation rule; for the bottom quintile (reverting) apply TS46's reversal rule. Compare with applying each rule to the wrong group.
- **Variants:** (a) lookback 10 or 60 sessions; (b) VR from 1-minute against 15-minute returns; (c) only the reverting group.
- **Costs:** as the underlying rules.
- **Predictions:** each rule earns 2-4 bp more in its matching group. Doubt it if VR does not persist from one 20-day window to the next.
- **Closest known effect:** none specific.
- **Priority:** C — mainly a conditioner; written as a thesis so it gets tested.

---

## Part 4 · Order flow and trade mix

Most rules in this part need **new per-5-minute trade features** streamed from the trade files. One build serves them all. Per security, session and 5-minute bucket (regular hours, continuous trades, price-eligible unless stated):

- `buy_vol`, `sell_vol`: tick-rule signed share volume (the existing `ofi_tick` convention), and the same in dollars;
- `retail_buy_vol`, `retail_sell_vol`, `retail_buy_n`, `retail_sell_n`: sub-penny rule on TRF prints (as the daily fields);
- `trf_vol`: volume reported to a TRF; `lit_vol`: the rest;
- `odd_n`, `odd_vol` (from 2013-12-09), `n_trades`, `mean_size`, `max_size`;
- `block_n`, `block_buy_vol`, `block_sell_vol` (at least 10,000 shares or $200,000; signed by the tick rule against the previous price-eligible trade), and whether each block was on a TRF;
- `iso_buy_vol`, `iso_sell_vol`: volume of trades carrying the intermarket-sweep condition, tick-signed;
- `qct_vol`: volume of trades carrying the qualified-contingent-trade condition (the exact condition codes to be confirmed in Massive's code table).

Each bucket's features are public at the bucket's end.

#### TS67 · `metaorder_persistence_join` — detect a working institutional order and join it
- **Thesis:** A large order is sliced over hours and leaves a footprint: signed flow of the same sign in most 5-minute buckets, volume above normal, and a steady drift. While the footprint continues, so does the drift, because the order's remaining quantity still has to trade.
- **Origin:** new as a rule; based on the metaorder impact literature (Bouchaud, Farmer and Lillo 2009; Tóth et al. 2011, *from memory*).
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** 5-minute `buy_vol`, `sell_vol` (new build), volume, price.
- **Rule:** At T (every 15 minutes, 10:30-14:30), over the last 60 minutes: share of buckets with positive imbalance ≥ 10 of 12; cumulative imbalance/volume > its own 95th percentile for that clock window over 60 days; RVOL > 1.3; price move so far same-signed. Enter V3(T) with the flow. Exit at the first T' where the last 30 minutes' imbalance has the opposite sign, or MOC. β-SPY hedge.
- **Variants:** (a) 8 of 12 buckets; (b) require mean trade size not to have risen (slicing, not blocks); (c) lit-only flow, excluding TRF (retail) prints (expected strongest); (d) time exit after 90 minutes; (e) no-news only.
- **Costs:** 20-50 trades a day; 4-5 bp.
- **Predictions:** +6-12 bp while the flow lasts. Doubt it if expected remaining drift is zero once the footprint is visible (the market already prices the rest of the order, as the square-root impact models suggest it partly does).
- **Closest known effect:** order-flow persistence; metaorder impact.
- **Priority:** A — the core flow thesis of this lens, with an exit tied to the mechanism.

#### TS68 · `flow_price_divergence` — aggressive buying that cannot lift the price
- **Thesis:** When aggressive buyers dominate the tape but the price does not rise, a larger patient seller is supplying them with limit orders. Patient size usually belongs to an institution with a view; when the aggressive buyers tire, the price falls. The price follows the passive side.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** 5-minute signed flow (new build); for a day-level version, the existing `ofi_tick_1530` and return to 15:30.
- **Rule:** At T, over the last 90 minutes: imbalance/volume z-score (own history, same clock window) > +2 and residual return < −0.25 σtod → short V3(T); mirror for selling without a fall → long. Exit V3(T+120) or MOC. β-SPY hedge.
- **Variants:** (a) fit, per stock over 60 days, the expected return given flow (return = λ × imbalance) and trade the residual when it is beyond 2 standard deviations (expected strongest: it scales the divergence properly); (b) lit flow only; (c) the day-level version at 15:30 with `ofi_tick_1530`, MOC exit or next-open exit; (d) hold to the next close.
- **Costs:** 20-40 trades a day; 4-5 bp.
- **Predictions:** +5-10 bp in the direction of price, against the flow. Doubt it if the sign is the reverse (flow leads price with a lag): either sign is tradable, but it must be stable across years.
- **Closest known effect:** none published that I know at this horizon; related to hidden liquidity and to "absorption" in practitioner order-flow analysis.
- **Priority:** A — nobody without tick data for 2,000 names can test this, and the day-level version needs no new build.

#### TS69 · `metaorder_end_reversal` — when the big order stops, part of its impact decays
- **Thesis:** The price impact of a large order is partly temporary. When a long run of one-sided flow stops abruptly, the temporary part decays over the next hour or two.
- **Origin:** adapted from the impact-decay literature (Bouchaud et al.; Bershova and Rakhlin 2013, *from memory*).
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** as TS67.
- **Rule:** A run is detected as in TS67 and lasted at least 90 minutes with a residual price move > 2 σtod. End of run at T: the last 15 minutes' imbalance is within ±0.5 standard deviations of zero and volume has dropped below 0.7 × the run's average pace. Take the side against the run: enter V3(T), exit V3(T+90) or MOC.
- **Variants:** (a) runs that end at the close: fade overnight (MOC to MOO), where the "end" is certain; (b) require a third of the day's volume in the run; (c) no-news only; (d) target a retracement of one third of the run's move with a limit exit.
- **Costs:** 10-30 trades a day; 4 bp.
- **Predictions:** +4-8 bp, a retracement of about a quarter to a third. Doubt it if runs resume more often than they decay.
- **Closest known effect:** impact decay after metaorders.
- **Priority:** B — the natural second half of TS67; variant (a) is clean and cheap.

#### TS70 · `iso_sweep_flow` — intermarket sweeps mark urgent, informed traders
- **Thesis:** An intermarket sweep order takes liquidity on several exchanges at once, paying up for immediacy. Traders use them when they believe the price is about to move. A burst of signed sweep volume therefore predicts the next minutes to hours better than ordinary signed flow.
- **Origin:** adapted from Chakravarty, Jain, Upson and Wood (2012, JFQA), "Clean sweep", *from memory*.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** `iso_buy_vol`, `iso_sell_vol` per 5 minutes (new build; the sweep condition code is on the trade record).
- **Rule:** At T: S = (iso buys − iso sells) over the last 15 minutes / average 15-minute volume for that clock window. If |S| is above its own 99th percentile (60 days) and the sweep share of volume is above twice its norm: position sign(S), enter V3(T), exit V3(T+60). β-SPY hedge.
- **Variants:** (a) hold 15 minutes or to the close; (b) no-news only (informed before news) against after-news sweeps; (c) fade sweeps that occur at the end of a long move (exhaustion); (d) daily aggregate: net sweep flow to 15:30 → overnight and next day.
- **Costs:** 20-50 trades a day; 4-5 bp.
- **Predictions:** +4-8 bp over the hour. Doubt it if sweep flow is no more predictive than total signed flow (ISO use became routine for many algorithms by the late 2010s, which would dilute it).
- **Closest known effect:** informed trading through sweep orders. Added: a threshold rule on a wide universe and recent years.
- **Priority:** B — a distinct information source hiding in the trade conditions.

#### TS71 · `block_print_asymmetry` — block sales are pressure, block buys are information
- **Thesis:** Institutions sell blocks for many reasons (redemptions, rebalancing) but buy blocks mostly on a view. Hence prices recover after block sales and hold or rise after block purchases.
- **Origin:** Kraus and Stoll (1972); Saar (2001), *from memory*. The intraday rule on TRF and lit blocks is new.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000; blocks ≥ max(10,000 shares, $200,000) and ≥ 0.5% of average daily volume.
- **Inputs and timing:** block trades with time, size, tick sign and venue type (new build; a block's time is the SIP time, but **TRF prints may be reported up to 10 seconds late, and some late-reported blocks carry a late or out-of-sequence condition**: exclude those).
- **Rule:** At a block printing below the previous trade price (a sale) by more than 2 × the typical half-spread, no-news: long MKT at the next minute, exit V3 after 60 minutes. At a block printing above (a purchase): long as well, exit MOC (information). β-SPY hedge.
- **Variants:** (a) hold block purchases 3 days; (b) only blocks above 2% of average daily volume; (c) lit against TRF blocks; (d) cumulate the day's net signed block volume to 15:30 and trade MOC to next close.
- **Costs:** 20-60 trades a day; 4-5 bp.
- **Predictions:** after sales +5-10 bp (rebound); after purchases +5-10 bp (drift). Doubt it if the tick rule cannot sign blocks (many print at the midpoint or at an average price): quotes would then be needed.
- **Closest known effect:** block-trade price effects.
- **Priority:** B — old finding, worth re-testing with modern prints.

#### TS72 · `trf_share_move_quality` — who made the move: retail venues or lit markets?
- **Thesis:** Off-exchange volume is mostly retail and other uninformed flow that wholesalers are happy to trade against; informed and urgent institutional orders go to lit exchanges. A price move made while the off-exchange share is unusually high is noise that reverts; a move made on lit volume continues.
- **Origin:** new; the logic follows the segmentation literature (Zhu 2014; Comerton-Forde and Putniņš 2015, *from memory*).
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** `trf_vol` and total volume per 5 minutes (new build); the day-level `trf_volume_share_1530` exists for a 15:30 version.
- **Rule:** At T, for the last 30 minutes: e = residual return, q = TRF share minus its own norm for that clock window (60 days), in standard deviations. If |e| > 2 σtod and q > +1.5: take −sign(e), exit V3(T+60). If |e| > 2 σtod and q < −1.5: take sign(e), exit V3(T+60).
- **Variants:** (a) day-level: at 15:30 with `trf_volume_share_1530` and the day's return, exit MOC or next open; (b) use retail-identified share instead of the TRF share; (c) hold to the close; (d) 2019-2023 only.
- **Costs:** 30-60 trades a day; 4 bp.
- **Predictions:** +4-8 bp for each arm. Doubt it if both arms have the same sign.
- **Closest known effect:** informativeness of lit against dark trading.
- **Priority:** B — a single variable that should flip the sign of a move's follow-through.

#### TS73 · `odd_lot_slicing_signal` — odd lots as the footprint of algorithms
- **Thesis:** Informed algorithmic traders slice orders into odd lots, which were hidden from the tape before December 2013 and are still ignored by many. A rise in the odd-lot share of trades together with one-sided flow marks stealth trading, and the price follows it.
- **Origin:** adapted from O'Hara, Yao and Ye (2014, JF), *from memory*.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000, price above $50 (odd lots matter most in high-priced stocks); 2014-2023.
- **Inputs and timing:** `odd_n`, `n_trades`, signed flow per 5 minutes (new build; odd lots are not price-eligible, so sign them by comparing their price with the last price-eligible trade).
- **Rule:** At T, last 30 minutes: odd-lot share of trades above its own 95th percentile for that window, and odd-lot signed imbalance |z| > 2: position sign(imbalance), enter V3, exit V3(T+60).
- **Variants:** (a) hold to the close; (b) price above $200 only; (c) the day-level `odd_lot_trade_share` as a conditioner (next session); (d) the opposite hypothesis: odd lots are retail fractional-share trades (after 2019) and should be faded.
- **Costs:** 20-40 trades a day; 4-5 bp (high-priced stocks have wider spreads in bp).
- **Predictions:** +3-6 bp before 2019; unclear after retail fractional trading spread. Doubt it if the sign flips around 2019-2020 (which would itself be informative).
- **Closest known effect:** odd-lot informativeness.
- **Priority:** C — the meaning of odd lots changed during the sample.

#### TS74 · `mean_trade_size_arrival` — an institution arrives
- **Thesis:** A sudden rise in average trade size on lit venues, with volume, means a large trader has started working an order in bigger clips. The direction of the flow at that moment predicts the next hours and days.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** `mean_size`, `max_size`, lit volume, signed flow per 5 minutes (new build).
- **Rule:** At T, last 30 minutes: lit mean trade size > 2.5 × its norm for that window, RVOL > 2, signed imbalance |z| > 1.5: position sign(imbalance), enter V3, exit MOC. β-SPY hedge.
- **Variants:** (a) hold 3 days; (b) dollar size instead of shares; (c) combine with TS67's persistence; (d) exclude the first and last 30 minutes.
- **Costs:** 20-40 trades a day; 4-5 bp.
- **Predictions:** +4-8 bp to the close. Doubt it if trade size has no information beyond volume.
- **Closest known effect:** trade size and information (Easley and O'Hara 1987; the stealth-trading results of Barclay and Warner 1993 point the other way, to medium sizes), *from memory*.
- **Priority:** C — the literature disagrees on which sizes are informed.

#### TS75 · `retail_contrarian_follow` — retail buying of dips is mildly right
- **Thesis:** Retail marketable orders are contrarian on average and, across stocks, predict returns over the next days. A stock falling intraday while retail buys it heavily is being supplied with liquidity by retail investors, and they are paid for it.
- **Origin:** Boehmer, Jones, Zhang and Zhang (2021), *checked*; Kaniel, Saar and Titman (2008), Kelley and Tetlock (2013), *from memory*. The intraday trigger is new.
- **Type · shape · horizon:** flow · time series · days
- **Instruments and universe:** all 2,000 with tick features.
- **Inputs and timing:** `retail_oib_1530`, `retail_buy_volume_1530`, `retail_sell_volume_1530` (existing, usable at 15:30), return to 15:30.
- **Rule:** At 15:30: z = `retail_oib_1530` against the stock's own 60-day history; if z > 2, retail volume share is above its norm and the day's residual return to 15:30 < −1 σd: long MOC, hold 5 sessions, exit MOC. Mirror: retail selling into a rally → short.
- **Variants:** (a) hold 1 day or overnight only; (b) trade counts instead of volume; (c) cross-sectional rank instead of own-history z; (d) long side only; (e) exclude 2020-2021.
- **Costs:** 20-50 new positions a day; 2-3 bp with auction entry and exit.
- **Predictions:** +10-20 bp over 5 days. Doubt it if the effect is concentrated in the smallest names with the widest spreads (then it is a spread proxy).
- **Closest known effect:** retail order imbalance. Added: same-day use of the 15:30 field, conditioned on the day's move.
- **Priority:** B — a published effect with an entry one day earlier than the paper could use.

#### TS76 · `retail_herding_spike_fade` — a retail buying frenzy marks a local top
- **Thesis:** When retail buying in a stock explodes relative to its own history while the price spikes, attention-driven buyers are herding. Such episodes are followed by negative returns over the next days as the attention fades and no new buyers come.
- **Origin:** adapted from Barber, Huang, Odean and Schwarz (2022, JF), "Attention-induced trading and returns: evidence from Robinhood users", *from memory*. They used Robinhood holdings; the sub-penny retail flow at 15:30 is a wider and timelier proxy.
- **Type · shape · horizon:** reversal · time series · days
- **Instruments and universe:** all 2,000 with tick features; mostly mid and small caps.
- **Inputs and timing:** `retail_buy_volume_1530`, `retail_volume_share_1530`-type fields, return to 15:30 (existing fields).
- **Rule:** At 15:30: retail buy volume > 5 × its 60-day median for the 09:30-15:30 window, `retail_oib_1530` > 0, and return since the previous close > +2 σd: short MOC, cover 5 sessions later MOC. β-SPY hedge.
- **Variants:** (a) cover after 1, 3, 10 sessions; (b) thresholds 3× and 10×; (c) wait one day and short only if the next day closes below its open; (d) exclude names with short interest above 20% of float (squeeze risk); (e) no-news spikes against news spikes.
- **Costs:** 5-20 new shorts a day; 3 bp plus borrow (these names can be expensive to borrow).
- **Predictions:** short profit +50-150 bp over 5 days, with squeeze tails. Stronger in 2020-2021 but should exist before. Doubt it if the result is absent outside 2020-2021.
- **Closest known effect:** attention-induced reversal. Added: flow-based detection across the whole universe.
- **Priority:** A — large predicted size, existing fields, a mechanism documented with independent data.

#### TS77 · `retail_oib_1530_into_close` — retail flow and the last half hour
- **Thesis:** Retail orders are internalised by wholesalers, who end the day holding the opposite inventory and reduce it before or at the close. Heavy net retail buying through the day therefore means wholesaler buying (to cover their short inventory) late in the session and at the auction.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · to close
- **Instruments and universe:** all 2,000 with tick features.
- **Inputs and timing:** `retail_oib_1530` and retail dollar volume to 15:30 as a share of the stock's average daily dollar volume (existing fields).
- **Rule:** At 15:30: N = (retail buys − retail sells to 15:30) in dollars / 20-day average daily dollar volume. If |N| is in its own top 2% (60 days): position sign(N), enter V3(15:30), exit MOC.
- **Variants:** (a) the opposite hypothesis: wholesalers hedge at once, so nothing is left for the close, and the trade is to fade retail overnight (MOC to MOO); (b) hold overnight in the same direction; (c) only names with a high retail share; (d) cross-sectional rank.
- **Costs:** 20-40 trades a day; 3 bp.
- **Predictions:** +2-5 bp to the close; low confidence in the sign. Doubt it if the sign differs across years with no pattern.
- **Closest known effect:** wholesaler inventory management (little published).
- **Priority:** B — speculative story, but the fields exist and the window is cheap.

#### TS78 · `late_flow_into_close` — the 15:00-15:30 signed flow carries into the close
- **Thesis:** Orders that must finish today become aggressive after 15:00. One-sided signed flow in 15:00-15:30 shows there is quantity left to trade, and the remainder goes into the last half hour and the closing auction.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · to close
- **Instruments and universe:** L1000 now; all 2,000 when tick features are complete.
- **Inputs and timing:** `ofi_tick_1500_1530` (existing, usable at 15:30); volume 15:00-15:30 from bars.
- **Rule:** At 15:30: z = `ofi_tick_1500_1530` against own 60-day history; if |z| > 2 and RVOL(15:00,15:30) > 1.3: position sign(z), enter V3(15:30), exit MOC. β-SPY hedge.
- **Variants:** (a) require `ofi_tick_1530` (whole day) to agree (a day-long order: expected strongest); (b) condition on the 15:00-15:30 price move being small (flow not yet in the price); (c) cross-sectional top and bottom 5%; (d) then fade overnight (reverse at MOC, exit MOO).
- **Costs:** 30-60 trades a day; 3 bp.
- **Predictions:** +3-6 bp. Doubt it if the last half hour reverses the 15:00-15:30 flow (liquidity providers leaning against it).
- **Closest known effect:** end-of-day order-flow persistence.
- **Priority:** A — an existing same-day field, the tightest spreads of the day and an auction exit.

#### TS79 · `day_flow_price_gap_at_1530` — the day's flow that the price has not followed
- **Thesis:** TS68 at the daily scale: by 15:30, if the day's signed flow is strongly one way and the price has not moved accordingly, the passive side is the stronger hand, and the price moves its way into the close and the next day.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · overnight
- **Instruments and universe:** L1000.
- **Inputs and timing:** `ofi_tick_1530`, return open to 15:30 (`last_1530`), existing fields.
- **Rule:** Per stock, from the previous 60 sessions, fit return(open to 15:30) = a + λ × `ofi_tick_1530`. At 15:30, u = today's residual in its standard deviations. If u < −2 (price weaker than flow implies): short MOC, cover MOO; if u > +2: long MOC, sell MOO. β-SPY hedge.
- **Variants:** (a) enter V3(15:30) and exit MOC (the intraday leg); (b) hold to the next close; (c) the reverse sign as the competing hypothesis (flow is right, price catches up); (d) no-news only.
- **Costs:** 30-60 trades a day; 2 bp with auctions.
- **Predictions:** +4-8 bp overnight in the direction of the price residual. Doubt it if the sign is unstable across years.
- **Closest known effect:** none published that I know.
- **Priority:** B — no new data needed; a quick first look at the divergence idea.

#### TS80 · `qct_print_surge` — option-linked stock prints as a tell
- **Thesis:** Qualified contingent trades are stock legs of option packages. A surge in such volume means large option positions are being opened with stock hedges. Big option trades precede volatility and, when the stock leg is signed, show which way the option buyer leans (a stock sale hedges a call purchase).
- **Origin:** new. Informed option trading is from Pan and Poteshman (2006), Easley, O'Hara and Srinivas (1998), *from memory*; using the tape's contingent-trade flag as a stand-in for option data is my own idea.
- **Type · shape · horizon:** other · time series · days
- **Instruments and universe:** L1000 (optionable names).
- **Inputs and timing:** `qct_vol` per 5 minutes and its tick sign (new build; condition code to confirm).
- **Rule:** At 15:30: Q = contingent-trade volume today / its 60-day median. If Q > 10 and the signed contingent volume is mostly sales (below the last trade): long MOC (the option side is likely call buying or put selling), hold 3 sessions; mostly purchases: short MOC. Separately, a non-directional use: Q > 10 as a volatility flag for the next 3 days (a conditioner for breakout rules).
- **Variants:** (a) intraday: enter 15 minutes after the surge, exit MOC; (b) only when no earnings are due within 5 days (otherwise it is routine event hedging); (c) the reverse sign.
- **Costs:** 5-20 trades a day; 3 bp.
- **Predictions:** +10-20 bp over 3 days if the sign logic is right; low confidence. Doubt it if contingent prints are dominated by dividend and conversion arbitrage (then the sign carries nothing).
- **Closest known effect:** option volume predicting stock returns.
- **Priority:** C — wild; partly replaces option data we lack.

#### TS81 · `ofi_minute_momentum` — next-minute prediction from signed flow
- **Thesis:** Signed order flow is positively autocorrelated at the scale of minutes, and prices respond to flow, so the last minutes' imbalance predicts the next minute's return. The effect is known and small, below the spread for marketable orders.
- **Origin:** Chordia, Roll and Subrahmanyam (2005, 2008), *from memory*.
- **Type · shape · horizon:** flow · time series · minutes
- **Instruments and universe:** L100 and SPY/QQQ, where the spread is 1 bp or less.
- **Inputs and timing:** 1-minute signed flow (a finer build than the 5-minute one).
- **Rule:** Each minute, I = signed volume of the last 3 minutes / average 3-minute volume. If |I| > its 97.5th percentile: position sign(I) for 5 minutes. Entry with a limit at the near touch (join the bid when buying), fill if a later trade prints through the limit within 1 minute; exit V3.
- **Variants:** (a) marketable entry (expected to lose after costs; the benchmark); (b) use it only to time entries and exits of other rules (see "Execution ideas"); (c) 10-minute hold.
- **Costs:** hundreds of trades a day; needs under 1 bp a side: only passive fills can work.
- **Predictions:** +0.5-1.5 bp gross per trade; not profitable alone with marketable orders. What it would need: passive fills on at least half of entries without adverse selection, which is the opposite of when the signal fires. Doubt it entirely as a stand-alone strategy.
- **Closest known effect:** order imbalance and short-horizon returns.
- **Priority:** C — written down as the frequent-trading idea; valuable as an execution timer.

#### TS82 · `queue_imbalance_tilt` — the quote's size imbalance predicts the next tick
- **Thesis:** In stocks whose spread is one tick, the next price change is strongly predicted by the sizes at the best bid and offer: a large bid and small offer means the offer is about to be taken out. It is the best-documented very-short-horizon predictor.
- **Origin:** Cont, Kukanov and Stoikov (2014); Gould and Bonart (2016), *from memory*.
- **Type · shape · horizon:** flow · time series · minutes
- **Instruments and universe:** tick-constrained names in L300 (price under about $30 with a one-cent spread most of the time) and SPY, QQQ, IWM, XLF.
- **Inputs and timing:** **needs the NBBO build:** bid and ask size and price sampled each second, or averaged per minute.
- **Rule:** Each minute T: QI = time-weighted (bid size − ask size)/(bid size + ask size) over the last 60 seconds. If QI > 0.6 for two consecutive minutes: buy with a limit at the bid (fill judged by trades through the bid, or at the bid after the displayed size has traded), exit V3 after 5 minutes or with a limit at the offer. Mirror.
- **Variants:** (a) as an execution timer only (when a rule wants to buy, wait up to 2 minutes for QI ≥ 0); (b) multi-minute persistence of QI as a 30-minute predictor (expected weak); (c) marketable entry as the benchmark.
- **Costs:** frequent; the edge is a fraction of a tick, so only passive entry works. In a $20 stock one tick is 5 bp, so capturing even a third of a tick clears fees.
- **Predictions:** +1-2 bp per trade with passive fills in tick-constrained names. Doubt it if realistic queue position (we would be last in the queue) removes all fills that are not adverse.
- **Closest known effect:** order-flow imbalance at the quote.
- **Priority:** B — worth the quote build mainly because variant (a) lowers the cost of every other rule.

#### TS83 · `spread_widening_alert` — market makers step back before a move
- **Thesis:** Market makers widen quotes and cut size when they sense informed flow, often before the price has moved. An abnormal widening without news predicts a volatility burst, and the side on which depth disappears shows the direction.
- **Origin:** new as a rule; spread behaviour before announcements is in Lee, Mucklow and Ready (1993), *from memory*.
- **Type · shape · horizon:** other · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** **needs the NBBO build:** per minute, time-weighted quoted spread, bid depth, ask depth.
- **Rule:** At T: spread over the last 10 minutes > 2.5 × its norm for that clock window, price change over those minutes < 1 σ, no-news. Direction = side with the larger fall in depth (ask depth collapses → long). Enter with a limit at the midpoint (fill if a trade prints at or through it within 3 minutes), exit V3 after 60 minutes.
- **Variants:** (a) non-directional: use as a filter that switches off all fade rules in the name for 2 hours (expected most useful); (b) hold to the close; (c) before scheduled earnings as a control.
- **Costs:** 10-30 trades a day; the spread is wide at entry, so passive entry is required.
- **Predictions:** direction right 53-55% of the time, +5-10 bp. Doubt it if widening is mostly a mechanical response to past volatility.
- **Closest known effect:** adverse-selection signals in quotes.
- **Priority:** C — expensive build, uncertain direction; its filter use may still justify it.

#### TS84 · `high_volume_morning_premium` — a volume shock without a price move
- **Thesis:** A stock that trades several times its normal volume in the first hour without a large price change has become visible to more investors. Visibility widens the set of potential buyers (who can buy anything) more than sellers (who must own it), and the price rises over the following days.
- **Origin:** adapted from Gervais, Kaniel and Mingelgrin (2001, JF), "The high-volume return premium", *from memory*. They formed portfolios the next day; we enter the same morning.
- **Type · shape · horizon:** other · time series · days
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** RVOL(09:30,10:30); residual return to 10:30; no earnings today.
- **Rule:** At 10:30: RVOL(09:30,10:30) > 4, |residual return since the previous close| < 1 σd, not an earnings day, not an index-rebalance day: long V3(10:30), hold 5 sessions, exit MOC. β-SPY hedge.
- **Variants:** (a) hold 1, 10, 20 sessions; (b) enter MOC instead (tests the value of the early entry); (c) RVOL > 3 or 6; (d) allow any price move, signed (volume shocks with a rise against with a fall).
- **Costs:** 10-30 new positions a day; 5 bp over a 5-day hold.
- **Predictions:** +20-40 bp over 5 days. Doubt it if the premium is gone after 2012 in large caps (visibility is no longer scarce).
- **Closest known effect:** high-volume return premium.
- **Priority:** B — slow, cheap, and different from everything else here.

---

## Part 5 · The close, the night and the next morning

#### TS85 · `stock_rest_of_day_to_close` — single-stock hedging pressure into the close
- **Thesis:** TS2 in single names: stocks with large option markets and leveraged single-stock or sector products see hedgers trade in the direction of a large daily move before the close. In addition, funds facing same-day flows trade their winners and losers at the close.
- **Origin:** adapted from Baltussen et al. (2021), *checked*.
- **Type · shape · horizon:** momentum · time series · to close
- **Instruments and universe:** L300.
- **Inputs and timing:** return previous close to 15:30; residual to SPY.
- **Rule:** At 15:30: z = residual day return/σd(residual). If |z| > 2: position sign(z), enter V3(15:30), exit MOC; β-SPY hedge.
- **Variants:** (a) total rather than residual return; (b) no-news only (flows, not information) against news days; (c) thresholds 1.5 and 3; (d) top 50 names by dollar volume only (largest option markets).
- **Costs:** 10-30 trades a day; 3 bp.
- **Predictions:** +3-6 bp. Competes directly with TS86 (retail-heavy names revert); the split by retail share is the test. Doubt it if the pooled effect is zero and no split separates it.
- **Closest known effect:** market intraday momentum.
- **Priority:** B — the stock-level form is less certain than the index one.

#### TS86 · `retail_day_trader_unwind` — day traders must be flat by the close
- **Thesis:** In stocks where retail and day-trading activity is a large share of today's volume, the day's momentum buyers do not hold overnight. Their exits in the last half hour push an intraday winner down; in institution-dominated names there is no such unwind.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · to close
- **Instruments and universe:** all 2,000 with tick features; price above $5.
- **Inputs and timing:** `retail_volume_share` to 15:30 (from the `_1530` retail fields and `volume_1530`), its own 60-day norm; return open to 15:30; RVOL of the day.
- **Rule:** At 15:30: retail share today > own norm + 2 standard deviations, RVOL(09:30,15:30) > 2, return open to 15:30 > +2 σd: short V3(15:30), cover MOC. Mirror for intraday losers (weaker: retail is long-biased).
- **Variants:** (a) entry at 15:00; (b) cover at the next open (adds the overnight leg); (c) price under $20 only; (d) use the odd-lot trade share to 15:30 as a second retail marker.
- **Costs:** 5-20 trades a day; 5-8 bp in these names; borrow intraday is rarely a problem (no overnight short).
- **Predictions:** short profit +8-15 bp. Doubt it if high-retail winners keep rising into the close (momentum ignition wins).
- **Closest known effect:** none published that I know.
- **Priority:** B — a sharp cross-condition against TS85.

#### TS87 · `short_cover_into_close` — short sellers reduce before the night
- **Thesis:** Short positions cost more overnight (lending fees accrue, margin is higher, gap risk is unhedged), so intraday short sellers and arbitrageurs cut positions before the close. Heavily shorted stocks therefore tend to rise in the last half hour, most on days when they were shorted heavily.
- **Origin:** Bogousslavsky (2021, JFE), *checked* (a mispricing factor does poorly at the end of the day). The single-stock rule with short-volume data is new.
- **Type · shape · horizon:** flow · time series · to close
- **Instruments and universe:** L1000 names in the top decile of short interest/float (2018 on), or of the 5-day average short-volume ratio (earlier years).
- **Inputs and timing:** short interest (publication lag), daily short volume (previous session), return to 15:30.
- **Rule:** At 15:30: for qualifying names, if the return open to 15:30 < −1 σd (shorts are winning today and have gains to lock): long V3(15:30), exit MOC; β-SPY hedge.
- **Variants:** (a) all days, without the return condition; (b) days when the stock is up (losing shorts cover: a squeeze into the close); (c) entry 15:00; (d) then short MOC and cover MOO (the overnight leg of the same paper: overpriced stocks do well overnight? test both signs).
- **Costs:** 30-80 trades a day; 3-4 bp.
- **Predictions:** +2-5 bp. Doubt it if highly shorted names show no last-half-hour difference from matched low-short names.
- **Closest known effect:** end-of-day behaviour of mispricing factors.
- **Priority:** B — a published aggregate pattern turned into a triggered rule.

#### TS88 · `limit_on_close_provision` — provide liquidity in the closing auction
- **Thesis:** Closing-auction imbalances from index funds and ETFs push the closing price away from where the stock was trading minutes earlier, and the dislocation reverts by the next morning. A limit-on-close order placed away from the 15:40 price fills only when the auction is dislocated, and costs no spread.
- **Origin:** new as a conditional-order design; closing price pressure is in Bogousslavsky and Muravyev (2023, "Who trades at the close?") and Cushing and Madhavan (2000), *from memory*.
- **Type · shape · horizon:** liquidity provision · time series · overnight
- **Instruments and universe:** L1000 without news since 15:00.
- **Inputs and timing:** price at 15:39 (P); σtod(15:40, close) per stock; SPY price at 15:39.
- **Rule:** At 15:40 place LOC buy at P × (1 − 2.5σ) and LOC sell at P × (1 + 2.5σ), σ = the stock's median absolute 15:40-to-close return. The limits cannot be adjusted for the market's move after 15:40, so fills on days when SPY moved more than 1 σ in the same direction after 15:40 are flagged (and hedged after hours in SPY in a variant). If filled, exit MOO next session.
- **Variants:** (a) limits at 2σ and 3.5σ; (b) exit at 10:00 V3 or with LOO at P; (c) buy side only; (d) only on index-event days (month end, quad witching, MSCI and Russell rebalance), when uninformed imbalances are largest (expected strongest); (e) only stocks with a high typical closing-auction share.
- **Costs:** fills on about 1% of names a day; 2 bp with both auctions.
- **Predictions:** +15-30 bp per fill overnight after removing the market's move. Doubt it if fills coincide with after-close news (earnings released at 16:01 are unrelated, but leaks before the close are not): compare fills on earnings evenings with others.
- **Closest known effect:** closing-auction price pressure and its reversal.
- **Priority:** A — entry and signal in one order, and both legs at the cheapest venue.

#### TS89 · `closing_auction_dislocation_reversal` — the auction price against the last trades
- **Thesis:** The same effect measured after the fact: when the official close differs from the volume-weighted price of the last continuous minutes by much more than usual, the difference is auction pressure and reverts by the next day.
- **Origin:** adapted from Bogousslavsky and Muravyev (2023), *from memory*.
- **Type · shape · horizon:** reversal · time series · overnight
- **Instruments and universe:** L1000; NYSE names through `close_auction_price`, Nasdaq through the 16:00 bar or the same field.
- **Inputs and timing:** `close_auction_price`, `close_auction_volume`, `close_auction_share`, and the VWAP of 15:55-15:59 from minute bars. The card says these are "known the next session"; physically they are public seconds after 16:00, so an after-hours entry is legitimate if the build exposes them at 16:05.
- **Rule:** d = close auction price / VWAP(15:55-15:59) − 1, in units of its own 60-day standard deviation. If |d| > 3 and the auction volume is above its norm: take −sign(d). Entry (main): after hours V3(16:05-16:15) where volume allows (L300), exit MOO. Entry (fallback): MOO next day, exit V3(10:30).
- **Variants:** (a) exit MOC next day; (b) weight by `close_auction_share`; (c) exclude earnings evenings; (d) index-event days only; (e) measure d against the 15:50 price (the full move since the imbalance feed began).
- **Costs:** 10-30 trades a day; after-hours spreads are wide (10-20 bp in L300), the fallback costs 4-5 bp.
- **Predictions:** about half of d reverts by the open (so the after-hours entry earns it and the fallback mostly does not), the rest by midday. Doubt it if the reversal is complete within the first after-hours minutes.
- **Closest known effect:** closing price reversal.
- **Priority:** A — measures how much of TS88's edge is reachable without resting orders.

#### TS90 · `intraday_loser_overnight_bounce` — the night repairs the day
- **Thesis:** Intraday and overnight returns of the same stock are negatively related: stocks pushed down during the day by institutional selling recover overnight when that selling stops and retail and overseas buyers set the opening price.
- **Origin:** Lou, Polk and Skouras (2019, JFE), "A tug of war", *from memory*; the intraday-loser trigger with auction execution is new.
- **Type · shape · horizon:** reversal · time series · overnight
- **Instruments and universe:** L1000.
- **Inputs and timing:** open, price at 15:39; no-news flag for the day; β.
- **Rule:** At 15:40: e = residual return open to 15:39 in σtod units. If e < −2.5 and no-news all day: long MOC, sell MOO. Mirror: e > +2.5 → short MOC, cover MOO. β-SPY hedge at the same auctions.
- **Variants:** (a) long side only (expected strongest); (b) exit 10:00; (c) with news as the control (expected continuation overnight: post-news drift); (d) rank cross-sectionally (bottom and top 2%); (e) require that the stock closed near its low (a selling day to the end).
- **Costs:** 20-50 trades a day; 2 bp.
- **Predictions:** +8-15 bp per trade on the long side, +3-6 bp on the short side. Doubt it if the bounce only appears after the open (then it is TS96).
- **Closest known effect:** overnight-intraday reversal.
- **Priority:** A — both legs in auctions, a strong published regularity, many events.

#### TS91 · `strong_close_overnight_continuation` — a close at the high on volume
- **Thesis:** A stock finishing at its day's high on heavy volume, after a wide-range up day, has unfilled demand. Those who missed it place orders overnight, so the next open is higher; the excess then fades during the day.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · overnight
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** bars to 15:39: session high and low, RVOL(09:30,15:40), return since the previous close.
- **Rule:** At 15:40: price within the top 5% of the session's range, return > +2 σd, RVOL > 2: long MOC, sell MOO. Then (second leg) short MOO, cover MOC if the gap is positive.
- **Variants:** (a) first leg only; (b) news days against no-news days (with news: hold through the next close instead of reversing); (c) price above SVWAP by 2 standard deviations instead of the range condition; (d) mirror for weak closes (short MOC, cover MOO).
- **Costs:** 10-30 trades a day; 2 bp per leg.
- **Predictions:** first leg +8-15 bp; second leg +5-10 bp. This is the opposite prediction to TS90's short side: TS90 fades no-news winners, TS91 follows high-volume closers. The volume and close-location conditions separate them. Doubt it if neither condition changes the overnight sign.
- **Closest known effect:** overnight momentum (Lou et al.).
- **Priority:** B — tests which intraday winners continue overnight.

#### TS92 · `overnight_persistence` — stocks with a habit of rising overnight
- **Thesis:** Each stock has a clientele that tends to trade it at the open or overnight and another that trades it during the day. Their pressures persist for months: stocks that have earned their returns overnight keep doing so, and keep giving it back during the day.
- **Origin:** Lou, Polk and Skouras (2019), *from memory*; the time-series, auction-to-auction form is theirs in spirit.
- **Type · shape · horizon:** other · time series · overnight
- **Instruments and universe:** all 2,000 and the ETFs.
- **Inputs and timing:** daily overnight (previous close to open) and intraday (open to close) returns over the previous 60 sessions, with open = `open_auction_price` where it exists.
- **Rule:** Each day at 15:40: D = mean overnight return − mean intraday return over the last 60 sessions, divided by its standard error. If D > 2: long MOC, sell MOO, every night while D > 1. If D < −2: short MOC, cover MOO. β-SPY hedge at the same auctions.
- **Variants:** (a) lookback 20, 120, 250 sessions; (b) cross-sectional deciles of the mean overnight return; (c) long side only; (d) skip earnings nights; (e) sector ETFs.
- **Costs:** 100-300 positions a night; 2 bp a night is the hurdle: the mean overnight edge must exceed it.
- **Predictions:** +3-6 bp a night for the long group. Doubt it if the edge is under 2 bp or lives in stocks whose open price is noisy (bid-ask bounce at the open would create a false overnight-intraday reversal: use the auction price, not the first trade).
- **Closest known effect:** persistence of overnight and intraday return components.
- **Priority:** A — the strongest published overnight regularity, executable entirely in auctions.

#### TS93 · `intraday_persistence` — stocks that rise during the day keep rising during the day
- **Thesis:** The other half of the tug of war: a stock bought persistently by institutions during trading hours shows positive open-to-close returns day after day, while its overnight returns are flat or negative.
- **Origin:** Lou, Polk and Skouras (2019), *from memory*.
- **Type · shape · horizon:** other · time series · to close
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** as TS92.
- **Rule:** At 09:25: I = mean intraday return over the last 60 sessions / its standard error. If I > 2: long MOO, sell MOC. If I < −2: short MOO, cover MOC. β-SPY hedge.
- **Variants:** (a) enter V3(09:45) to avoid the open's noise; (b) lookbacks 20 and 120; (c) only when today's gap is against the intraday habit (a better entry: expected strongest); (d) rank cross-sectionally.
- **Costs:** 100-300 positions a day; 2 bp.
- **Predictions:** +3-5 bp a day. Doubt it for the same reason as TS92 (open-price noise).
- **Closest known effect:** as TS92.
- **Priority:** B — the same evidence, but daytime holding carries more risk per unit of edge.

#### TS94 · `beta_night_day` — high-beta stocks earn their premium at night
- **Thesis:** The market's risk premium has been earned overnight, and high-beta stocks earn more of it then, while during the day high-beta stocks underperform (the security market line slopes up at night and down by day).
- **Origin:** Hendershott, Livdan and Rösch (2020, JFE), "Asset pricing: a tale of night and day", *from memory*.
- **Type · shape · horizon:** other · cross-sectional · overnight
- **Instruments and universe:** L1000.
- **Inputs and timing:** β from the daily library (previous session).
- **Rule:** Each day: at MOC go long the top β quintile and short the bottom quintile (dollar-neutral, so net β positive), close MOO. At MOO take the reverse position, close MOC.
- **Variants:** (a) night leg only; (b) β-neutral weights (tests whether it is more than the market's own night-day pattern); (c) conditional on the previous VIX; (d) long high-β overnight hedged with SPY.
- **Costs:** two full turnovers a day at 2 bp each: needs more than 2 bp per leg per day.
- **Predictions:** +3-5 bp per leg. Doubt it if the β-neutral version earns nothing (then it is TS4 in disguise).
- **Closest known effect:** the night-day security market line.
- **Priority:** B — a published sorting variable for the overnight premium; turnover is the issue.

#### TS95 · `reversal_leg_timing` — when does daily reversal pay: at night or by day?
- **Thesis:** The 5-day reversal effect is compensation for liquidity provision. If the pressure comes from institutions selling during the day, losers should recover overnight and at the open; if it comes from retail panic at the open, they recover intraday. Knowing which leg pays halves the holding risk.
- **Origin:** new as a decomposition; short-term reversal from Lehmann (1990) and Jegadeesh (1990).
- **Type · shape · horizon:** reversal · cross-sectional · overnight
- **Instruments and universe:** L1000.
- **Inputs and timing:** residual 5-day return through yesterday's close (daily library); for the same-day version, through today's 15:39 price.
- **Rule:** Each day rank on the 5-day industry-adjusted return (to 15:39 today). Long the bottom decile, short the top decile. Leg N: enter MOC, exit MOO. Leg D: enter MOO next day, exit MOC. Report both.
- **Variants:** (a) 1-day and 3-day formation; (b) losers only; (c) split losers by whether their loss was made overnight or intraday (expected: intraday losses recover overnight, overnight losses recover intraday); (d) no-news losers only.
- **Costs:** about 20% of the universe twice a day at 2 bp.
- **Predictions:** leg N earns most of the reversal for intraday-made losses (+5-8 bp a night). Doubt it if the two legs are equal.
- **Closest known effect:** short-term reversal.
- **Priority:** B — tells the daily book when to hold its reversal positions.

#### TS96 · `capitulation_morning_after` — the forced-selling open and the bounce after it
- **Thesis:** After a stock collapses on heavy volume and closes at its low, holders with margin calls and funds with stop rules sell at the next open. That last wave ends within the first half hour, and the stock bounces from there.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · hours
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** yesterday's daily bar (return, volume, close location); today's bars to 10:00.
- **Rule:** Yesterday: return < −3 σd, volume > 3 × median, close in the lowest 10% of the range. Today at 10:00: if price(10:00) < yesterday's close and the 09:45-10:00 return ≥ 0 (selling has paused): long V3(10:00), exit MOC; stop at the session low. β-SPY hedge.
- **Variants:** (a) long MOO if the stock gaps down more than 1σ (catch the open's dislocation, as TS27); (b) hold 3 days; (c) split by yesterday's cause: earnings (expected continued drift down: a control), other news, no news (expected strongest bounce); (d) no pause condition.
- **Costs:** 3-10 trades a day; 8-10 bp.
- **Predictions:** +20-40 bp for no-news collapses, negative for earnings collapses. Doubt it if the bounce is no larger than for any 3σ loser entered at the previous close.
- **Closest known effect:** reversal of extreme losers.
- **Priority:** B — tests whether waiting for the forced open improves a known reversal.

#### TS97 · `confirmed_reversal_entry` — buy the oversold stock only once it turns
- **Thesis:** Daily reversal strategies buy falling stocks blindly and are hurt by the ones that keep falling on real news. Waiting for an intraday sign that buyers have returned (the stock reclaims its session VWAP and the previous day's close) gives up a little of the bounce and avoids most of the knives.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · days
- **Instruments and universe:** L1000.
- **Inputs and timing:** 5-day residual return through yesterday; today's bars.
- **Rule:** Candidates: bottom 5% of the 5-day residual return, no earnings in the window. Today, the first time after 10:30 that a 5-minute close is above both SVWAP and yesterday's close: long V3; hold 3 sessions, exit MOC. If no trigger by 15:00, no trade today (stay a candidate tomorrow if still in the bottom 5%).
- **Variants:** (a) the unconditional entry at the previous close as the benchmark; (b) trigger = first 30 minutes positive; (c) exit after 1 or 5 sessions; (d) the same idea for the short side (overbought names that lose their VWAP).
- **Costs:** 20-40 entries a day; 5 bp over 3 days.
- **Predictions:** per-trade return higher than the benchmark's by 10-20 bp, with fewer trades and a smaller left tail. Doubt it if the benchmark's total profit is higher and its tail no worse.
- **Closest known effect:** short-term reversal with intraday timing.
- **Priority:** B — a direct bridge from the intraday data to the daily strategies.

#### TS98 · `time_of_day_periodicity_stock` — the same half hour, day after day
- **Thesis:** Funds that trade the same stocks at the same time on successive days (to spread an order over a week, or because flows arrive on a schedule) make a stock's return in a given half hour predict its return in that half hour on the next days.
- **Origin:** Heston, Korajczyk and Sadka (2010, JF), *checked*: continuation at exact daily multiples for up to 40 days, strongest in the first and last half hours.
- **Type · shape · horizon:** calendar · cross-sectional · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** half-hour returns of the previous 20 sessions; for the last half hour, the 15:30 price to the official close.
- **Rule:** Last half hour: at 15:30, s = mean of the stock's 15:30-to-close return over the last 10 sessions, minus the cross-sectional mean. Long the top decile, short the bottom: enter V3(15:30), exit MOC. First half hour: enter MOO, exit V3(10:00), signal from the last 10 sessions' open-to-10:00 returns.
- **Variants:** (a) lookback 1, 5, 20, 40; (b) stocks whose daily high or low fell in the last half hour on at least 6 of the last 10 sessions; (c) midday half hours with V3 at both ends (expected to fail on costs); (d) weight recent days more.
- **Costs:** 200 names per interval; 3 bp for the last half hour, 5-6 bp for the first.
- **Predictions:** +1.5-3 bp per interval gross in the last half hour: close to costs, so the judgement is on gross with netting against other close-window rules. Doubt it if absent after 2012.
- **Closest known effect:** intraday periodicity.
- **Priority:** B — small per trade but broad, and combinable with every other 15:30 rule at no extra cost.

#### TS99 · `signed_jump_reversal` — yesterday's jumps are overdone
- **Thesis:** Returns that arrive as intraday jumps draw attention and overshoot. Stocks whose recent returns came mostly from positive jumps (high relative signed jump variation, or high realised skewness) underperform over the next days; those with negative jumps outperform.
- **Origin:** Bollerslev, Li and Zhao (2020, JFQA), "Good volatility, bad volatility, and the cross section of stock returns"; Amaya, Christoffersen, Jacobs and Vasquez (2015, JFE) on realised skewness; *from memory*.
- **Type · shape · horizon:** reversal · cross-sectional · days
- **Instruments and universe:** all 2,000.
- **Inputs and timing:** 5-minute returns of the current session to 15:30 and of the previous 4 sessions.
- **Rule:** RSJ = (sum of squared positive 5-minute returns − sum of squared negative ones) / sum of all squared returns, averaged over 5 sessions (today's to 15:30). At 15:40 rank: short the top decile, long the bottom, enter MOC, hold 5 sessions, rebalance a fifth each day. Industry-neutral.
- **Variants:** (a) one-day RSJ, one-day hold; (b) realised skewness instead; (c) jumps defined as 5-minute returns beyond 4 σ5 only; (d) exclude news jumps (expected: no-news jumps revert more); (e) the "intraday maximum" (largest 5-minute return of the week) as a lottery measure.
- **Costs:** 20% of positions turn daily; 2-3 bp.
- **Predictions:** +15-30 bp a week on the spread. Doubt it if it is fully explained by the ordinary 5-day reversal (control for it).
- **Closest known effect:** signed jump variation and realised skewness.
- **Priority:** B — a daily-horizon signal that only intraday data can build.

---

## Part 6 · Passive strategies and long shots

#### TS100 · `tick_constrained_market_making` — earn the spread where the tick is large
- **Thesis:** In liquid stocks priced under about $20, the one-cent tick is 5 bp or more of the price: far above the cost of providing liquidity. Buying at the bid and selling at the offer earns it, if adverse selection can be kept down by quoting only when the short-term signals are neutral or favourable.
- **Origin:** new as a design for this project; tick-size constraints are in O'Hara, Saade and Ye (2019) and Yao and Ye (2018), *from memory*.
- **Type · shape · horizon:** liquidity provision · time series · minutes
- **Instruments and universe:** L1000 names with price $5-20 and a spread of one tick more than 90% of the time (from the NBBO sample).
- **Inputs and timing:** NBBO build (bid, ask, sizes per second or minute) and trades.
- **Rule:** Between 10:00 and 15:30, when no news in the last hour, the last 5-minute |return| < 1 σ5 and (if available) queue imbalance QI ≥ 0: post a buy at the bid. Fill rule (conservative): filled only when a trade prints below the bid price, or when cumulative volume at the bid after posting exceeds the displayed size at posting. After a fill, post the sale at the offer; if not filled within 10 minutes or the bid falls two ticks, exit MKT. Mirror on the offer side.
- **Variants:** (a) without QI (bars and trades only, with the trade-through fill rule); (b) hold limit 5 or 30 minutes; (c) one side only, chosen by a slow signal (e.g. TS37's sign): "lean" market making; (d) ETFs with one-cent spreads and low prices (XLF, GDX, KRE).
- **Costs:** many trades; fees and rebates matter here (a maker rebate of about 0.2 cents a share is 1-4 bp at these prices and is not in the card's cost table).
- **Predictions:** gross capture of 30-50% of the spread (2-4 bp per round trip) after adverse selection. What it needs: honest queue modelling; if we are assumed last in the queue, fills are mostly adverse and the result may be negative. Doubt it if the result flips sign between the optimistic and conservative fill rules.
- **Closest known effect:** liquidity provision in tick-constrained stocks.
- **Priority:** B — the purest liquidity-provision idea; its real value is the fill-simulation machinery it forces us to build.

#### TS101 · `limit_ladder_fade` — resting bids below a calm stock
- **Thesis:** Instead of reacting to a completed move (TS44, TS46), rest buy limits a fixed number of volatility units below the stock's recent average in names with no news. They fill only on sharp dips, at better prices than a marketable reaction can get, and earn the rebound.
- **Origin:** new.
- **Type · shape · horizon:** liquidity provision · time series · hours
- **Instruments and universe:** L1000, no-news, 10:00-15:00.
- **Inputs and timing:** M = VWAP of the last 30 minutes, updated every 5 minutes; σ30 = median absolute residual 30-minute return for the clock window; SPY's move.
- **Rule:** Every 5 minutes set a buy limit at M × (1 + β × SPY's return since M's window midpoint) × (1 − 3 σ30), valid 5 minutes. Fill if a later bar's low is below the limit by at least one cent. Exit: limit sell at M (market-adjusted), or V3 60 minutes after the fill. Cancel all orders in a name for 2 hours after news, and market-wide when SPY's 15-minute move exceeds 2 σ.
- **Variants:** (a) depths 2 and 4 σ30; (b) two rungs (2.5 and 4) with double size on the deeper one; (c) sell-side mirror; (d) no market adjustment of the limit (simpler, more adverse fills on market dips).
- **Costs:** fills on 20-60 names a day; entry earns the spread rather than paying it; exit costs 0-2 bp. About 2 bp round trip.
- **Predictions:** +8-15 bp per fill. Doubt it if fills are concentrated in the minute before news appears, or if the low-based fill rule flatters us (test with "low at least 3 cents below the limit").
- **Closest known effect:** intraday reversal captured passively.
- **Priority:** B — the same edge as TS44/TS46 at half the cost, if the fills are real.

#### TS102 · `opening_spread_capture` — sell immediacy when it is dearest
- **Thesis:** Spreads in the first 15 minutes are two to three times the midday level because market makers fear informed overnight orders. In stocks with no news and no gap, that fear is unfounded, so passive orders there earn the wide spread without the usual adverse selection.
- **Origin:** new.
- **Type · shape · horizon:** liquidity provision · time series · minutes
- **Instruments and universe:** L1000 with |residual gap| < 0.5σ and no news since the previous close.
- **Inputs and timing:** NBBO build for 09:30-10:00, or the bars-only proxy below.
- **Rule (bars proxy):** At 09:32, R = high − low of 09:30-09:31, m = their midpoint. Post a buy at m − R/4 and a sell at m + R/4, valid to 09:45. A fill requires a later bar's low (high) to pass the limit by one cent. After one side fills, exit the position at m with a limit, or V3(09:50).
- **Variants:** (a) with quotes: post at the bid and offer when the quoted spread is above 3 × its midday norm; (b) valid to 10:00; (c) only one side, leaning with TS37-style early flow; (d) ETFs.
- **Costs:** many small trades; all passive.
- **Predictions:** +3-6 bp per round trip. Doubt it if both sides rarely fill and one-sided fills lose (the usual market-making failure).
- **Closest known effect:** intraday spread patterns (McInish and Wood 1992).
- **Priority:** C — needs quotes to be judged fairly.

#### TS103 · `weekend_gap_fade` — Monday's gap is noisier
- **Thesis:** Over a weekend, retail orders accumulate for two extra days and news flow is thin, so Monday's no-news opening gaps contain more order-imbalance noise than other days' and fill more reliably.
- **Origin:** new.
- **Type · shape · horizon:** calendar · time series · hours
- **Instruments and universe:** L1000 and the ETFs.
- **Inputs and timing:** as TS26, on the first session after a weekend or holiday.
- **Rule:** TS26's rule on those sessions only, with the threshold lowered to 1.5σ; compare with the other days.
- **Variants:** (a) after 3-day weekends; (b) ETFs (TS5's fade arm) on Mondays; (c) LOO entry as TS27.
- **Costs:** as TS26.
- **Predictions:** 20-30% more edge per trade than on other days. Doubt it if there is no difference.
- **Closest known effect:** the weekend effect.
- **Priority:** C — a calendar cut of TS26, cheap to add.

#### TS104 · `gap_magnet_fill` — old unfilled gaps pull the price
- **Thesis:** A price gap left open on a recent day marks a zone where no trading occurred, so there are few resting orders in it. When the price re-enters the zone it passes through quickly to the far side.
- **Origin:** new (chart lore).
- **Type · shape · horizon:** other · time series · hours
- **Instruments and universe:** L1000.
- **Inputs and timing:** daily highs and lows of the last 20 sessions (adjusted); a gap zone is [high of day d−1, low of day d] when the latter is higher by more than 1 σd and no later session has traded inside it.
- **Rule:** When a 5-minute bar closes inside an open gap zone from above (below), having started outside: short (long) V3; target the far edge of the zone with a limit; stop at re-exit; time exit MOC.
- **Variants:** (a) gaps from earnings days only (expected to hold as support instead: the opposite trade); (b) zones at least 2 σd wide; (c) hold up to 3 sessions.
- **Costs:** 10-30 trades a day; 4-5 bp.
- **Predictions:** +5-10 bp. Doubt it if entries into the zone are as likely to be rejected as to continue.
- **Closest known effect:** none published.
- **Priority:** C — lore with a liquidity story; low conviction.

#### TS105 · `anchored_vwap_support` — the average cost since the event
- **Thesis:** After a major event (earnings, a large gap), the volume-weighted average price since the event is the average cost of everyone who traded on it. Investors who bought there defend it and those under water sell when the price returns to it, so the first return to that level after a trend tends to bounce.
- **Origin:** new (popularised by practitioners; related to the disposition effect and to Grinblatt and Han 2005, *from memory*).
- **Type · shape · horizon:** other · time series · days
- **Instruments and universe:** L1000.
- **Inputs and timing:** minute bars since the last earnings release (cumulative VWAP from the first regular session after it, built across sessions with split adjustment).
- **Rule:** The stock has been at least 3 σd above its anchored VWAP at some point since the event and at least 10 sessions have passed. On the first day a 5-minute low touches within 0.2% of the anchored VWAP: long with a limit at that level, exit MOC of the third session; stop on a daily close 1 σd below the level.
- **Variants:** (a) mirror from below (resistance); (b) anchor at the 52-week low or high day; (c) exit the same day.
- **Costs:** 5-20 trades a day; 3 bp.
- **Predictions:** +10-20 bp. Doubt it if a placebo level at the same distance from the price does as well.
- **Closest known effect:** capital-gains overhang.
- **Priority:** C — a reference-price idea with a testable placebo.

#### TS106 · `early_close_session_drift` — half days with no one home
- **Thesis:** On early-close sessions volume is a fraction of normal and institutions are absent. The few orders present move prices in one direction with no opposition, so the first hour's direction persists to the 13:00 close, and index products drift up with seasonal retail and pension inflows.
- **Origin:** new; pre-holiday returns are from Ariel (1990), *from memory*.
- **Type · shape · horizon:** calendar · time series · to close
- **Instruments and universe:** SPY, QQQ, IWM; L300 for the stock form.
- **Inputs and timing:** the early-close calendar; bars to 10:30.
- **Rule:** On early-close days: at 10:30, position sign(return since the previous close) in SPY/QQQ/IWM if |return| > 0.5 σtod: enter V3(10:30), exit MOC (13:00). Also the unconditional long: MOO to MOC.
- **Variants:** (a) the session before a holiday (full day) as well; (b) single stocks: residual first-hour move continues to 13:00; (c) fade instead (thin markets overshoot).
- **Costs:** 2-3 sessions a year: the sample is tiny (25-35 events in 2012-2023).
- **Predictions:** +5-10 bp. Doubt it by default: too few events to say much.
- **Closest known effect:** pre-holiday effect.
- **Priority:** C — almost no data; listed for completeness.

---

## Conditioners

Variables that may not predict returns alone but should change how well the rules work. All are known at the stated time.

| # | Variable | How computed, and when known | Expected effect |
|---|---|---|---|
| C1 | **Volatility regime** | previous VIX close and its 1-year percentile; SPY's realised volatility of the first 30 minutes against its 20-day median (10:00) | Trend rules (TS1, TS2, TS6, TS9) stronger when high; index fades (TS5, TS8) stronger when low; single-stock liquidity provision (TS44, TS46, TS64, TS101) pays more when high but with fatter tails |
| C2 | **Trend-day score** | TS24's score at 10:00 (or at 09:25 without first-half-hour inputs) | Switches between breakout rules (TS6, TS7, TS30, TS48, TS49) and fade rules (TS47, TS50, TS55, TS58) |
| C3 | **News state of the name** | minutes since the last Benzinga article, analyst action or 8-K; earnings-day flag | Every reversal rule should be weaker or reversed with fresh news; every continuation rule stronger. Also test "news more than 2 hours old" as a third state |
| C4 | **Market move in the same window** | SPY and sector ETF return over the signal window | Residual moves revert, market-wide moves do not; fills of passive orders during market moves are adverse |
| C5 | **Time of day** | clock | Reversal strongest at midday; momentum strongest in the first and last hour; costs highest before 10:00, lowest after 15:30 |
| C6 | **Relative volume of the day** | RVOL(09:30, now) | High: information, continuation. Low: pressure, reversal |
| C7 | **Trades per unit of volume in the move** | `trades`/`volume` of the signal bars against the bucket norm | Many small trades: algorithmic slicing, continuation. Few large: one order, reversal |
| C8 | **Retail share of today's volume** | `_1530` retail fields at 15:30; per-5-minute retail features (new build) earlier | High: late-day unwinds (TS86), attention reversals (TS29, TS76). Low: institutional persistence (TS37, TS67) |
| C9 | **Off-exchange share today** | `trf_volume_share_1530`, or per-5-minute `trf_vol` | High: moves are noise (TS72) |
| C10 | **Short interest, short-volume ratio, threshold list, Rule 201 state** | daily library; Rule 201 from prices in real time | Squeeze risk for all short-side fades; TS60, TS62, TS87 depend on it; under Rule 201 our own shorts must be passive |
| C11 | **Intraday variance ratio of the name** | TS66's VR over 20 sessions (previous session) | High: momentum rules; low: reversal rules |
| C12 | **Liquidity rank and price level** | 21-day dollar-volume rank, price (previous session) | Costs; tick-constrained names (price under $20) favour passive rules (TS100) |
| C13 | **Day of week and calendar** | Monday or post-holiday, expiry Friday, month and quarter end, index-rebalance days, early closes | Mondays: gap fades (TS103). Expiry: pinning (TS63), weaker close momentum. Rebalance days: auction rules (TS88, TS89) stronger, auction-volume signals (TS28) invalid |
| C14 | **Macro day and time** | scheduled releases at 08:30, 10:00, 14:00 | No fades within 30 minutes after a release; index momentum stronger on these days (Gao et al.) |
| C15 | **Market-wide correlation today** | average pairwise correlation of 5-minute returns across L300 since the open (known at any time) | High: macro-driven day, single-stock residual rules have fewer events but cleaner residuals; index trend rules stronger |
| C16 | **Breadth** | share of L1000 above session VWAP (TS21) | Confirms or contradicts index trend signals |
| C17 | **Market-wide stress count** | number of stocks that triggered Rule 201 today, number down more than 3 σd | Capitulation gauge for TS18, TS22, TS60 |
| C18 | **Overnight-intraday habit of the name** | TS92's D statistic (previous session) | Tilts every MOC-to-MOO and MOO-to-MOC rule |
| C19 | **Frequency of negative daytime reversals** | share of the last 20 sessions with a positive overnight and negative intraday return (Akbas, Boehmer, Jiang and Koch 2022, *from memory*) | A slow tug-of-war gauge: high values mark stocks where daytime sellers are leaning against overnight buyers; should strengthen TS29 and weaken TS93 |
| C20 | **Closing-auction share of the name** | 20-day mean of `close_auction_share` (previous session) | High: more index and ETF ownership, stronger close effects (TS78, TS88, TS89, TS98) |
| C21 | **Earnings season and proximity** | days to and from the stock's own earnings date | Compression before (TS31 invalid), drift after (fades weaker for 3 days) |
| C22 | **Contingent-trade surge** | TS80's Q (new build) | A volatility flag for the next days: breakout rules on, fades off |
| C23 | **Spread and depth state** | NBBO build: quoted spread against its clock-window norm | Wide: passive entry only, fades riskier (TS83) but better paid (TS64) |
| C24 | **Year and market-structure era** | date | Odd lots on the tape from December 2013; NYSE cut-off change in 2019; the retail surge of 2020-2021; closing-auction share rising through the sample. Every flow rule should be read by era |

## Execution ideas

1. **Let the auction be one leg wherever the mechanism allows.** 68 of the 106 main rules use the opening or closing auction for at least one leg. A rule that enters at 15:30 and exits MOC pays about 1.4 bp + 1 bp instead of two spreads. For overnight rules both legs are auctions (about 2 bp in total).
2. **Conditional auction orders as signals.** LOO and LOC orders away from the reference price (TS27, TS88) fill only in the state we want and at the dislocated price. This generalises: any "fade an extreme open or close" rule should be tested in its limit-order form first.
3. **Wait out the first minutes.** Half-spreads fall from 4.5 bp at 09:30-10:00 to 2.7 bp by 10:00-10:30. For rules that fire at the open, test entry at 09:35, 09:45 and 10:00: the edge lost by waiting is often less than the spread saved. The opening auction itself is the exception (1 bp).
4. **Passive entry for fades, marketable entry for momentum.** A fade wants to buy while the price is falling, so a limit at or below the last price is likely to fill and earns the spread; a momentum entry with a limit is filled mostly when the signal was wrong. Judge fills from the trade files: filled if a later trade prints strictly through the limit (conservative), or at the limit after the displayed size has traded (needs quotes).
5. **Limit exits at targets.** Fade rules with a natural target (the session VWAP, the previous close, the pre-move price) should rest a limit there and fall back to a timed VWAP exit.
6. **Short VWAP windows sized to the bucket's volume.** A 1-3 minute VWAP is fine for $1M across many names; for S2000 names cap the order at 5% of the window's typical volume and stretch the window instead of crossing more.
7. **Time entries with very-short-horizon signals.** Once a rule decides to buy within the next few minutes, wait for the last minute's signed flow or the queue imbalance to be neutral or favourable (TS81, TS82 as timers, not strategies). Expected saving: a fraction of the half-spread on every trade in the book.
8. **Net across rules before trading.** Many rules fire at 10:00, 12:30, 15:30 and 15:40. Compute all signals at these clock times, net the positions per stock, and trade the net. TS41, TS78, TS85, TS86, TS87 and TS98 all act at 15:30 on the same names and partly offset.
9. **One market hedge for the whole book.** Compute the book's net β at each decision time and trade SPY (or QQQ, IWM by the book's tilt) once, rather than hedging each trade. SPY's spread is about 0.25 bp a side.
10. **Trade the liquid end first.** For every single-stock rule, report L100, L300, L1000 and S2000 separately: many edges will be larger in bp in S2000 but smaller after costs. Under the owner's rule of judging on gross, keep both and list the cost lever.
11. **Rule 201 and our own shorts.** In a stock under the price test, a short sale cannot hit the bid. Short-side rules must be passive there, or be skipped; the state is known in real time from prices.
12. **Stops are market orders in the worst conditions.** Model every stop with slippage that grows with the bar's range (for instance half the range of the stop bar beyond the stop level), not a fill at the stop price. Rules that survive only with exact stop fills (TS7, TS30) should be read with this in mind.
13. **Maker rebates and fee tiers.** For passive strategies in low-priced names (TS100) the exchange rebate is of the same order as the edge. The card's 0.2 bp fee does not capture this; it should be a parameter.
14. **After-hours entries for close signals.** Signals that only exist at 16:00 (TS89, TS3c) can be entered 16:05-16:15 in the most liquid names and ETFs. Fills must be judged from actual after-hours trades, name by name; assume the full quoted spread.
15. **Avoid crossing twice when the signal flips.** For rules with an "exit when the signal reverses" condition (TS6, TS67), when the opposite signal fires, flip in one order rather than exit and re-enter.

## Data we lack

| Need | What it would improve | What to acquire or build |
|---|---|---|
| **Halt and limit-up-limit-down pause records** | TS61 (properly), TS25 and TS12 (excluding halts and busted trades), every fade rule (a halt for pending news looks like a quiet stock) | Exchange halt histories (Nasdaq Trader and NYSE publish them), or the halt and pause messages in a direct feed |
| **Options data** (open interest by strike, implied volatility, intraday option volume with trade direction) | TS2 and TS85 (real gamma exposure rather than VIX proxies), TS63 (which strike actually pins), TS80 (replace the contingent-print proxy); new ideas: implied-volatility spreads and option order flow as intraday stock signals | OPRA end-of-day open interest and volume at least (OptionMetrics, Cboe DataShop); intraday option trades for the larger project |
| **Index futures (ES, NQ, RTY) and Treasury, crude, gold futures intraday** | Overnight and pre-market index signals (TS14) with real liquidity, settlement-window rules (TS15) measured on the instrument itself, lead-lag between futures and ETFs | CME minute bars (DataMine or a vendor) |
| **Intraday VIX and volatility indices** | An intraday volatility-regime conditioner; divergences between VIX and SPY (VIX not rising on a sell-off as a sign of exhaustion); TS4 conditioned on the intraday VIX change | Cboe minute data for VIX, VIX9D, VVIX; VXX has only daily bars here, adding its minute bars would be a cheap partial substitute |
| **Closing and opening auction imbalance feeds** | TS88 and TS89 could condition on the published imbalance rather than infer it; an explicit "fade the published imbalance after 15:50" rule | NYSE and Nasdaq order-imbalance (NOII) history |
| **Order-book depth and order messages** | TS57 (absorption), TS82 and TS100 (queue position and honest fill simulation), TS83 | Nasdaq TotalView-ITCH history for a sample of names, or a vendor such as LOBSTER; the NBBO build is the affordable first step |
| **Intraday short-sale volume and stock-loan data** | TS60, TS62, TS87 (who is shorting now, and what borrowing costs today) | FINRA/exchange short-sale transaction files (some exchanges publish trade-level short flags monthly), a securities-lending feed for fees and utilisation |
| **Leveraged and inverse ETF assets** | TS2: the exact end-of-day rebalancing demand per index (assets × leverage × day return) | Daily assets and shares outstanding of leveraged products (issuer sites, a fund-data vendor); the same for ETF creations and redemptions in general |
| **Minute bars for more ETFs** | VXX, UVXY, TQQQ/SQQQ (leveraged), EEM, EFA, IEF, UUP, the style ETFs: timing rules on them and as conditioners | The same Massive minute files, a small download |
| **Real-time wires** | Every no-news filter: Benzinga lags the wire, so some "no-news" moves are reactions to news we see late | Business Wire, PR Newswire and GlobeNewswire archives with original timestamps |
| **Treasury auction calendar and results** | A TLT rule around the 13:00 auction results (concession before, relief after), which fits this lens | Free from TreasuryDirect; a small table |
| **Retail-broker popularity data** | TS29, TS76: direct measures of retail attention (the Robinhood holdings series existed for 2018-2020) | Archived Robintrack data for 2018 to August 2020 |

## Open questions

1. **When are the closing-auction fields usable?** The card says whole-session and closing-auction fields are "known the next session". The auction price and volume are public seconds after 16:00. TS89's main variant (after-hours entry at 16:05) needs the build to expose them on the day, with their real timestamp. Is that acceptable under the clock rule?
2. **Tick features for ranks 1,001-2,000.** The older intraday card says that download was still running (only early 2023 complete). Until it is finished, every rule that uses `ofi_*`, `retail_*`, auction fields or the `_1530` snapshot can only be tested on the old top 1,000. Rules on bars alone can use all 2,000. Several of my theses name "all 2,000 with tick features": read this as "as coverage allows".
3. **Is the opening auction price always the right "open"?** TS26, TS27, TS92 and TS93 depend on it. For 2016 about 4% of rows fall back to a first print. Overnight-against-intraday results are very sensitive to noise in the open price (a noisy open creates a spurious reversal between night and day). I would exclude fallback rows.
4. **Can the per-5-minute trade-feature build include condition-level fields?** TS70 (sweep flag), TS80 (contingent-trade flag) and the exclusion of late-reported TRF blocks (TS71) need the trade conditions kept through the reduction. The exact Massive condition codes for intermarket sweeps and qualified contingent trades should be confirmed in the code table before the build.
5. **How should stop orders and limit fills be simulated?** A shared, conservative convention (trade-through for limits; slippage proportional to the bar's range for stops) would make the passive theses comparable. I proposed conventions per thesis; one project-wide rule would be better.
6. **Corrected and cancelled trades.** TS25 and TS12 buy at extreme prints. The minute bars are built by the vendor: do they exclude trades that were later cancelled as clearly erroneous? The tick features drop corrected trades; the bars may not. The deep-bid rules should be tested on tick data, not bars.
7. **MOC cut-offs by exchange and year.** I used a single decision time of 15:40 to be safe everywhere. After April 2019 a 15:49 decision is possible on NYSE, and 15:54 on Nasdaq from late 2018, which strengthens the close rules (the signal includes ten more minutes). A variant with the exact cut-off calendar (`moc_cutoff`) is worth running for TS2, TS78, TS88 and TS90.
8. **Borrow availability.** Several large-edge theses are short small, crowded names (TS39, TS40, TS76). Short interest from 2018 gives a rough hard-to-borrow flag; before 2018 there is none. Results for these should be shown with and without names in the top short-interest decile and on the threshold list.
9. **VWAP approximation.** VWAP-based rules (TS47, TS48, TS105) use the (high+low+close)/3 approximation outside the old top 1,000 in 2012-2021. I do not expect it to matter at the 2-standard-deviation scale these rules use, but the measured approximation error should be compared with the band width.
10. **Sub-penny retail identification over time.** The rule misses retail trades at the midpoint and mislabels some institutional prints, and its accuracy changed as wholesalers changed price-improvement practices and when tick-size pilot stocks (2016-2018) traded in five-cent increments. Retail-based theses (TS38, TS75-TS77, TS86) should exclude pilot stocks in the pilot period and be read by era.
11. **Multiple testing across variants.** This file proposes roughly 400 variants. Since nothing is dropped automatically, I suggest the results tables show each thesis's main variant first (the one I marked as expected strongest, fixed here before any data), with the others as robustness.
12. **Early-close and half-day handling in clock-based rules.** I stated a three-hour shift; for rules tied to real-world events (the European close in TS16, futures settlements in TS15) the shift is wrong and those days should be skipped.
