# r2_nw8_soft_news_reversal__ctrl_nonews

Doubt-test contrast: the main's score on NONEWS days (no article of any kind on k), |z[k]| >= 1, decayed over 5.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.92 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.13 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 14.4% |
| cost-model cost a year | 4.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 1.19% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.88 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.68 |
| residual Sharpe after momentum and reversal | 0.92 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.91 |
| rank IC x 100 | 0.17 | 0.28 |
| IC t-stat | 1.55 | 2.06 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.09 |
| Sharpe, gross, best-net half-life | 0.80 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **0.92** | 0.00 | 0.69 | 0.82 |
| unsmoothed (h0) | 0.83 | 0.32 | 0.01 | 0.63 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.34 | 0.05 | -0.11 | 0.07 | 0.25 | -0.31 | -0.58 | -0.07 | -0.28 | 0.18 | 0.27 | 0.21 | 0.19 | -0.02 | 0.56 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.51 | 0.83 | -7.29% | 9.46% | 75.1% |
| 2 | -0.76 | 1.10 | -2.17% | 5.05% | 40.1% |
| 5 | -0.27 | 1.04 | -0.77% | 3.42% | 27.2% |
| 10 | 0.00 | 0.98 | 0.00% | 2.49% | 19.7% |
| 20 | 0.08 | 0.80 | 0.21% | 1.81% | 14.4% |
| 40 | -0.03 | 0.52 | -0.08% | 1.35% | 10.7% |
| 60 | -0.12 | 0.35 | -0.35% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.22 | 0.20 | 0.00 | 0.05 | 0.04 | -0.02 | -0.01 | -0.07 | 0.07 | 0.16 | 0.19 | 0.04 | -0.08 | 0.00 | 0.12 | 0.13 | 0.15 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.39 | -1.20 | 3.76 | -2.26 | 1.89 | 0.75 |
| 2013 | 0.01 | 0.68 | -3.32 | 0.19 | -6.30 | -0.29 | -1.63 |
| 2014 | -0.04 | -0.42 | -2.90 | -1.55 | -6.31 | -0.60 | -1.41 |
| 2015 | 0.04 | 0.62 | -1.75 | 0.62 | -3.59 | -0.50 | -1.23 |
| 2016 | -0.26 | -0.13 | -2.59 | -0.27 | -4.55 | 0.91 | -0.07 |
| 2017 | 0.33 | 1.80 | -1.01 | 1.55 | -3.61 | 1.51 | 0.49 |
| 2018 | 0.41 | 2.08 | -0.97 | 1.98 | -3.02 | 0.25 | -0.75 |
| 2019 | -0.24 | 0.91 | -1.66 | -0.38 | -4.91 | 2.18 | 1.23 |
| 2020 | 0.68 | 2.05 | 1.20 | 1.94 | 0.38 | 1.30 | 0.94 |
| 2021 | 0.19 | 1.42 | -0.17 | 0.55 | -2.17 | 1.67 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 3.15% against 3.13%).
- Against the market: long side 1.71% a year (Sharpe 1.10), short side 1.43% (Sharpe 0.94; positive = its names lagged the market); long share 54%. Raw: long 9.58%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.82% | 0.68 | 0.36 |
| mid | 40% | 1.25% | 0.98 | 0.34 |
| high | 34% | 1.06% | 1.00 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.056% | -1.8% | 1340 |
| UNFI@2004-01-02 | UNFI | -0.045% | -1.4% | 2517 |
| EROS@2013-11-13 | EROS | -0.033% | -1.0% | 963 |
| SSYS@2004-01-02 | SSYS | -0.031% | -1.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.029% | -0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2010 |
| SCHN@2004-01-02 | SCHN | -0.028% | -0.9% | 2517 |
| OSG@2004-01-02 | OSG | -0.028% | -0.9% | 210 |
| CHRS@2014-11-06 | CHRS | 0.028% | 0.9% | 1491 |
| TWP@2004-01-02 | TREX | 0.027% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2338% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00150 | 145.0% | 0.2174% | 0.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00308 | -62.2% | -0.1913% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00198 | 95.1% | -0.1880% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1536% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00142 | 108.0% | -0.1531% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00125 | 110.5% | 0.1384% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00119 | 112.4% | -0.1341% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1285% | 0.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00174 | 72.0% | 0.1251% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.38% against 2.42%).
- Against the market: long side 1.31% a year (Sharpe 0.80), short side 1.11% (Sharpe 0.67; positive = its names lagged the market); long share 54%. Raw: long 9.18%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.78% | 0.60 | 0.36 |
| mid | 35% | 0.85% | 0.61 | 0.34 |
| high | 33% | 0.79% | 0.72 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.046% | 1.9% | 312 |
| UNFI@2004-01-02 | UNFI | -0.045% | -1.9% | 1284 |
| SSYS@2004-01-02 | SSYS | -0.044% | -1.8% | 1285 |
| CWEI@2004-01-02 |  | -0.038% | -1.6% | 835 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.5% | 898 |
| HOLI@2008-08-01 | HOLI | 0.037% | 1.5% | 1557 |
| MBI@2004-01-02 | MBI | -0.036% | -1.5% | 1398 |
| GCO@2004-01-02 | GCO | 0.036% | 1.5% | 1331 |
| ASPS@2009-08-10 | ASPS | -0.036% | -1.5% | 1293 |
| BAS@2005-12-09 | BAS | 0.032% | 1.3% | 929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00199 | 193.5% | 0.3857% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2726% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2676% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00152 | 168.1% | 0.2554% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00180 | 119.6% | 0.2152% | 0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00228 | -87.3% | -0.1993% | -0.8% | yes |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00232 | 84.4% | 0.1961% | 0.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00280 | -62.2% | -0.1743% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1695% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00175 | 95.1% | -0.1662% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.20 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **63,947**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
