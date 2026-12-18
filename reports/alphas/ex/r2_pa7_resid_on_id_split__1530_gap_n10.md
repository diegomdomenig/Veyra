# r2_pa7_resid_on_id_split__1530_gap_n10

__1530_gap with a 10-session intraday leg.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.28 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.58 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 13.4% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.81% / 1.24% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 1.01 |
| residual Sharpe after momentum and reversal | 1.04 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.06 |
| rank IC x 100 | 0.31 | 0.30 |
| IC t-stat | 2.35 | 2.15 |
| P&L t-stat, gross, unsmoothed | 2.99 | 2.63 |
| Sharpe, gross, best-net half-life | 1.10 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.34 |
| best-net half-life | 10 | 10 |
| style R² | 0.58 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.23 | **1.04** | -0.03 | 0.60 | 0.63 |
| unsmoothed (h0) | 1.23 | 1.04 | -0.03 | 0.60 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.35 | 0.00 | -0.13 | 0.10 | 0.28 | -0.28 | -0.60 | -0.04 | -0.28 | 0.15 | 0.26 | 0.17 | 0.20 | -0.02 | 0.58 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 1.23 | -4.45% | 7.68% | 60.9% |
| 2 | -0.07 | 1.17 | -0.21% | 3.25% | 25.8% |
| 5 | 0.28 | 1.18 | 0.77% | 2.24% | 17.8% |
| 10 | 0.40 | 1.10 | 1.12% | 1.69% | 13.4% |
| 20 | 0.31 | 0.84 | 0.89% | 1.27% | 10.1% |
| 40 | 0.11 | 0.51 | 0.33% | 0.97% | 7.7% |
| 60 | -0.00 | 0.34 | -0.01% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.04 | 0.02 | 0.13 | 0.14 | 0.07 | 0.08 | 0.09 | 0.10 | 0.12 | 0.08 | 0.10 | -0.02 | -0.07 | -0.11 | -0.10 | -0.06 | -0.09 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.55 | -5.24 | 0.55 | -5.24 | 2.38 | 1.30 |
| 2013 | 0.25 | 1.41 | -5.69 | 1.41 | -5.69 | 0.58 | -0.73 |
| 2014 | 0.51 | 1.45 | -3.24 | 1.45 | -3.24 | 0.77 | -0.30 |
| 2015 | 0.32 | 1.01 | -3.84 | 1.01 | -3.84 | -0.38 | -1.32 |
| 2016 | 0.42 | 1.68 | -3.06 | 1.68 | -3.06 | 2.30 | 1.26 |
| 2017 | 0.84 | 2.72 | -3.61 | 2.72 | -3.61 | 0.87 | -0.43 |
| 2018 | 0.05 | 1.59 | -3.66 | 1.59 | -3.66 | -0.71 | -1.72 |
| 2019 | -0.02 | -0.13 | -4.98 | -0.13 | -4.98 | 1.36 | 0.38 |
| 2020 | 0.71 | 2.14 | 0.94 | 2.14 | 0.94 | 1.62 | 1.31 |
| 2021 | 0.24 | 1.41 | -0.99 | 1.41 | -0.99 | 2.56 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.23

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 3.49% against 3.47%).
- Against the market: long side 1.70% a year (Sharpe 1.15), short side 1.78% (Sharpe 1.23; positive = its names lagged the market); long share 49%. Raw: long 9.58%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.05% | 0.93 | 0.32 |
| mid | 46% | 1.60% | 1.30 | 0.34 |
| high | 24% | 0.82% | 0.72 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.034% | -1.0% | 1336 |
| WNC@2004-01-02 | WNC | 0.028% | 0.8% | 2477 |
| MGNX@2013-10-10 | MGNX | 0.028% | 0.8% | 1461 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.8% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.7% | 1595 |
| GES@2004-01-02 | GES | 0.024% | 0.7% | 2517 |
| RARE@2014-01-31 | RARE | -0.024% | -0.7% | 1696 |
| MOH@2004-01-02 | MOH | 0.023% | 0.7% | 2517 |
| TGI@2004-01-02 | TGI | 0.022% | 0.6% | 2517 |
| MMYT@2010-08-12 | MMYT | 0.022% | 0.6% | 1217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1819% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1403% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00121 | 109.7% | 0.1329% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1305% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1260% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00119 | 99.8% | 0.1184% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1166% | 0.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1138% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1108% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1080% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.29 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **22,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
