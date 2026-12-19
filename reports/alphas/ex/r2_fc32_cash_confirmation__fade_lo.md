# r2_fc32_cash_confirmation__fade_lo

Prediction b: the fade score e x conf on the contradicted third of conf only (it bets against the surprise there); other names neutral.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / 30% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.50 |
| residual Sharpe after momentum and reversal | 0.61 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.53 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.55 | -1.10 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.48 |
| Sharpe, gross, best-net half-life | 0.42 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.11 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.61** | -0.11 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.49 | 0.61 | -0.11 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.10 | 0.06 | -0.04 | -0.01 | -0.03 | -0.21 | 0.05 | -0.07 | -0.15 | 0.11 | 0.09 | -0.06 | 0.02 | -0.13 | 0.11 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.49 | -0.49% | 1.21% | 9.6% |
| 2 | -0.22 | 0.35 | -0.42% | 0.82% | 6.5% |
| 5 | -0.15 | 0.34 | -0.27% | 0.65% | 5.2% |
| 10 | -0.09 | 0.36 | -0.16% | 0.55% | 4.4% |
| 20 | -0.04 | 0.38 | -0.07% | 0.46% | 3.6% |
| 40 | 0.02 | 0.42 | 0.02% | 0.38% | 3.0% |
| 60 | 0.01 | 0.41 | 0.02% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.06 | -0.07 | -0.07 | -0.08 | -0.06 | -0.06 | -0.05 | -0.04 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.34 | -0.38 | 0.34 | -0.38 | 0.20 | -0.15 |
| 2013 | -0.07 | 0.53 | -0.41 | 0.53 | -0.41 | 1.17 | 0.62 |
| 2014 | 0.01 | 0.93 | -0.02 | 0.93 | -0.02 | -0.60 | -1.13 |
| 2015 | -0.12 | 0.64 | -0.19 | 0.64 | -0.19 | -0.68 | -1.14 |
| 2016 | 0.06 | 0.80 | -0.02 | 0.80 | -0.02 | 1.18 | 0.76 |
| 2017 | -0.28 | -0.88 | -1.87 | -0.88 | -1.87 | 1.06 | 0.52 |
| 2018 | 0.34 | 2.76 | 1.96 | 2.76 | 1.96 | 2.06 | 1.63 |
| 2019 | 0.00 | 0.77 | 0.00 | 0.77 | 0.00 | 0.98 | 0.56 |
| 2020 | -0.12 | -0.02 | -0.56 | -0.02 | -0.56 | -0.27 | -0.59 |
| 2021 | -0.09 | -0.31 | -0.92 | -0.31 | -0.92 | -0.12 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.09% against 0.97%).
- Against the market: long side 0.60% a year (Sharpe 0.39), short side 0.38% (Sharpe 0.23; positive = its names lagged the market); long share 61%. Raw: long 8.52%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.14% | 0.12 | 0.30 |
| mid | 55% | 0.53% | 0.43 | 0.31 |
| high | 30% | 0.29% | 0.24 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.200% | 20.8% | 222 |
| GME@2004-01-02 | GME | -0.144% | -14.9% | 681 |
| DDS@2004-01-02 | DDS | -0.105% | -10.9% | 1027 |
| PBI@2004-01-02 | PBI | 0.071% | 7.3% | 723 |
| Z@2011-07-20 | Z | 0.068% | 7.0% | 411 |
| CRM@2004-06-23 | CRM | 0.067% | 7.0% | 976 |
| AXSM@2015-11-19 | AXSM | 0.065% | 6.7% | 450 |
| TDCw@2007-09-12 | TDC | 0.064% | 6.7% | 733 |
| CRS@2004-01-02 | CRS | 0.064% | 6.6% | 963 |
| THO@2004-01-02 | THO | -0.063% | -6.6% | 973 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00362 | 193.5% | -0.7014% | -7.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00505 | 103.9% | -0.5247% | -5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00304 | 134.8% | -0.4103% | -4.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00424 | 95.2% | -0.4042% | -4.2% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | 0.02463 | 15.1% | 0.3708% | 3.8% |  |
| 2021-02-05 | TDCw@2007-09-12 | TDC | 0.00946 | 37.1% | 0.3508% | 3.6% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | -0.03227 | 10.8% | -0.3481% | -3.6% |  |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | -0.00907 | 33.1% | -0.3001% | -3.1% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | 0.00758 | 38.3% | 0.2903% | 3.0% |  |
| 2012-05-07 | CTSH@2004-01-02 | CTSH | -0.01429 | -19.2% | 0.2740% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.02 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **78,003**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
