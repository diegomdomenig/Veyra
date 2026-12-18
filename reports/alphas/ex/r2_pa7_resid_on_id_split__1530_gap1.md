# r2_pa7_resid_on_id_split__1530_gap1

__1530_gap with today's gap at weight 1.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.22 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.32 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 16.2% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.84% / 1.09% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.12 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.12 |
| residual Sharpe after momentum and reversal | 1.22 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.18 |
| rank IC x 100 | 0.38 | 0.40 |
| IC t-stat | 3.21 | 3.17 |
| P&L t-stat, gross, unsmoothed | 3.17 | 3.00 |
| Sharpe, gross, best-net half-life | 0.93 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.27 | **1.22** | -0.03 | 0.68 | 0.74 |
| unsmoothed (h0) | 1.27 | 1.04 | -0.01 | 0.53 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | -0.01 | -0.11 | 0.09 | 0.26 | -0.40 | -0.58 | -0.09 | -0.32 | 0.19 | 0.30 | 0.19 | 0.22 | -0.06 | 0.64 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.29 | 1.27 | -8.47% | 11.47% | 91.1% |
| 2 | -0.69 | 1.27 | -2.06% | 5.61% | 44.5% |
| 5 | -0.06 | 1.26 | -0.18% | 3.79% | 30.1% |
| 10 | 0.20 | 1.17 | 0.62% | 2.78% | 22.1% |
| 20 | 0.21 | 0.93 | 0.65% | 2.04% | 16.2% |
| 40 | 0.07 | 0.61 | 0.23% | 1.52% | 12.1% |
| 60 | -0.02 | 0.44 | -0.06% | 1.30% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.05 | -0.04 | 0.13 | 0.06 | -0.06 | -0.06 | 0.02 | 0.04 | 0.10 | 0.08 | 0.09 | 0.06 | 0.05 | -0.08 | -0.07 | -0.03 | -0.14 | -0.24 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.87 | -2.05 | 1.43 | -7.69 | 2.20 | 1.14 |
| 2013 | 0.24 | 1.82 | -2.85 | 0.82 | -9.25 | 0.53 | -0.74 |
| 2014 | 0.48 | 1.91 | -1.30 | 1.51 | -6.03 | 0.99 | -0.15 |
| 2015 | 0.50 | 1.31 | -1.94 | 1.25 | -6.36 | -0.21 | -1.14 |
| 2016 | 0.36 | 1.24 | -1.99 | 1.73 | -5.13 | 2.22 | 1.14 |
| 2017 | 0.92 | 2.27 | -1.98 | 3.34 | -6.38 | 0.62 | -0.62 |
| 2018 | 0.33 | 1.71 | -1.82 | 2.18 | -5.47 | -0.79 | -1.75 |
| 2019 | -0.02 | -0.20 | -3.55 | -0.28 | -7.84 | 1.20 | 0.21 |
| 2020 | 0.72 | 1.94 | 1.10 | 2.09 | 0.12 | 1.34 | 1.01 |
| 2021 | 0.15 | 1.38 | -0.30 | 0.84 | -2.99 | 1.68 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.27

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 3.78% against 3.79%).
- Against the market: long side 2.19% a year (Sharpe 1.37), short side 1.61% (Sharpe 1.08; positive = its names lagged the market); long share 58%. Raw: long 10.06%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.90% | 0.79 | 0.32 |
| mid | 44% | 1.66% | 1.30 | 0.34 |
| high | 32% | 1.22% | 0.98 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 0.9% | 1992 |
| CWEI@2004-01-02 |  | -0.032% | -0.8% | 1340 |
| SGMS@2004-01-02 | SGMS | -0.030% | -0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.029% | 0.8% | 2505 |
| BTE@2006-03-27 | BTE | -0.028% | -0.7% | 943 |
| NX@2008-04-24 | NX | 0.028% | 0.7% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.7% | 2517 |
| RH@2012-11-02 | RH | -0.026% | -0.7% | 1994 |
| MOH@2004-01-02 | MOH | 0.026% | 0.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00125 | 119.6% | 0.1499% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1490% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1434% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00139 | 95.1% | -0.1325% | -0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00114 | 109.7% | 0.1250% | 0.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00168 | -73.9% | 0.1243% | 0.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00088 | 134.8% | -0.1191% | -0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00103 | 112.4% | -0.1159% | -0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00065 | 170.8% | 0.1118% | 0.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00128 | -85.4% | 0.1093% | 0.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 1.27

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 3.28% against 3.26%).
- Against the market: long side 1.71% a year (Sharpe 1.25), short side 1.55% (Sharpe 1.18; positive = its names lagged the market); long share 52%. Raw: long 9.59%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.22% | 1.15 | 0.33 |
| mid | 42% | 1.37% | 1.14 | 0.34 |
| high | 20% | 0.67% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.045% | -1.4% | 1336 |
| WNC@2004-01-02 | WNC | 0.033% | 1.0% | 2477 |
| OMER@2009-10-08 | OMER | -0.029% | -0.9% | 1700 |
| GCO@2004-01-02 | GCO | 0.029% | 0.9% | 2517 |
| GES@2004-01-02 | GES | 0.029% | 0.9% | 2517 |
| CROX@2006-02-08 | CROX | 0.028% | 0.9% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.027% | 0.8% | 1946 |
| KOP@2006-02-01 | KOP | 0.026% | 0.8% | 2501 |
| WATT@2014-03-28 | WATT | 0.025% | 0.8% | 628 |
| TRGP@2010-12-07 | TRGP | -0.025% | -0.8% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00108 | 124.5% | 0.1341% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00045 | 295.4% | 0.1315% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1309% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00075 | 168.1% | 0.1256% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1252% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00105 | 109.7% | 0.1157% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00115 | 99.8% | 0.1144% | 0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00113 | 92.6% | 0.1045% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1021% | -0.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00136 | 74.1% | 0.1006% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.32 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **20,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
