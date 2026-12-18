# r2_pa5_two_level_resid__tri_lneg

Minus the 60-session kernel of the specific residual minus 0.5 x the same kernel of gamma x local: both parts faded over 60 sessions.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.30 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 1.29% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.82 |
| best-gross half-life | 5 | 40 |
| Sharpe, gross, unsmoothed | 1.17 | 0.74 |
| residual Sharpe after momentum and reversal | 0.96 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 0.83 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 2.36 | 2.09 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.09 |
| Sharpe, gross, best-net half-life | 1.11 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.42 |
| best-net half-life | 40 | 60 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.25 | **0.96** | 0.03 | 0.30 | 0.31 |
| unsmoothed (h0) | 1.17 | 0.81 | 0.06 | 0.48 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.30 | 0.05 | -0.13 | 0.05 | 0.26 | -0.04 | -0.41 | 0.03 | -0.21 | 0.06 | 0.15 | 0.12 | 0.11 | 0.03 | 0.29 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 1.17 | -1.03% | 3.72% | 29.5% |
| 2 | 0.33 | 1.23 | 0.73% | 1.75% | 13.9% |
| 5 | 0.49 | 1.25 | 1.00% | 1.30% | 10.3% |
| 10 | 0.51 | 1.21 | 0.99% | 1.10% | 8.8% |
| 20 | 0.51 | 1.15 | 0.99% | 0.98% | 7.8% |
| 40 | 0.54 | 1.11 | 1.07% | 0.88% | 7.0% |
| 60 | 0.50 | 1.04 | 1.02% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.25 | 0.23 | 0.21 | 0.20 | 0.17 | 0.17 | 0.15 | 0.14 | 0.15 | 0.12 | 0.12 | 0.09 | 0.09 | 0.10 | 0.10 | 0.06 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.40 | 0.09 | 1.36 | -1.96 | 2.23 | 1.43 |
| 2013 | 0.32 | 1.49 | 0.04 | 2.00 | -1.65 | 1.17 | 0.17 |
| 2014 | 0.42 | -0.07 | -1.24 | 0.68 | -2.10 | -1.27 | -2.00 |
| 2015 | 0.18 | 0.03 | -1.09 | 1.22 | -1.74 | -0.89 | -1.58 |
| 2016 | 0.31 | 1.78 | 0.81 | 1.59 | -0.85 | 1.75 | 1.05 |
| 2017 | 0.19 | 0.78 | -0.47 | 0.46 | -2.78 | 1.53 | 0.73 |
| 2018 | 0.38 | 1.71 | 0.58 | 2.60 | -0.33 | 0.69 | -0.12 |
| 2019 | -0.44 | 0.28 | -0.81 | -1.03 | -3.68 | 1.56 | 0.85 |
| 2020 | 0.54 | 2.24 | 1.90 | 1.99 | 1.34 | 1.89 | 1.61 |
| 2021 | 0.39 | 2.60 | 1.77 | 2.10 | 0.30 | 2.30 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.25

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.59% against 2.55%).
- Against the market: long side 1.19% a year (Sharpe 1.12), short side 1.36% (Sharpe 1.23; positive = its names lagged the market); long share 47%. Raw: long 9.07%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.73% | 0.84 | 0.33 |
| mid | 38% | 0.97% | 0.99 | 0.33 |
| high | 33% | 0.85% | 0.88 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 1.7% | 1924 |
| TGI@2004-01-02 | TGI | 0.037% | 1.5% | 2517 |
| VRX@2004-01-02 | BHC | -0.029% | -1.1% | 2471 |
| VPRT@2005-09-30 | CMPR | 0.028% | 1.1% | 2471 |
| GKOS@2015-06-25 | GKOS | 0.028% | 1.1% | 1231 |
| OLG@2004-01-02 | BRS | 0.028% | 1.1% | 1742 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.1% | 1714 |
| KRA@2009-12-17 | KRA | -0.026% | -1.0% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.026% | 1.0% | 2512 |
| GLNG@2004-01-02 | GLNG | 0.025% | 1.0% | 2471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1769% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1688% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1629% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1451% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1268% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1189% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1065% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00035 | 295.4% | -0.1031% | -0.4% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00142 | 70.5% | 0.1000% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00066 | 151.2% | 0.0998% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.97% against 2.93%).
- Against the market: long side 1.55% a year (Sharpe 1.20), short side 1.39% (Sharpe 1.04; positive = its names lagged the market); long share 53%. Raw: long 9.43%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.76% | 0.81 | 0.33 |
| mid | 35% | 1.02% | 0.85 | 0.33 |
| high | 39% | 1.15% | 1.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.045% | 1.6% | 1427 |
| INSM@2004-01-02 | INSM | 0.042% | 1.4% | 1919 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2461 |
| LL@2007-11-09 | LL | 0.032% | 1.1% | 2075 |
| TGI@2004-01-02 | TGI | 0.029% | 1.0% | 2517 |
| TK@2004-01-02 | TK | -0.028% | -0.9% | 1686 |
| VPRT@2005-09-30 | CMPR | 0.026% | 0.9% | 2461 |
| TEX@2004-01-02 | TEX | 0.026% | 0.9% | 2517 |
| PTLA@2013-05-22 | PTLA | 0.026% | 0.9% | 1245 |
| GDOT@2010-07-22 | GDOT | 0.025% | 0.9% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00126 | 151.2% | 0.1900% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00100 | 170.8% | 0.1710% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1400% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1295% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1166% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1153% | 0.4% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00137 | 70.5% | 0.0963% | 0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00072 | 130.0% | 0.0935% | 0.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00125 | 74.6% | 0.0931% | 0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00106 | -87.3% | -0.0923% | -0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.21 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **10,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
