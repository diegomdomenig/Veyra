# r2_fc3_fund_breadth__line3

Diagnostic: signal 3 alone as a magnitude (operating margin change), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -594% / 12% / -59% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.07 |
| residual Sharpe after momentum and reversal | -0.21 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.07 |
| rank IC x 100 | 0.45 | 0.50 |
| IC t-stat | 4.79 | 4.81 |
| P&L t-stat, gross, unsmoothed | 0.29 | 0.22 |
| Sharpe, gross, best-net half-life | -0.01 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.25 |
| best-net half-life | 60 | 0 |
| style R² | 0.47 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **-0.21** | 0.30 | -0.00 | 0.45 |
| unsmoothed (h0) | 0.09 | -0.21 | 0.30 | -0.00 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.01 | 0.04 | -0.02 | -0.03 | 0.56 | -0.01 | 0.24 | 0.19 | -0.25 | -0.23 | -0.11 | -0.10 | 0.44 | 0.47 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.09 | -0.60% | 0.53% | 4.2% |
| 2 | -0.33 | 0.02 | -0.67% | 0.45% | 3.6% |
| 5 | -0.34 | -0.01 | -0.69% | 0.43% | 3.4% |
| 10 | -0.33 | -0.02 | -0.69% | 0.40% | 3.2% |
| 20 | -0.36 | -0.06 | -0.75% | 0.38% | 3.0% |
| 40 | -0.32 | -0.04 | -0.68% | 0.35% | 2.8% |
| 60 | -0.29 | -0.01 | -0.62% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.43 | 0.40 | 0.40 | 0.40 | 0.39 | 0.38 | 0.38 | 0.37 | 0.36 | 0.37 | 0.36 | 0.36 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 0.75 | 0.29 | 0.75 | 0.29 | 0.21 | -0.12 |
| 2013 | 0.56 | 0.50 | -0.09 | 0.50 | -0.09 | -0.47 | -0.86 |
| 2014 | 0.45 | 1.18 | 0.59 | 1.18 | 0.59 | 1.21 | 0.82 |
| 2015 | 0.86 | 0.58 | 0.18 | 0.58 | 0.18 | 0.29 | 0.01 |
| 2016 | 0.15 | -1.88 | -2.29 | -1.88 | -2.29 | -1.66 | -1.94 |
| 2017 | 1.20 | 2.08 | 1.65 | 2.08 | 1.65 | 1.03 | 0.78 |
| 2018 | 0.17 | -0.50 | -0.96 | -0.50 | -0.96 | 0.25 | -0.06 |
| 2019 | -0.31 | -1.05 | -1.49 | -1.05 | -1.49 | -1.59 | -1.89 |
| 2020 | 0.19 | -0.56 | -0.82 | -0.56 | -0.82 | -0.18 | -0.39 |
| 2021 | 0.59 | 0.86 | 0.51 | 0.86 | 0.51 | 0.84 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: -594% of the gross P&L (12% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.17% against 0.18%).
- Against the market: long side 0.20% a year (Sharpe 0.10), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 115%. Raw: long 8.07%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -94% | -0.17% | -0.17 | 0.34 |
| mid | 114% | 0.21% | 0.21 | 0.34 |
| high | 80% | 0.15% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.065% | 35.5% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.061% | -32.9% | 739 |
| FGEN@2014-11-14 | FGEN | -0.057% | -30.8% | 1552 |
| STRP@2013-08-01 |  | -0.055% | -29.9% | 565 |
| GME@2004-01-02 | GME | -0.052% | -28.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.050% | 27.4% | 985 |
| EXAS@2004-01-02 | EXAS | 0.044% | 24.1% | 2375 |
| BCRX@2004-01-02 | BCRX | -0.043% | -23.6% | 987 |
| NVCR@2015-10-02 | NVCR | 0.043% | 23.5% | 1113 |
| TASR@2004-01-02 | AXON | -0.043% | -23.4% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 230.9% | 0.3408% | 18.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00191 | 172.2% | 0.3296% | 17.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00199 | 140.1% | 0.2789% | 15.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00141 | 151.2% | -0.2127% | -11.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00118 | 170.8% | 0.2009% | 10.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00149 | 130.0% | 0.1940% | 10.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00160 | 112.2% | -0.1799% | -9.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 130.4% | 0.1787% | 9.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1686% | -9.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00173 | -92.8% | 0.1605% | 8.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.37 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **21,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
