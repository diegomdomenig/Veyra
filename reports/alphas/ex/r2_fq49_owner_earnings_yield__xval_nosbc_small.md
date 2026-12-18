# r2_fq49_owner_earnings_yield__xval_nosbc_small

__xval_nosbc in the less liquid half (63-session dollar volume, previous session) only.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 4.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 5.1% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.70 |
| residual Sharpe after momentum and reversal | 0.81 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.82 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 4.15 | 4.24 |
| P&L t-stat, gross, unsmoothed | 2.08 | 2.06 |
| Sharpe, gross, best-net half-life | 0.70 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.37 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.81** | -0.12 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.70 | 0.81 | -0.12 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.30 | 0.02 | 0.03 | -0.10 | -0.23 | 0.00 | -0.36 | 0.16 | 0.21 | 0.22 | 0.47 | 0.31 | -0.21 | 0.33 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.70 | 0.80% | 0.65% | 5.1% |
| 2 | 0.19 | 0.48 | 0.46% | 0.45% | 3.5% |
| 5 | 0.09 | 0.36 | 0.21% | 0.39% | 3.1% |
| 10 | 0.03 | 0.29 | 0.08% | 0.36% | 2.9% |
| 20 | -0.01 | 0.23 | -0.03% | 0.34% | 2.7% |
| 40 | -0.08 | 0.15 | -0.20% | 0.32% | 2.5% |
| 60 | -0.11 | 0.12 | -0.27% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.27 | 0.27 | 0.24 | 0.23 | 0.22 | 0.19 | 0.19 | 0.19 | 0.18 | 0.20 | 0.20 | 0.19 | 0.21 | 0.20 | 0.21 | 0.19 | 0.20 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.29 | 0.78 | 1.29 | 0.78 | 1.29 | 0.78 |
| 2013 | 0.72 | 2.69 | 2.19 | 2.69 | 2.19 | 2.69 | 2.19 |
| 2014 | 0.49 | 1.15 | 0.68 | 1.15 | 0.68 | 1.15 | 0.68 |
| 2015 | 0.20 | 0.43 | 0.04 | 0.43 | 0.04 | 0.43 | 0.04 |
| 2016 | 0.71 | 2.96 | 2.61 | 2.96 | 2.61 | 2.96 | 2.61 |
| 2017 | 0.20 | -1.06 | -1.50 | -1.06 | -1.50 | -1.06 | -1.50 |
| 2018 | 0.22 | 0.73 | 0.36 | 0.73 | 0.36 | 0.73 | 0.36 |
| 2019 | -0.20 | -1.52 | -1.89 | -1.52 | -1.89 | -1.52 | -1.89 |
| 2020 | -0.26 | -0.80 | -1.08 | -0.80 | -1.08 | -0.80 | -1.08 |
| 2021 | 0.77 | 2.06 | 1.76 | 2.06 | 1.76 | 2.06 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -37% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.92% against 1.69%).
- Against the market: long side 1.29% a year (Sharpe 0.53), short side 0.40% (Sharpe 0.16; positive = its names lagged the market); long share 76%. Raw: long 9.18%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.80% | 0.41 | 0.68 |
| mid | 53% | 0.90% | 0.74 | 0.32 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.145% | -8.5% | 1395 |
| MOV@2004-01-02 | MOV | 0.093% | 5.5% | 2454 |
| AMRC@2010-07-22 | AMRC | -0.078% | -4.6% | 441 |
| ABFS@2004-01-02 | ARCB | 0.075% | 4.4% | 2515 |
| USNA@2004-01-02 | USNA | 0.073% | 4.3% | 2466 |
| AEGR@2010-10-22 | AEGR | -0.071% | -4.2% | 385 |
| LEAP@2005-06-29 |  | -0.070% | -4.1% | 464 |
| ITCI@2014-01-31 | ITCI | -0.069% | -4.1% | 1395 |
| CPS@2013-10-17 | CPS | -0.068% | -4.0% | 1421 |
| DRIV@2004-01-02 |  | 0.065% | 3.9% | 785 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00450 | 112.4% | -0.5061% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00192 | 230.9% | -0.4425% | -2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00406 | 87.7% | 0.3559% | 2.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00401 | 86.9% | -0.3481% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00196 | 168.1% | -0.3302% | -2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00235 | 124.5% | -0.2930% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2860% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00165 | 171.6% | -0.2832% | -1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00337 | 83.0% | 0.2792% | 1.6% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00450 | 60.6% | 0.2729% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.30 | -4.95 |

## Trials

Trials in this window, every evaluation counted: **60,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
