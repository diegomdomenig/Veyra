# r2_fq90_profit_threshold_cross__fcf_n4_h84

Free-cash-flow crossing, streak 4, decay h = 84 sessions (held 252).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -148% / 26% / 36% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.26 |
| residual Sharpe after momentum and reversal | 0.32 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.22 |
| rank IC x 100 | 0.21 | 0.25 |
| IC t-stat | 1.67 | 2.29 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.81 |
| Sharpe, gross, best-net half-life | 0.45 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.21 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.32** | 0.18 | 0.01 | 0.15 |
| unsmoothed (h0) | 0.45 | 0.32 | 0.18 | 0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | 0.16 | -0.01 | -0.03 | 0.05 | 0.35 | -0.03 | 0.07 | 0.05 | -0.15 | -0.21 | -0.09 | -0.19 | 0.28 | 0.21 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.45 | 0.29% | 0.43% | 3.4% |
| 2 | -0.00 | 0.29 | -0.01% | 0.38% | 3.0% |
| 5 | -0.09 | 0.19 | -0.20% | 0.36% | 2.8% |
| 10 | -0.16 | 0.12 | -0.35% | 0.34% | 2.7% |
| 20 | -0.24 | 0.03 | -0.51% | 0.33% | 2.6% |
| 40 | -0.32 | -0.04 | -0.64% | 0.31% | 2.5% |
| 60 | -0.34 | -0.07 | -0.69% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.17 | 0.16 | 0.14 | 0.14 | 0.14 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.06 | 0.05 | 0.04 | 0.03 | 0.04 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.39 | 0.99 | 1.39 | 0.99 | 1.39 | 0.99 |
| 2013 | 0.48 | 2.30 | 1.92 | 2.30 | 1.92 | 2.30 | 1.92 |
| 2014 | -0.29 | 1.19 | 0.82 | 1.19 | 0.82 | 1.19 | 0.82 |
| 2015 | 0.19 | 1.18 | 0.87 | 1.18 | 0.87 | 1.18 | 0.87 |
| 2016 | 0.52 | -1.42 | -1.75 | -1.42 | -1.75 | -1.42 | -1.75 |
| 2017 | 0.01 | 0.91 | 0.56 | 0.91 | 0.56 | 0.91 | 0.56 |
| 2018 | 0.18 | 0.86 | 0.50 | 0.86 | 0.50 | 0.86 | 0.50 |
| 2019 | -0.07 | 0.06 | -0.24 | 0.06 | -0.24 | 0.06 | -0.24 |
| 2020 | -0.14 | -0.57 | -0.81 | -0.57 | -0.81 | -0.57 | -0.81 |
| 2021 | 1.23 | 0.26 | -0.07 | 0.26 | -0.07 | 0.26 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -148% of the gross P&L (26% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.87% against 0.97%).
- Against the market: long side 0.67% a year (Sharpe 0.42), short side 0.32% (Sharpe 0.16; positive = its names lagged the market); long share 68%. Raw: long 8.53%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.55% | 0.39 | 0.39 |
| mid | 1% | 0.01% | 0.01 | 0.33 |
| high | 41% | 0.40% | 0.35 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.108% | 11.1% | 2517 |
| TROX@2012-06-18 | TROX | 0.101% | 10.3% | 1658 |
| CRC@2014-12-01 | CRC | -0.091% | -9.3% | 943 |
| GBX@2004-01-02 | GBX | 0.085% | 8.8% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.078% | 8.0% | 336 |
| GPAC@2015-10-29 | PRPL | 0.075% | 7.7% | 442 |
| TDOC@2015-07-01 | TDOC | 0.074% | 7.7% | 1342 |
| LORL@2005-12-08 | LORL | -0.074% | -7.6% | 2390 |
| CLF@2004-01-02 | CLF | -0.073% | -7.5% | 2223 |
| AMLN@2004-01-02 |  | 0.071% | 7.3% | 170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00314 | 124.5% | -0.3914% | -4.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00370 | 91.1% | 0.3370% | 3.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00563 | 54.5% | 0.3064% | 3.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00328 | 92.4% | -0.3029% | -3.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00537 | 55.4% | 0.2975% | 3.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00446 | -62.8% | -0.2801% | -2.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00345 | 81.1% | -0.2797% | -2.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00328 | 78.7% | -0.2578% | -2.7% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00458 | 55.5% | -0.2540% | -2.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00442 | 57.0% | 0.2516% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.25 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **91,583**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
