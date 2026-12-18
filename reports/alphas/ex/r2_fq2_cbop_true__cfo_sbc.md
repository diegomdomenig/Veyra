# r2_fq2_cbop_true__cfo_sbc

(CFO + R&D - stock pay) / assets a year earlier: is CFO's lead its add-back of stock pay?.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.52 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 2.92 |
| IC t-stat (Newey-West, 10 lags) | 8.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 8.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.75 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.04 |
| Sharpe, net, traded one session later | 0.95 |
| Sharpe, net of the cost model ($100M) | 0.68 |
| annual return, net of 5 bps | 2.16% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 1.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 0.57 |
| residual Sharpe after momentum and reversal | 1.34 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 0.71 |
| rank IC x 100 | 0.90 | 1.05 |
| IC t-stat | 8.52 | 6.86 |
| P&L t-stat, gross, unsmoothed | 3.75 | 1.62 |
| Sharpe, gross, best-net half-life | 1.33 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.04 | 0.40 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.34** | 0.14 | -0.04 | 0.09 |
| unsmoothed (h0) | 1.33 | 1.34 | 0.14 | -0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | -0.21 | 0.08 | 0.03 | -0.14 | 0.23 | 0.07 | 0.11 | 0.18 | -0.12 | -0.21 | 0.29 | -0.17 | 0.13 | 0.33 | 1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.04 | 1.33 | 2.16% | 0.36% | 2.8% |
| 2 | 0.96 | 1.23 | 1.99% | 0.31% | 2.5% |
| 5 | 0.92 | 1.19 | 1.90% | 0.30% | 2.4% |
| 10 | 0.89 | 1.16 | 1.83% | 0.29% | 2.3% |
| 20 | 0.88 | 1.14 | 1.78% | 0.28% | 2.2% |
| 40 | 0.88 | 1.14 | 1.78% | 0.27% | 2.2% |
| 60 | 0.88 | 1.14 | 1.78% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.87 | 0.85 | 0.84 | 0.83 | 0.82 | 0.82 | 0.82 | 0.81 | 0.80 | 0.80 | 0.79 | 0.79 | 0.78 | 0.78 | 0.78 | 0.78 | 0.77 | 0.77 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.43 | -0.79 | -0.43 | -0.79 | -0.43 | -0.79 |
| 2013 | 0.22 | -0.08 | -0.51 | -0.08 | -0.51 | -0.08 | -0.51 |
| 2014 | 0.96 | 0.24 | -0.09 | 0.24 | -0.09 | 0.24 | -0.09 |
| 2015 | 1.04 | 2.94 | 2.57 | 2.94 | 2.57 | 2.94 | 2.57 |
| 2016 | 0.70 | 1.72 | 1.37 | 1.72 | 1.37 | 1.72 | 1.37 |
| 2017 | 1.20 | 0.83 | 0.52 | 0.83 | 0.52 | 0.83 | 0.52 |
| 2018 | 1.88 | 3.52 | 3.23 | 3.52 | 3.23 | 3.52 | 3.23 |
| 2019 | 0.07 | -1.74 | -2.08 | -1.74 | -2.08 | -1.74 | -2.08 |
| 2020 | 0.52 | 0.77 | 0.52 | 0.77 | 0.52 | 0.77 | 0.52 |
| 2021 | 2.24 | 3.79 | 3.58 | 3.79 | 3.58 | 3.79 | 3.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: -20% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 3.05% against 2.77%).
- Against the market: long side 1.56% a year (Sharpe 0.80), short side 1.19% (Sharpe 0.59; positive = its names lagged the market); long share 57%. Raw: long 9.43%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.20% | 1.17 | 0.33 |
| mid | 21% | 0.57% | 0.54 | 0.34 |
| high | 36% | 1.00% | 0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.072% | 2.6% | 2424 |
| MED@2004-01-02 | MED | 0.061% | 2.2% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.053% | -1.9% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.050% | -1.8% | 2245 |
| DPZ@2004-07-13 | DPZ | 0.049% | 1.8% | 2477 |
| NTLA@2016-05-06 | NTLA | 0.049% | 1.8% | 1048 |
| EDMC@2009-10-02 | EDMC | 0.048% | 1.7% | 147 |
| EXAS@2004-01-02 | EXAS | -0.047% | -1.7% | 2469 |
| TWP@2004-01-02 | TREX | 0.047% | 1.7% | 2372 |
| EXEL@2004-01-02 | EXEL | 0.047% | 1.7% | 1644 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00127 | 295.4% | -0.3751% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00126 | 281.1% | -0.3538% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00185 | 168.1% | -0.3113% | -1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00201 | 130.4% | 0.2626% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2465% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00156 | 146.0% | 0.2280% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00101 | 199.7% | 0.2015% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1964% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00112 | 170.8% | -0.1917% | -0.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00182 | -92.8% | 0.1692% | 0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.97 | 0.73 | 1.05 |

## Trials

Trials in this window, every evaluation counted: **53,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
