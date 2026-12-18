# r2_nw8_soft_news_reversal__ctrl_nonews_vsall

Contrast for __vsall: NONEWS moves, |z[k]| >= 1, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.91 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 1.17% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.86 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.65 |
| residual Sharpe after momentum and reversal | 0.91 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.89 |
| rank IC x 100 | 0.05 | 0.16 |
| IC t-stat | 0.48 | 1.20 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.99 |
| Sharpe, gross, best-net half-life | 0.85 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **0.91** | 0.01 | 0.67 | 0.83 |
| unsmoothed (h0) | 0.81 | 0.28 | 0.01 | 0.59 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.05 | -0.11 | 0.07 | 0.25 | -0.31 | -0.56 | -0.08 | -0.27 | 0.18 | 0.27 | 0.21 | 0.19 | -0.02 | 0.54 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.62 | 0.81 | -7.04% | 8.97% | 71.2% |
| 2 | -0.79 | 1.10 | -2.17% | 4.95% | 39.3% |
| 5 | -0.28 | 1.05 | -0.77% | 3.44% | 27.3% |
| 10 | 0.00 | 1.02 | 0.01% | 2.55% | 20.2% |
| 20 | 0.08 | 0.85 | 0.22% | 1.87% | 14.9% |
| 40 | -0.02 | 0.55 | -0.07% | 1.41% | 11.2% |
| 60 | -0.11 | 0.38 | -0.33% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.15 | 0.16 | -0.04 | 0.01 | 0.04 | -0.01 | -0.01 | -0.05 | 0.07 | 0.19 | 0.16 | 0.03 | -0.07 | 0.05 | 0.14 | 0.20 | 0.13 | 0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.56 | -1.14 | 3.59 | -2.69 | 2.20 | 1.03 |
| 2013 | -0.06 | 0.61 | -3.50 | 0.18 | -6.67 | -0.32 | -1.72 |
| 2014 | -0.45 | -0.35 | -2.80 | -1.43 | -6.20 | -0.63 | -1.45 |
| 2015 | 0.10 | 0.72 | -1.67 | 0.72 | -3.63 | -0.44 | -1.19 |
| 2016 | -0.42 | 0.03 | -2.50 | -0.20 | -4.59 | 1.14 | 0.10 |
| 2017 | 0.19 | 1.49 | -1.41 | 1.13 | -4.32 | 1.21 | 0.17 |
| 2018 | 0.38 | 2.09 | -1.04 | 2.06 | -3.18 | 0.19 | -0.84 |
| 2019 | -0.39 | 0.99 | -1.59 | -0.34 | -5.01 | 2.35 | 1.37 |
| 2020 | 0.52 | 1.96 | 1.12 | 1.81 | 0.24 | 1.37 | 0.98 |
| 2021 | 0.13 | 1.44 | -0.17 | 0.71 | -2.12 | 1.66 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 44% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 3.00% against 3.03%).
- Against the market: long side 1.71% a year (Sharpe 1.14), short side 1.33% (Sharpe 0.92; positive = its names lagged the market); long share 56%. Raw: long 9.57%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.76% | 0.65 | 0.35 |
| mid | 41% | 1.23% | 1.01 | 0.34 |
| high | 34% | 1.04% | 1.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.052% | -1.7% | 1340 |
| UNFI@2004-01-02 | UNFI | -0.046% | -1.5% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.0% | 2014 |
| CLF@2004-01-02 | CLF | -0.028% | -0.9% | 2223 |
| EROS@2013-11-13 | EROS | -0.028% | -0.9% | 963 |
| SCHN@2004-01-02 | SCHN | -0.027% | -0.9% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.027% | 0.9% | 1592 |
| SSYS@2004-01-02 | SSYS | -0.026% | -0.9% | 2517 |
| TWP@2004-01-02 | TREX | 0.025% | 0.8% | 2517 |
| LBTYK@2005-09-07 | LBTYK | 0.025% | 0.8% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00145 | 145.0% | 0.2096% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1889% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00180 | 95.1% | -0.1711% | -0.6% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00252 | -62.2% | -0.1566% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00053 | 281.1% | -0.1502% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00129 | 112.4% | -0.1445% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00125 | 110.5% | 0.1382% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00118 | 108.0% | -0.1270% | -0.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00166 | 72.0% | 0.1192% | 0.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00158 | -73.9% | 0.1170% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.13% against 2.18%).
- Against the market: long side 1.13% a year (Sharpe 0.77), short side 1.06% (Sharpe 0.72; positive = its names lagged the market); long share 51%. Raw: long 8.99%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.69% | 0.58 | 0.35 |
| mid | 36% | 0.80% | 0.63 | 0.34 |
| high | 32% | 0.69% | 0.69 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.038% | 1.7% | 669 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.7% | 2014 |
| SSYS@2004-01-02 | SSYS | -0.037% | -1.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.036% | -1.7% | 2517 |
| CWEI@2004-01-02 |  | -0.034% | -1.6% | 1340 |
| ASPS@2009-08-10 | ASPS | -0.031% | -1.4% | 2223 |
| HOLI@2008-08-01 | HOLI | 0.030% | 1.4% | 2390 |
| SCHN@2004-01-02 | SCHN | -0.030% | -1.4% | 2517 |
| WNC@2004-01-02 | WNC | 0.028% | 1.3% | 2517 |
| BAS@2005-12-09 | BAS | 0.027% | 1.3% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00154 | 193.5% | 0.2974% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2636% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00128 | 168.1% | 0.2154% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2108% | 1.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00204 | 84.4% | 0.1722% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00138 | 119.6% | 0.1649% | 0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00188 | -87.3% | -0.1641% | -0.8% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1540% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00127 | 110.5% | 0.1400% | 0.6% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00223 | -62.2% | -0.1386% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.08 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **64,339**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
