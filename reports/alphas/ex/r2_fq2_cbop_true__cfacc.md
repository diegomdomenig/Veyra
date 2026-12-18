# r2_fq2_cbop_true__cfacc

OP less total accruals from the cash-flow statement: (OP + CFO - net income) / assets a year earlier.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.40 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 2.73 |
| IC t-stat (Newey-West, 10 lags) | 8.25 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0079 / 8.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.59 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.89 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.20 | 0.61 |
| residual Sharpe after momentum and reversal | 1.18 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 0.76 |
| rank IC x 100 | 0.79 | 0.92 |
| IC t-stat | 8.25 | 6.99 |
| P&L t-stat, gross, unsmoothed | 3.59 | 1.82 |
| Sharpe, gross, best-net half-life | 1.20 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.89 | 0.41 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.20 | **1.18** | 0.15 | -0.02 | 0.12 |
| unsmoothed (h0) | 1.20 | 1.18 | 0.15 | -0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | -0.13 | 0.09 | -0.00 | -0.06 | 0.28 | 0.04 | 0.18 | 0.14 | -0.17 | -0.23 | 0.20 | -0.14 | 0.18 | 0.28 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.89 | 1.20 | 1.71% | 0.35% | 2.8% |
| 2 | 0.82 | 1.12 | 1.58% | 0.31% | 2.5% |
| 5 | 0.79 | 1.07 | 1.50% | 0.30% | 2.3% |
| 10 | 0.75 | 1.03 | 1.42% | 0.29% | 2.3% |
| 20 | 0.71 | 0.99 | 1.34% | 0.28% | 2.2% |
| 40 | 0.69 | 0.97 | 1.30% | 0.27% | 2.2% |
| 60 | 0.68 | 0.96 | 1.28% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.77 | 0.75 | 0.74 | 0.73 | 0.73 | 0.73 | 0.72 | 0.72 | 0.71 | 0.71 | 0.70 | 0.70 | 0.69 | 0.69 | 0.69 | 0.70 | 0.69 | 0.69 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.90 | -1.27 | -0.90 | -1.27 | -0.90 | -1.27 |
| 2013 | 0.14 | 0.28 | -0.15 | 0.28 | -0.15 | 0.28 | -0.15 |
| 2014 | 0.98 | 0.70 | 0.36 | 0.70 | 0.36 | 0.70 | 0.36 |
| 2015 | 0.74 | 1.79 | 1.41 | 1.79 | 1.41 | 1.79 | 1.41 |
| 2016 | 0.27 | 0.43 | 0.07 | 0.43 | 0.07 | 0.43 | 0.07 |
| 2017 | 1.13 | 1.52 | 1.17 | 1.52 | 1.17 | 1.52 | 1.17 |
| 2018 | 1.60 | 3.25 | 2.94 | 3.25 | 2.94 | 3.25 | 2.94 |
| 2019 | 0.31 | -0.88 | -1.23 | -0.88 | -1.23 | -0.88 | -1.23 |
| 2020 | 0.60 | 1.02 | 0.76 | 1.02 | 0.76 | 1.02 | 0.76 |
| 2021 | 1.98 | 3.46 | 3.23 | 3.46 | 3.23 | 3.46 | 3.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.20

- Top 1% of name-days: -35% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.59% against 2.31%).
- Against the market: long side 1.45% a year (Sharpe 0.76), short side 0.85% (Sharpe 0.46; positive = its names lagged the market); long share 63%. Raw: long 9.32%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.87% | 0.85 | 0.32 |
| mid | 36% | 0.83% | 0.84 | 0.34 |
| high | 26% | 0.61% | 0.60 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -3.8% | 2285 |
| MED@2004-01-02 | MED | 0.062% | 2.7% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.058% | -2.5% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.055% | -2.4% | 2469 |
| STMP@2004-01-02 |  | 0.053% | 2.3% | 2424 |
| ACAD@2004-05-27 | ACAD | -0.051% | -2.2% | 2245 |
| DPZ@2004-07-13 | DPZ | 0.050% | 2.2% | 2477 |
| SGMS@2004-01-02 | SGMS | 0.049% | 2.1% | 2358 |
| AXSM@2015-11-19 | AXSM | 0.048% | 2.1% | 695 |
| CVNA@2017-04-28 | CVNA | -0.045% | -2.0% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00144 | 295.4% | -0.4256% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00172 | 168.1% | -0.2892% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2549% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00160 | 151.2% | 0.2419% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00156 | 146.0% | 0.2280% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00122 | 170.8% | -0.2079% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1980% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1930% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00139 | 134.8% | -0.1869% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1790% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.90 | 0.68 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **53,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
