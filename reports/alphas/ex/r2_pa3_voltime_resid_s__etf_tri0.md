# r2_pa3_voltime_resid_s__etf_tri0

Minus the centred linear 60-session kernel of PA1's out-of-sample ETF residual over sd (control, no volume).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.56 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.88% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.71 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.90 | 0.65 |
| residual Sharpe after momentum and reversal | 0.56 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.72 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.42 | 1.36 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.78 |
| Sharpe, gross, best-net half-life | 0.85 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.56** | 0.05 | 0.35 | 0.39 |
| unsmoothed (h0) | 0.90 | 0.42 | 0.06 | 0.47 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.30 | 0.02 | -0.10 | 0.07 | 0.18 | 0.03 | -0.36 | 0.09 | -0.12 | 0.01 | 0.13 | 0.06 | 0.08 | 0.03 | 0.23 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.90 | -1.42% | 3.35% | 26.6% |
| 2 | 0.07 | 0.96 | 0.15% | 1.62% | 12.8% |
| 5 | 0.18 | 0.96 | 0.33% | 1.23% | 9.8% |
| 10 | 0.14 | 0.88 | 0.26% | 1.08% | 8.6% |
| 20 | 0.12 | 0.82 | 0.22% | 1.00% | 7.9% |
| 40 | 0.19 | 0.83 | 0.35% | 0.95% | 7.5% |
| 60 | 0.24 | 0.85 | 0.46% | 0.93% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.16 | 0.16 | 0.16 | 0.15 | 0.13 | 0.10 | 0.08 | 0.08 | 0.10 | 0.08 | 0.09 | 0.07 | 0.08 | 0.09 | 0.06 | 0.03 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.65 | -1.07 | 1.16 | -2.14 | 0.81 | 0.01 |
| 2013 | 0.09 | 0.45 | -1.38 | 0.80 | -2.75 | 0.35 | -0.66 |
| 2014 | 0.31 | 1.29 | -0.16 | 1.12 | -1.50 | -1.84 | -2.56 |
| 2015 | 0.19 | 0.98 | -0.44 | 1.28 | -1.48 | -1.53 | -2.25 |
| 2016 | 0.04 | 1.05 | -0.13 | 0.64 | -1.64 | 1.09 | 0.38 |
| 2017 | 0.12 | 0.31 | -1.26 | 0.39 | -2.55 | 1.52 | 0.70 |
| 2018 | 0.21 | 1.53 | 0.13 | 1.96 | -0.69 | 0.86 | 0.05 |
| 2019 | -0.53 | -0.49 | -1.73 | -1.17 | -3.50 | 1.55 | 0.78 |
| 2020 | 0.43 | 1.67 | 1.27 | 1.68 | 1.05 | 1.78 | 1.44 |
| 2021 | 0.41 | 1.94 | 1.09 | 1.47 | -0.02 | 2.61 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.04% against 2.02%).
- Against the market: long side 1.06% a year (Sharpe 1.02), short side 0.96% (Sharpe 0.81; positive = its names lagged the market); long share 52%. Raw: long 8.94%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.44% | 0.50 | 0.33 |
| mid | 36% | 0.73% | 0.74 | 0.33 |
| high | 42% | 0.84% | 0.87 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.036% | 1.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.031% | 1.5% | 2006 |
| LL@2007-11-09 | LL | 0.031% | 1.5% | 2075 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.4% | 1558 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.4% | 1777 |
| TK@2004-01-02 | TK | -0.027% | -1.4% | 1742 |
| HP@2004-01-02 | HP | 0.026% | 1.3% | 2517 |
| GBX@2004-01-02 | GBX | 0.025% | 1.2% | 2517 |
| GME@2004-01-02 | GME | 0.024% | 1.2% | 2189 |
| VIA.B@2004-01-02 | VIAC | -0.024% | -1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1619% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1441% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00125 | 112.2% | -0.1407% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1204% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00110 | 108.0% | -0.1191% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00059 | 172.2% | -0.1017% | -0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00128 | 74.6% | 0.0958% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00041 | 230.9% | -0.0946% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00031 | 295.4% | -0.0913% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00106 | 84.4% | -0.0898% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.18% against 2.17%).
- Against the market: long side 1.14% a year (Sharpe 0.95), short side 1.03% (Sharpe 0.78; positive = its names lagged the market); long share 52%. Raw: long 9.02%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.55% | 0.58 | 0.33 |
| mid | 35% | 0.75% | 0.69 | 0.33 |
| high | 40% | 0.87% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.037% | 1.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.037% | 1.7% | 2002 |
| CSTM@2013-05-23 | CSTM | 0.036% | 1.7% | 1558 |
| LL@2007-11-09 | LL | 0.034% | 1.6% | 2075 |
| TK@2004-01-02 | TK | -0.030% | -1.4% | 1742 |
| GBX@2004-01-02 | GBX | 0.028% | 1.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.024% | -1.1% | 1423 |
| UIS@2004-01-02 | UIS | -0.023% | -1.1% | 2517 |
| VECO@2004-01-02 | VECO | 0.023% | 1.1% | 2517 |
| VIA.B@2004-01-02 | VIAC | -0.022% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1588% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1282% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1145% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 130.4% | 0.1064% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00095 | 108.0% | -0.1021% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00102 | 95.1% | -0.0972% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00054 | 168.1% | -0.0913% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00097 | 89.7% | -0.0873% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00117 | 74.6% | 0.0872% | 0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00100 | -85.4% | 0.0857% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.07 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **10,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
