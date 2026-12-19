# r2_pa57_ll_big_small_ind

Industry leaders (top 30% of an sic2 by dollar volume) to followers: gamma (252-session lag slope on the leaders' residual, shrunk to the industry median) x (leaders' residual of t-1 + their overnight residual into t) / sd.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 17% / -22% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -3.75 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 15.1% |
| cost-model cost a year | 7.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.28 |
| residual Sharpe after momentum and reversal | 0.39 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.45 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.64 | -0.39 |
| P&L t-stat, gross, unsmoothed | -1.36 | -1.00 |
| Sharpe, gross, best-net half-life | 0.43 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.39** | 0.08 | -0.02 | 0.04 |
| unsmoothed (h0) | -0.40 | -0.34 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.06 | -0.02 | 0.01 | -0.05 | 0.18 | 0.04 | 0.10 | 0.02 | -0.07 | -0.08 | -0.10 | -0.05 | 0.09 | 0.05 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.13 | -0.40 | -15.31% | 14.45% | 114.7% |
| 2 | -6.24 | -0.27 | -10.06% | 9.38% | 74.5% |
| 5 | -4.10 | -0.07 | -6.67% | 6.30% | 50.0% |
| 10 | -2.81 | 0.06 | -4.64% | 4.49% | 35.6% |
| 20 | -1.83 | 0.17 | -3.13% | 3.17% | 25.2% |
| 40 | -1.00 | 0.40 | -1.79% | 2.27% | 18.0% |
| 60 | -0.75 | 0.43 | -1.37% | 1.90% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | 0.03 | 0.06 | -0.12 | -0.02 | 0.00 | -0.06 | 0.03 | 0.11 | 0.14 | 0.01 | -0.11 | 0.01 | 0.05 | 0.05 | 0.01 | -0.06 | -0.04 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 1.54 | 0.11 | -1.98 | -14.11 | 1.54 | 0.11 |
| 2013 | 0.05 | -0.60 | -2.09 | 0.25 | -13.23 | -0.60 | -2.09 |
| 2014 | 0.21 | -0.24 | -1.18 | 0.27 | -10.24 | -0.24 | -1.18 |
| 2015 | 0.12 | -0.97 | -2.18 | -0.19 | -10.86 | -0.97 | -2.18 |
| 2016 | -0.26 | 1.74 | 0.34 | -1.23 | -10.32 | 1.74 | 0.34 |
| 2017 | -0.14 | 0.06 | -1.21 | -1.37 | -13.69 | 0.06 | -1.21 |
| 2018 | -0.29 | 0.24 | -0.83 | -2.45 | -12.58 | 0.24 | -0.83 |
| 2019 | -0.18 | 0.70 | -0.29 | -0.55 | -9.26 | 0.70 | -0.29 |
| 2020 | 0.34 | 1.86 | 0.93 | 1.04 | -5.31 | 1.86 | 0.93 |
| 2021 | 0.02 | -0.41 | -1.69 | 1.10 | -9.23 | -0.41 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 27% of the gross P&L (17% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.89% against 0.78%).
- Against the market: long side 0.85% a year (Sharpe 0.54), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.71%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.81% | 0.67 | 0.41 |
| mid | -40% | -0.31% | -0.24 | 0.42 |
| high | 36% | 0.28% | 0.34 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.126% | -16.1% | 1714 |
| ACM@2007-05-10 | ACM | 0.099% | 12.6% | 2027 |
| RRC@2004-01-02 | RRC | -0.077% | -9.9% | 944 |
| CCw@2015-06-19 | CC | -0.077% | -9.9% | 665 |
| UTHR@2004-01-02 | UTHR | 0.072% | 9.2% | 2075 |
| AAOI@2013-09-26 | AAOI | 0.071% | 9.2% | 1351 |
| IMMU@2004-01-02 | IMMU | -0.071% | -9.1% | 777 |
| PI@2016-07-21 | PI | 0.070% | 9.0% | 986 |
| IT@2004-01-02 | IT | -0.065% | -8.3% | 1156 |
| SPWRA@2008-09-30 | SPWR | -0.065% | -8.3% | 1559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00452 | 295.4% | -1.3365% | -17.1% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.01196 | -46.8% | 0.5597% | 7.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00247 | 193.5% | 0.4787% | 6.1% |  |
| 2016-07-08 | JUNO@2014-12-19 | JUNO | -0.01385 | -31.9% | 0.4413% | 5.7% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | -0.01824 | -19.3% | 0.3526% | 4.5% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | -0.01284 | -27.3% | 0.3500% | 4.5% |  |
| 2013-10-25 | DECK@2004-01-02 | DECK | 0.01659 | 20.5% | 0.3395% | 4.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00330 | 98.0% | -0.3235% | -4.1% |  |
| 2021-01-06 | CHNG@2019-06-27 | CHNG | 0.01049 | 30.0% | 0.3151% | 4.0% |  |
| 2017-01-24 | ATI@2004-01-02 | ATI | 0.01002 | 31.1% | 0.3121% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 11% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.62% against -0.60%).
- Against the market: long side -0.34% a year (Sharpe -0.22), short side -0.27% (Sharpe -0.18; positive = its names lagged the market); long share 56%. Raw: long 7.54%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -0.37% | -0.34 | 0.48 |
| mid | 65% | -0.39% | -0.36 | 0.44 |
| high | -26% | 0.16% | 0.36 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTGR@2004-01-02 | NTGR | 0.059% | -9.7% | 2517 |
| AIMT@2015-08-06 | AIMT | 0.057% | -9.5% | 772 |
| PBYI@2012-10-19 | PBYI | -0.054% | 8.9% | 1387 |
| ITCI@2014-01-31 | ITCI | 0.052% | -8.6% | 1347 |
| ACLS@2004-01-02 | ACLS | 0.051% | -8.5% | 986 |
| SPPI@2004-01-02 | SPPI | -0.048% | 8.0% | 1465 |
| HRTX@2014-01-23 | HRTX | -0.046% | 7.6% | 1489 |
| FBP@2004-01-02 | FBP | -0.042% | 7.0% | 1090 |
| PETD@2004-01-02 | PDCE | 0.042% | -7.0% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.041% | 6.8% | 1487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00173 | 295.4% | -0.5114% | 8.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00223 | 171.6% | 0.3826% | -6.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00183 | 193.5% | 0.3536% | -5.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00251 | 130.4% | -0.3272% | 5.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00215 | 146.0% | 0.3142% | -5.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00253 | 88.3% | 0.2239% | -3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00229 | 96.0% | -0.2198% | 3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00171 | 112.4% | -0.1920% | 3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00122 | 151.2% | 0.1849% | -3.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00200 | 92.5% | 0.1847% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **85,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
