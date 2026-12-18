# r2_fl28_rare_item_reaction_drift__level_univ

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal from the universe's base rate only among the prior 231 sessions' filings; held sessions t0+1 .. t0+10 (is it the item type?).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 18% / -9% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.17 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / 0.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.63 |
| residual Sharpe after momentum and reversal | 0.40 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.61 |
| rank IC x 100 | -0.06 | 0.01 |
| IC t-stat | -0.69 | 0.07 |
| P&L t-stat, gross, unsmoothed | 1.56 | 2.05 |
| Sharpe, gross, best-net half-life | 0.00 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.40** | -0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.47 | 0.40 | -0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.03 | 0.06 | -0.05 | 0.04 | 0.17 | 0.08 | 0.08 | -0.01 | -0.08 | -0.06 | 0.00 | -0.02 | 0.01 | 0.05 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 0.47 | -2.82% | 3.18% | 25.3% |
| 2 | -1.86 | 0.25 | -2.28% | 2.34% | 18.5% |
| 5 | -1.66 | 0.10 | -1.94% | 1.81% | 14.4% |
| 10 | -1.38 | -0.02 | -1.60% | 1.33% | 10.5% |
| 20 | -1.11 | -0.11 | -1.31% | 0.93% | 7.4% |
| 40 | -0.82 | -0.09 | -1.00% | 0.65% | 5.1% |
| 60 | -0.62 | 0.00 | -0.78% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.08 | -0.09 | -0.12 | -0.04 | -0.02 | -0.06 | -0.06 | -0.04 | 0.05 | 0.07 | 0.10 | 0.10 | 0.09 | 0.12 | 0.15 | 0.17 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.15 | -3.07 | 0.15 | -3.07 | -1.01 | -1.71 |
| 2013 | -0.06 | 0.32 | -3.04 | 0.32 | -3.04 | 0.06 | -0.74 |
| 2014 | 0.68 | 1.80 | -1.49 | 1.80 | -1.49 | -0.07 | -0.82 |
| 2015 | 0.08 | 0.16 | -2.79 | 0.16 | -2.79 | 0.75 | 0.18 |
| 2016 | -0.37 | -0.63 | -3.32 | -0.63 | -3.32 | -0.27 | -0.87 |
| 2017 | -0.31 | 0.95 | -2.00 | 0.95 | -2.00 | -2.37 | -3.13 |
| 2018 | -0.29 | -1.01 | -3.58 | -1.01 | -3.58 | -0.02 | -0.68 |
| 2019 | -0.10 | -0.45 | -3.12 | -0.45 | -3.12 | -0.84 | -1.50 |
| 2020 | -0.20 | 1.13 | -0.71 | 1.13 | -0.71 | 1.16 | 0.62 |
| 2021 | 0.20 | 2.08 | -0.27 | 2.08 | -0.27 | 1.28 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 60% of the gross P&L (18% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.56% against 0.61%).
- Against the market: long side 0.10% a year (Sharpe 0.09), short side 0.57% (Sharpe 0.53; positive = its names lagged the market); long share 15%. Raw: long 7.92%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.14% | -0.17 | 0.30 |
| mid | 47% | 0.29% | 0.32 | 0.32 |
| high | 77% | 0.47% | 0.59 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 13.4% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.065% | 10.6% | 1951 |
| SM@2004-01-02 | SM | -0.064% | -10.4% | 2307 |
| ZGNX@2010-11-23 | ZGNX | 0.057% | 9.4% | 1574 |
| OMI@2004-01-02 | OMI | -0.055% | -9.0% | 2367 |
| X@2004-01-02 | X | -0.055% | -9.0% | 2517 |
| VRX@2004-01-02 | BHC | 0.052% | 8.6% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.047% | -7.7% | 1742 |
| NAV@2004-01-02 |  | -0.047% | -7.7% | 2411 |
| MARA@2014-07-28 | MARA | -0.045% | -7.3% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00151 | 230.9% | -0.3479% | -5.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00199 | 172.2% | 0.3430% | 5.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00230 | 130.4% | -0.3006% | -4.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00222 | 103.9% | 0.2309% | 3.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00266 | 81.4% | -0.2164% | -3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00190 | 96.0% | -0.1823% | -3.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00124 | 134.8% | 0.1678% | 2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00186 | 87.7% | 0.1633% | 2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00217 | 74.6% | 0.1619% | 2.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00180 | -85.4% | 0.1539% | 2.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.14 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **23,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
