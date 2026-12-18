# r2_pa5_two_level_resid__tri_l0

Minus the centred linear 60-session kernel of the specific residual over sd, no local leg.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.00 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.34 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 10.1% |
| cost-model cost a year | 2.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 1.35% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 0.75 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 0.75 |
| residual Sharpe after momentum and reversal | 1.00 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 0.79 |
| rank IC x 100 | 0.21 | 0.19 |
| IC t-stat | 2.10 | 1.76 |
| P&L t-stat, gross, unsmoothed | 2.88 | 2.11 |
| Sharpe, gross, best-net half-life | 1.29 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.32 |
| best-net half-life | 5 | 40 |
| style R² | 0.38 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.29 | **1.00** | 0.03 | 0.29 | 0.31 |
| unsmoothed (h0) | 1.19 | 0.85 | 0.06 | 0.48 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.30 | 0.04 | -0.10 | 0.07 | 0.24 | 0.09 | -0.53 | 0.11 | -0.15 | -0.01 | 0.13 | 0.04 | 0.08 | 0.08 | 0.38 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 1.19 | -0.85% | 3.58% | 28.4% |
| 2 | 0.38 | 1.28 | 0.83% | 1.70% | 13.5% |
| 5 | 0.51 | 1.29 | 1.00% | 1.28% | 10.1% |
| 10 | 0.47 | 1.20 | 0.87% | 1.09% | 8.7% |
| 20 | 0.41 | 1.07 | 0.76% | 0.98% | 7.7% |
| 40 | 0.38 | 0.96 | 0.73% | 0.89% | 7.1% |
| 60 | 0.33 | 0.88 | 0.66% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.23 | 0.23 | 0.21 | 0.21 | 0.18 | 0.18 | 0.16 | 0.16 | 0.17 | 0.12 | 0.12 | 0.09 | 0.08 | 0.09 | 0.08 | 0.04 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.51 | 0.17 | 1.65 | -1.74 | 1.51 | 0.17 |
| 2013 | 0.21 | 1.07 | -0.43 | 1.50 | -2.11 | 1.07 | -0.43 |
| 2014 | 0.50 | 0.69 | -0.52 | 1.16 | -1.65 | 0.69 | -0.52 |
| 2015 | 0.22 | 0.12 | -1.06 | 1.43 | -1.50 | 0.12 | -1.06 |
| 2016 | 0.21 | 1.64 | 0.64 | 1.38 | -1.10 | 1.64 | 0.64 |
| 2017 | 0.14 | 1.02 | -0.32 | 0.72 | -2.66 | 1.02 | -0.32 |
| 2018 | 0.34 | 1.49 | 0.31 | 2.54 | -0.34 | 1.49 | 0.31 |
| 2019 | -0.56 | 0.31 | -0.82 | -1.09 | -3.83 | 0.31 | -0.82 |
| 2020 | 0.56 | 2.18 | 1.83 | 1.99 | 1.36 | 2.18 | 1.83 |
| 2021 | 0.27 | 2.89 | 2.03 | 2.23 | 0.46 | 2.89 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.29

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.55% against 2.52%).
- Against the market: long side 1.17% a year (Sharpe 1.14), short side 1.35% (Sharpe 1.26; positive = its names lagged the market); long share 46%. Raw: long 9.05%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.77% | 0.91 | 0.33 |
| mid | 37% | 0.93% | 1.00 | 0.33 |
| high | 33% | 0.82% | 0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 1.5% | 1924 |
| TGI@2004-01-02 | TGI | 0.036% | 1.4% | 2517 |
| VRX@2004-01-02 | BHC | -0.030% | -1.2% | 2471 |
| PTCT@2013-06-20 | PTCT | 0.029% | 1.1% | 1714 |
| CRR@2004-01-02 | CRR | -0.028% | -1.1% | 1721 |
| GKOS@2015-06-25 | GKOS | 0.028% | 1.1% | 1231 |
| LL@2007-11-09 | LL | 0.028% | 1.1% | 2075 |
| AER@2006-11-21 | AER | 0.026% | 1.0% | 2471 |
| KMRT@2004-01-02 | SHLD | -0.026% | -1.0% | 1490 |
| HP@2004-01-02 | HP | 0.026% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1847% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00103 | 170.8% | 0.1755% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1450% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1351% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1193% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00064 | 172.2% | -0.1109% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00120 | 92.6% | -0.1109% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00135 | 74.6% | 0.1011% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00088 | 112.4% | -0.0989% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00081 | 119.6% | 0.0967% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.01% against 2.97%).
- Against the market: long side 1.54% a year (Sharpe 1.19), short side 1.43% (Sharpe 1.08; positive = its names lagged the market); long share 52%. Raw: long 9.42%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.77% | 0.83 | 0.33 |
| mid | 35% | 1.03% | 0.87 | 0.33 |
| high | 39% | 1.17% | 1.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 1.6% | 1919 |
| LL@2007-11-09 | LL | 0.034% | 1.2% | 2075 |
| GLNG@2004-01-02 | GLNG | 0.034% | 1.1% | 2461 |
| CSTM@2013-05-23 | CSTM | 0.033% | 1.1% | 1427 |
| GBX@2004-01-02 | GBX | 0.031% | 1.0% | 2517 |
| KMRT@2004-01-02 | SHLD | -0.030% | -1.0% | 1490 |
| PCR@2004-01-02 | TPC | 0.030% | 1.0% | 2517 |
| ASF@2004-01-02 | NSP | -0.028% | -0.9% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 0.9% | 2517 |
| GKOS@2015-06-25 | GKOS | 0.028% | 0.9% | 1231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1893% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1245% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1208% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1170% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00122 | 95.1% | -0.1162% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00069 | 168.1% | -0.1152% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00038 | 295.4% | -0.1133% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00142 | 74.6% | 0.1062% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00088 | 112.4% | -0.0993% | -0.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00088 | 108.0% | -0.0953% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.17 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **10,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
