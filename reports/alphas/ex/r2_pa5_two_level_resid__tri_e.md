# r2_pa5_two_level_resid__tri_e

Control for __tri: minus the same kernel of the whole PCA residual (no split), names in a cluster.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.99 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.33 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 10.2% |
| cost-model cost a year | 2.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 1.43% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 0.77 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.77 |
| residual Sharpe after momentum and reversal | 0.99 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 0.81 |
| rank IC x 100 | 0.23 | 0.22 |
| IC t-stat | 2.24 | 1.94 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.16 |
| Sharpe, gross, best-net half-life | 1.28 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.37 |
| best-net half-life | 5 | 60 |
| style R² | 0.37 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.28 | **0.99** | 0.04 | 0.31 | 0.31 |
| unsmoothed (h0) | 1.22 | 0.89 | 0.07 | 0.51 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.31 | 0.02 | -0.09 | 0.07 | 0.24 | 0.10 | -0.51 | 0.12 | -0.15 | -0.01 | 0.13 | 0.04 | 0.09 | 0.07 | 0.37 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 1.22 | -0.64% | 3.59% | 28.5% |
| 2 | 0.43 | 1.28 | 0.98% | 1.71% | 13.6% |
| 5 | 0.55 | 1.28 | 1.15% | 1.28% | 10.2% |
| 10 | 0.54 | 1.22 | 1.08% | 1.10% | 8.7% |
| 20 | 0.49 | 1.10 | 0.99% | 0.98% | 7.7% |
| 40 | 0.46 | 1.00 | 0.97% | 0.90% | 7.1% |
| 60 | 0.45 | 0.96 | 1.00% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.25 | 0.23 | 0.20 | 0.19 | 0.16 | 0.15 | 0.13 | 0.13 | 0.13 | 0.11 | 0.11 | 0.08 | 0.08 | 0.10 | 0.08 | 0.05 | 0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.29 | -0.03 | 1.42 | -1.87 | 1.29 | -0.03 |
| 2013 | 0.30 | 1.30 | -0.14 | 1.79 | -1.71 | 1.30 | -0.14 |
| 2014 | 0.41 | 0.45 | -0.68 | 0.93 | -1.69 | 0.45 | -0.68 |
| 2015 | 0.20 | 0.16 | -0.96 | 1.39 | -1.43 | 0.16 | -0.96 |
| 2016 | 0.28 | 1.72 | 0.78 | 1.45 | -0.89 | 1.72 | 0.78 |
| 2017 | 0.23 | 1.23 | -0.02 | 0.88 | -2.25 | 1.23 | -0.02 |
| 2018 | 0.35 | 1.57 | 0.46 | 2.70 | -0.05 | 1.57 | 0.46 |
| 2019 | -0.54 | 0.25 | -0.83 | -1.00 | -3.61 | 0.25 | -0.83 |
| 2020 | 0.57 | 2.14 | 1.81 | 2.01 | 1.40 | 2.14 | 1.81 |
| 2021 | 0.39 | 2.69 | 1.95 | 2.21 | 0.65 | 2.69 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.28

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.72% against 2.68%).
- Against the market: long side 1.25% a year (Sharpe 1.16), short side 1.43% (Sharpe 1.28; positive = its names lagged the market); long share 47%. Raw: long 9.13%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.80% | 0.90 | 0.33 |
| mid | 41% | 1.09% | 1.11 | 0.33 |
| high | 30% | 0.79% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 1.5% | 1986 |
| TGI@2004-01-02 | TGI | 0.036% | 1.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.030% | 1.1% | 1776 |
| VRX@2004-01-02 | BHC | -0.029% | -1.1% | 2506 |
| MRTX@2013-07-15 | MRTX | -0.027% | -1.0% | 1011 |
| LL@2007-11-09 | LL | 0.027% | 1.0% | 2075 |
| GLNG@2004-01-02 | GLNG | 0.027% | 1.0% | 2506 |
| OLG@2004-01-02 | BRS | 0.026% | 1.0% | 1742 |
| VPRT@2005-09-30 | CMPR | 0.026% | 1.0% | 2506 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.0% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1680% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1408% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1223% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1207% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00066 | 172.2% | -0.1135% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00120 | 92.6% | -0.1108% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1004% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00104 | 95.9% | 0.1001% | 0.4% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00169 | -57.2% | 0.0969% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00084 | 112.4% | -0.0942% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 3.24% against 3.20%).
- Against the market: long side 1.64% a year (Sharpe 1.23), short side 1.56% (Sharpe 1.14; positive = its names lagged the market); long share 51%. Raw: long 9.52%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.86% | 0.90 | 0.33 |
| mid | 38% | 1.21% | 0.97 | 0.33 |
| high | 36% | 1.14% | 1.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.050% | 1.6% | 1981 |
| GLNG@2004-01-02 | GLNG | 0.036% | 1.1% | 2496 |
| LL@2007-11-09 | LL | 0.034% | 1.1% | 2075 |
| CSTM@2013-05-23 | CSTM | 0.034% | 1.1% | 1551 |
| GBX@2004-01-02 | GBX | 0.032% | 1.0% | 2517 |
| TGI@2004-01-02 | TGI | 0.029% | 0.9% | 2517 |
| ASF@2004-01-02 | NSP | -0.028% | -0.9% | 2517 |
| PCR@2004-01-02 | TPC | 0.027% | 0.9% | 2515 |
| KMRT@2004-01-02 | SHLD | -0.027% | -0.8% | 1490 |
| GDOT@2010-07-22 | GDOT | 0.026% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00107 | 170.8% | 0.1823% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1240% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1215% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1184% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1144% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00037 | 295.4% | -0.1103% | -0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00062 | 168.1% | -0.1042% | -0.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00130 | 74.6% | 0.0971% | 0.3% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00181 | 52.8% | -0.0957% | -0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00084 | 112.4% | -0.0940% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.20 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **5,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
