# r2_ma21_release_morning_gap__plain

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: the catalogue's main not orthogonalised to e_on (doubt test: own-gap reversal).

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.02 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.10 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 203% / 12% / 288% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -1.76 |
| IC t-stat (Newey-West, 10 lags) | -3.74 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0042 / -3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.55 | -0.74 |
| residual Sharpe after momentum and reversal | -0.02 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.10 |
| rank IC x 100 | -0.40 | -0.63 |
| IC t-stat | -3.74 | -3.90 |
| P&L t-stat, gross, unsmoothed | -1.96 | -2.76 |
| Sharpe, gross, best-net half-life | 0.05 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.54 |
| best-net half-life | 60 | 40 |
| style R² | 0.18 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.08 | **-0.02** | 0.10 | -0.01 | 0.10 |
| unsmoothed (h0) | -0.55 | -0.57 | -0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.16 | -0.02 | 0.07 | -0.04 | 0.26 | 0.04 | 0.18 | 0.03 | -0.21 | -0.23 | -0.24 | -0.18 | 0.19 | 0.18 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.61 | -0.55 | -4.42% | 3.86% | 30.7% |
| 2 | -3.07 | -0.55 | -3.93% | 3.09% | 24.5% |
| 5 | -1.89 | -0.24 | -2.79% | 2.20% | 17.5% |
| 10 | -1.09 | 0.02 | -1.62% | 1.40% | 11.1% |
| 20 | -0.85 | -0.03 | -1.20% | 0.91% | 7.2% |
| 40 | -0.57 | 0.08 | -0.81% | 0.68% | 5.4% |
| 60 | -0.55 | 0.05 | -0.77% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.32 | -0.05 | 0.03 | -0.12 | -0.03 | 0.13 | 0.26 | 0.05 | -0.24 | -0.11 | -0.01 | -0.15 | -0.03 | 0.11 | 0.04 | 0.00 | 0.24 | 0.25 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.54 | -0.58 | 1.00 | -5.21 | 0.45 | -0.57 |
| 2013 | 0.03 | 0.91 | -0.00 | 0.02 | -5.69 | 0.86 | 0.03 |
| 2014 | -0.46 | 0.11 | -0.97 | -0.50 | -6.97 | -0.04 | -1.03 |
| 2015 | -0.34 | 0.47 | -0.30 | -0.64 | -6.39 | 0.42 | -0.27 |
| 2016 | -0.79 | -0.32 | -1.44 | -0.73 | -5.83 | -0.28 | -1.26 |
| 2017 | -0.09 | -0.16 | -1.20 | -0.11 | -4.95 | -0.99 | -1.92 |
| 2018 | -0.09 | 1.25 | 0.63 | -0.95 | -6.95 | 1.19 | 0.61 |
| 2019 | -0.75 | 0.24 | -0.58 | -1.83 | -6.30 | 0.28 | -0.44 |
| 2020 | -0.92 | 1.00 | 0.67 | -0.80 | -2.84 | 1.12 | 0.81 |
| 2021 | -0.71 | -2.14 | -2.56 | -0.66 | -3.85 | -2.08 | -2.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.08

- Top 1% of name-days: 203% of the gross P&L (12% of the absolute contributions); top 10 names: 288%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.14% against 0.12%).
- Against the market: long side 0.42% a year (Sharpe 0.42), short side -0.31% (Sharpe -0.26; positive = its names lagged the market); long share 382%. Raw: long 8.29%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 0.16% | 0.16 | 0.31 |
| mid | -356% | -0.42% | -0.47 | 0.32 |
| high | 319% | 0.38% | 0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.075% | 64.0% | 902 |
| OPK@2007-06-13 | OPK | 0.061% | 51.3% | 1223 |
| HERO@2005-10-27 | HERO | 0.058% | 49.5% | 327 |
| PTEN@2004-01-02 | PTEN | -0.053% | -44.9% | 2094 |
| EXEL@2004-01-02 | EXEL | 0.052% | 44.5% | 1649 |
| LPI@2011-12-15 | LPI | 0.048% | 41.1% | 1277 |
| CDE@2004-01-02 | CDE | 0.048% | 41.0% | 1964 |
| ABD@2005-08-17 | ACCO | 0.047% | 39.9% | 2450 |
| MCRI@2004-01-02 | MCRI | 0.037% | 31.0% | 440 |
| ROCK@2004-01-02 | ROCK | -0.035% | -29.8% | 1506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-08 | SWB@2004-01-02 | SWHC | 0.01297 | -14.7% | -0.1905% | -16.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00197 | 95.9% | -0.1895% | -16.1% |  |
| 2020-08-27 | OPK@2007-06-13 | OPK | -0.01014 | -17.7% | 0.1790% | 15.2% |  |
| 2019-08-07 | LC@2014-12-11 | LC | -0.01214 | 14.0% | -0.1700% | -14.4% |  |
| 2016-11-11 | GORO@2010-08-30 | GORO | 0.01091 | -14.2% | -0.1552% | -13.2% |  |
| 2016-02-18 | ROCK@2004-01-02 | ROCK | -0.00617 | 25.1% | -0.1547% | -13.1% |  |
| 2012-04-23 | CEDC@2004-01-02 | CEDC | 0.00996 | 14.1% | 0.1406% | 11.9% |  |
| 2021-08-27 | LPI@2011-12-15 | LPI | 0.01078 | 12.9% | 0.1388% | 11.8% |  |
| 2013-10-18 | VNDA@2006-04-12 | VNDA | -0.00776 | -17.6% | 0.1365% | 11.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00092 | 146.0% | 0.1350% | 11.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: -17% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -0.45% against -0.47%).
- Against the market: long side -0.37% a year (Sharpe -0.58), short side -0.10% (Sharpe -0.15; positive = its names lagged the market); long share 78%. Raw: long 1.88%, short -2.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | 0.20% | 0.31 | 0.10 |
| mid | 66% | -0.31% | -0.60 | 0.11 |
| high | 77% | -0.36% | -0.52 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | -0.021% | 4.5% | 839 |
| PVAC@2016-12-28 | PVAC | 0.019% | -4.1% | 50 |
| LL@2007-11-09 | LL | 0.019% | -4.1% | 679 |
| KBH@2004-01-02 | KBH | -0.018% | 3.8% | 839 |
| XEC@2004-01-02 |  | -0.017% | 3.7% | 825 |
| IMMU@2004-01-02 |  | -0.016% | 3.5% | 209 |
| STRA@2004-01-02 | STRA | 0.016% | -3.4% | 839 |
| CMA@2004-01-02 | CMA | -0.016% | 3.4% | 839 |
| UTHR@2004-01-02 | UTHR | -0.016% | 3.4% | 839 |
| LNC@2004-01-02 | LNC | -0.015% | 3.2% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00124 | 146.0% | 0.1811% | -3.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1360% | 2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00091 | 124.5% | -0.1131% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00095 | 114.4% | 0.1087% | -2.3% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00138 | 69.1% | 0.0951% | -2.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00085 | 99.8% | -0.0845% | 1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00073 | 112.4% | -0.0824% | 1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00127 | -64.1% | -0.0816% | 1.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00092 | 83.9% | -0.0771% | 1.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00125 | -61.3% | -0.0767% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.41 | -0.86 |

## Trials

Trials in this window, every evaluation counted: **41,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
