# r2_pr17_predicted_jump_premium__annual

Any event 364 or 728 days back (same weekday, tighter timing), -9..+3.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 18% / 15% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.26 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.91 |
| residual Sharpe after momentum and reversal | 0.83 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.86 |
| rank IC x 100 | 0.06 | 0.11 |
| IC t-stat | 0.51 | 0.98 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.53 |
| Sharpe, gross, best-net half-life | 0.13 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.83** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.83 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | -0.09 | -0.00 | 0.01 | 0.08 | -0.13 | -0.02 | -0.26 | 0.10 | 0.05 | 0.07 | 0.16 | 0.12 | -0.11 | 0.12 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.91 | -1.86% | 2.95% | 23.4% |
| 2 | -1.05 | 0.58 | -1.56% | 2.16% | 17.2% |
| 5 | -1.15 | 0.23 | -1.64% | 1.72% | 13.7% |
| 10 | -1.21 | -0.01 | -1.63% | 1.37% | 10.9% |
| 20 | -1.07 | -0.09 | -1.44% | 1.07% | 8.5% |
| 40 | -0.72 | 0.04 | -1.01% | 0.82% | 6.5% |
| 60 | -0.51 | 0.13 | -0.74% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | -0.03 | -0.06 | -0.08 | -0.12 | -0.17 | -0.29 | -0.27 | -0.20 | -0.15 | -0.17 | -0.08 | -0.15 | -0.10 | -0.03 | -0.14 | -0.11 | -0.14 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.24 | -0.29 | 2.24 | -0.29 | -0.67 | -1.46 |
| 2013 | 0.09 | -0.55 | -3.65 | -0.55 | -3.65 | 1.17 | 0.36 |
| 2014 | 0.39 | 1.66 | -1.16 | 1.66 | -1.16 | -0.12 | -0.98 |
| 2015 | 0.58 | 0.72 | -1.64 | 0.72 | -1.64 | 0.27 | -0.35 |
| 2016 | 0.17 | 2.63 | 0.21 | 2.63 | 0.21 | 1.85 | 1.25 |
| 2017 | -0.16 | 1.00 | -1.37 | 1.00 | -1.37 | -0.57 | -1.34 |
| 2018 | -0.54 | -0.48 | -2.92 | -0.48 | -2.92 | -1.68 | -2.43 |
| 2019 | -0.23 | -0.87 | -3.21 | -0.87 | -3.21 | -1.32 | -2.06 |
| 2020 | 0.17 | 2.41 | 0.99 | 2.41 | 0.99 | -0.61 | -1.07 |
| 2021 | -0.26 | -0.24 | -2.08 | -0.24 | -2.08 | 2.24 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 157% of the gross P&L (18% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.19% against 1.34%).
- Against the market: long side 1.43% a year (Sharpe 0.93), short side -0.08% (Sharpe -0.10; positive = its names lagged the market); long share 106%. Raw: long 9.28%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.51% | 0.49 | 0.32 |
| mid | 43% | 0.57% | 0.62 | 0.33 |
| high | 19% | 0.25% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.070% | 5.2% | 2517 |
| GIII@2004-01-02 | GIII | 0.057% | 4.3% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.057% | -4.3% | 2496 |
| PLUG@2004-01-02 | PLUG | 0.050% | 3.7% | 379 |
| SIG@2004-11-16 | SIG | 0.044% | 3.3% | 2517 |
| GME@2004-01-02 | GME | 0.043% | 3.3% | 2285 |
| ATU@2004-01-02 | EPAC | -0.041% | -3.1% | 2517 |
| AIMT@2015-08-06 |  | 0.041% | 3.1% | 762 |
| SM@2004-01-02 | SM | -0.041% | -3.1% | 2307 |
| NFLX@2004-01-02 | NFLX | 0.041% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00326 | 146.0% | 0.4767% | 3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00233 | 171.6% | 0.4003% | 3.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00247 | 121.7% | 0.3002% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 230.9% | 0.2634% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00284 | 92.4% | 0.2628% | 2.0% |  |
| 2020-12-21 | EDIT@2016-02-03 | EDIT | 0.00850 | 29.9% | 0.2542% | 1.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00316 | 78.7% | 0.2491% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00202 | 114.4% | 0.2306% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00180 | 124.5% | 0.2236% | 1.7% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00406 | 53.7% | 0.2180% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **6,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
