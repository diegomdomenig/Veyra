# r2_pa3_voltime_resid_s__etf_tri_inv

__etf_tri0 on the ETF residual x min(dv / Vbar10, 3) (heavy days count more).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.51 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.71% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.75 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 0.87 | 0.68 |
| residual Sharpe after momentum and reversal | 0.51 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.78 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 1.40 | 1.51 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.85 |
| Sharpe, gross, best-net half-life | 0.83 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.51** | 0.05 | 0.30 | 0.36 |
| unsmoothed (h0) | 0.87 | 0.41 | 0.06 | 0.41 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | 0.06 | -0.09 | 0.04 | 0.20 | 0.04 | -0.31 | 0.10 | -0.12 | 0.01 | 0.10 | 0.02 | 0.00 | 0.06 | 0.19 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.87 | -1.19% | 2.84% | 22.6% |
| 2 | -0.05 | 0.89 | -0.10% | 1.53% | 12.1% |
| 5 | 0.01 | 0.87 | 0.02% | 1.21% | 9.6% |
| 10 | 0.00 | 0.81 | 0.01% | 1.08% | 8.5% |
| 20 | 0.05 | 0.81 | 0.09% | 0.98% | 7.8% |
| 40 | 0.15 | 0.84 | 0.25% | 0.92% | 7.3% |
| 60 | 0.18 | 0.83 | 0.31% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.05 | 0.02 | 0.02 | 0.04 | 0.02 | 0.02 | 0.01 | 0.01 | 0.04 | 0.03 | 0.01 | 0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.48 | -0.28 | 2.24 | -0.80 | 1.07 | 0.28 |
| 2013 | 0.04 | -0.15 | -1.94 | 0.14 | -2.93 | 0.81 | -0.19 |
| 2014 | 0.11 | 0.61 | -0.84 | 0.51 | -1.91 | -2.00 | -2.69 |
| 2015 | 0.03 | 0.11 | -1.26 | 0.50 | -1.82 | -1.88 | -2.59 |
| 2016 | 0.12 | 0.81 | -0.37 | 0.58 | -1.46 | 1.01 | 0.27 |
| 2017 | 0.04 | -0.05 | -1.54 | -0.12 | -2.64 | 1.12 | 0.29 |
| 2018 | 0.17 | 1.48 | 0.12 | 1.88 | -0.43 | 1.03 | 0.22 |
| 2019 | -0.47 | -0.75 | -2.03 | -1.42 | -3.58 | 1.92 | 1.15 |
| 2020 | 0.54 | 2.07 | 1.62 | 1.99 | 1.36 | 2.03 | 1.63 |
| 2021 | 0.34 | 1.72 | 0.88 | 1.37 | 0.02 | 2.19 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.68% against 1.68%).
- Against the market: long side 0.86% a year (Sharpe 0.89), short side 0.82% (Sharpe 0.80; positive = its names lagged the market); long share 51%. Raw: long 8.70%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.54% | 0.64 | 0.33 |
| mid | 33% | 0.55% | 0.61 | 0.33 |
| high | 35% | 0.59% | 0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.035% | 2.1% | 2517 |
| VRX@2004-01-02 | BHC | -0.032% | -1.9% | 2517 |
| TK@2004-01-02 | TK | -0.030% | -1.8% | 1742 |
| INSM@2004-01-02 | INSM | 0.029% | 1.7% | 2006 |
| GEB@2004-01-02 | INO | 0.029% | 1.7% | 1209 |
| LL@2007-11-09 | LL | 0.029% | 1.7% | 2075 |
| KRB@2004-01-02 | VIAC | -0.027% | -1.6% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.027% | -1.6% | 1423 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.6% | 1558 |
| GBX@2004-01-02 | GBX | 0.027% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1784% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1688% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00124 | 112.2% | -0.1388% | -0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00134 | 98.0% | 0.1310% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00083 | 151.2% | 0.1260% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00082 | 146.0% | -0.1192% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1186% | 0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00138 | 74.6% | 0.1027% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00095 | 108.0% | -0.1023% | -0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00107 | 89.7% | -0.0962% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.90% against 1.91%).
- Against the market: long side 1.01% a year (Sharpe 0.92), short side 0.89% (Sharpe 0.74; positive = its names lagged the market); long share 53%. Raw: long 8.87%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.66% | 0.74 | 0.33 |
| mid | 28% | 0.53% | 0.52 | 0.33 |
| high | 38% | 0.72% | 0.73 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.039% | 2.1% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.036% | 1.9% | 1558 |
| INSM@2004-01-02 | INSM | 0.034% | 1.8% | 2002 |
| TK@2004-01-02 | TK | -0.033% | -1.7% | 1742 |
| LL@2007-11-09 | LL | 0.032% | 1.7% | 2075 |
| VRX@2004-01-02 | BHC | -0.030% | -1.6% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.029% | -1.5% | 1423 |
| GBX@2004-01-02 | GBX | 0.029% | 1.5% | 2517 |
| HA@2004-01-02 | HA | -0.026% | -1.4% | 2322 |
| ANGI@2011-11-17 | ANGI | -0.025% | -1.3% | 1898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1611% | 0.8% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00076 | 188.8% | 0.1429% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1373% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1291% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00129 | 98.0% | 0.1268% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00083 | 151.2% | 0.1252% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1105% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1063% | 0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00112 | 89.7% | -0.1002% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00110 | -87.3% | -0.0963% | -0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.03 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **2,956**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
