# r2_pa5_two_level_resid__tri

Minus the centred linear 60-session kernel of the specific residual over sd (PA3's best reversal form) plus 0.5 x the 5-session local leg.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.04 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.36 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 9.7% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 0.73 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.13 | 0.63 |
| residual Sharpe after momentum and reversal | 1.04 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 0.75 |
| rank IC x 100 | 0.09 | 0.07 |
| IC t-stat | 1.12 | 0.74 |
| P&L t-stat, gross, unsmoothed | 3.00 | 1.95 |
| Sharpe, gross, best-net half-life | 1.16 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.14 |
| best-net half-life | 10 | 60 |
| style R² | 0.24 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.31 | **1.04** | 0.03 | 0.20 | 0.20 |
| unsmoothed (h0) | 1.13 | 0.78 | 0.04 | 0.28 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | 0.06 | -0.10 | 0.04 | 0.19 | 0.09 | -0.41 | 0.10 | -0.14 | -0.02 | 0.10 | 0.03 | 0.04 | 0.06 | 0.24 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 1.13 | -2.80% | 4.56% | 36.2% |
| 2 | -0.10 | 1.28 | -0.17% | 2.15% | 17.1% |
| 5 | 0.24 | 1.31 | 0.39% | 1.50% | 11.9% |
| 10 | 0.24 | 1.16 | 0.38% | 1.23% | 9.7% |
| 20 | 0.19 | 1.00 | 0.32% | 1.06% | 8.4% |
| 40 | 0.19 | 0.89 | 0.31% | 0.94% | 7.5% |
| 60 | 0.19 | 0.85 | 0.32% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.13 | 0.15 | 0.15 | 0.16 | 0.15 | 0.13 | 0.12 | 0.14 | 0.17 | 0.13 | 0.13 | 0.11 | 0.07 | 0.07 | 0.04 | -0.00 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.56 | -0.05 | 1.38 | -3.39 | 1.52 | 0.23 |
| 2013 | 0.06 | 1.06 | -0.75 | 0.87 | -4.01 | 0.82 | -0.76 |
| 2014 | 0.46 | 0.57 | -0.92 | 1.07 | -3.00 | 0.12 | -1.12 |
| 2015 | 0.19 | 0.03 | -1.42 | 1.72 | -2.52 | -0.89 | -2.11 |
| 2016 | -0.02 | 1.49 | 0.29 | 0.68 | -2.84 | 1.51 | 0.51 |
| 2017 | -0.05 | 0.93 | -0.70 | 0.44 | -4.14 | 1.20 | -0.13 |
| 2018 | 0.19 | 1.35 | -0.05 | 2.08 | -1.81 | 0.95 | -0.22 |
| 2019 | -0.51 | 0.13 | -1.25 | -1.28 | -5.10 | 0.60 | -0.55 |
| 2020 | 0.23 | 2.44 | 1.91 | 1.90 | 0.66 | 2.30 | 1.83 |
| 2021 | 0.17 | 2.61 | 1.55 | 2.30 | -0.25 | 2.34 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.31

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.16% against 2.14%).
- Against the market: long side 0.98% a year (Sharpe 1.07), short side 1.16% (Sharpe 1.28; positive = its names lagged the market); long share 46%. Raw: long 8.85%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.66% | 0.82 | 0.33 |
| mid | 38% | 0.82% | 0.96 | 0.33 |
| high | 31% | 0.67% | 0.85 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.7% | 1924 |
| AER@2006-11-21 | AER | 0.033% | 1.5% | 2471 |
| CRR@2004-01-02 | CRR | -0.031% | -1.5% | 1721 |
| PCR@2004-01-02 | TPC | 0.030% | 1.4% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.029% | 1.3% | 2512 |
| HP@2004-01-02 | HP | 0.028% | 1.3% | 2517 |
| WWE@2004-01-02 | WWE | -0.028% | -1.3% | 2346 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.028% | 1.3% | 1756 |
| SPLK@2012-04-19 | SPLK | 0.027% | 1.3% | 2071 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1803% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1463% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1444% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00113 | 124.5% | 0.1404% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1402% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1261% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00072 | 172.2% | -0.1245% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00128 | 92.6% | -0.1186% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00099 | 112.4% | -0.1110% | -0.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00121 | 87.0% | -0.1053% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.06% against 2.02%).
- Against the market: long side 1.08% a year (Sharpe 1.09), short side 0.94% (Sharpe 0.96; positive = its names lagged the market); long share 54%. Raw: long 8.96%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.55% | 0.70 | 0.33 |
| mid | 29% | 0.59% | 0.62 | 0.33 |
| high | 43% | 0.87% | 1.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 2.3% | 1919 |
| GBX@2004-01-02 | GBX | 0.036% | 1.8% | 2517 |
| PCR@2004-01-02 | TPC | 0.029% | 1.5% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.5% | 1427 |
| KMRT@2004-01-02 | SHLD | -0.028% | -1.4% | 1490 |
| AMHC@2004-01-02 | TVTY | -0.028% | -1.4% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.027% | 1.3% | 2512 |
| LL@2007-11-09 | LL | 0.026% | 1.3% | 2075 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.3% | 2461 |
| SPLK@2012-04-19 | SPLK | 0.026% | 1.3% | 2071 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1948% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00137 | 95.1% | -0.1302% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1252% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1209% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1200% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1133% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00072 | 146.0% | -0.1049% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 130.4% | 0.1026% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00082 | 124.5% | 0.1021% | 0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00116 | -87.3% | -0.1012% | -0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **5,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
