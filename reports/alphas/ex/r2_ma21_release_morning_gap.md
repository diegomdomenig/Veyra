# r2_ma21_release_morning_gap

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: event exposure (slope of the event day's e on the TLT overnight shock over the last 100 event days) x TLT's overnight shock, orthogonal to e_on, hold 2 (the catalogue's main).

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.00 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.11 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 193% / 12% / 190% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -1.75 |
| IC t-stat (Newey-West, 10 lags) | -3.68 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -3.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.12 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.56 | -0.76 |
| residual Sharpe after momentum and reversal | -0.00 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | -0.10 |
| rank IC x 100 | -0.40 | -0.63 |
| IC t-stat | -3.68 | -3.88 |
| P&L t-stat, gross, unsmoothed | -1.95 | -2.75 |
| Sharpe, gross, best-net half-life | 0.07 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.53 |
| best-net half-life | 60 | 40 |
| style R² | 0.18 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.10 | **-0.00** | 0.09 | -0.01 | 0.09 |
| unsmoothed (h0) | -0.56 | -0.58 | -0.01 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.15 | -0.02 | 0.07 | -0.04 | 0.26 | 0.04 | 0.17 | 0.03 | -0.21 | -0.22 | -0.24 | -0.17 | 0.19 | 0.18 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.65 | -0.56 | -4.43% | 3.87% | 30.7% |
| 2 | -3.03 | -0.47 | -3.84% | 3.10% | 24.6% |
| 5 | -1.84 | -0.19 | -2.72% | 2.21% | 17.6% |
| 10 | -1.07 | 0.04 | -1.59% | 1.40% | 11.1% |
| 20 | -0.84 | -0.01 | -1.18% | 0.91% | 7.2% |
| 40 | -0.56 | 0.10 | -0.79% | 0.68% | 5.4% |
| 60 | -0.53 | 0.07 | -0.75% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.31 | -0.05 | 0.02 | -0.12 | -0.04 | 0.12 | 0.26 | 0.06 | -0.23 | -0.10 | 0.00 | -0.16 | -0.04 | 0.11 | 0.03 | -0.01 | 0.23 | 0.25 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.46 | -0.67 | 1.03 | -5.19 | 0.42 | -0.62 |
| 2013 | 0.03 | 0.96 | 0.04 | 0.01 | -5.73 | 0.90 | 0.07 |
| 2014 | -0.47 | 0.07 | -1.02 | -0.63 | -7.04 | -0.08 | -1.07 |
| 2015 | -0.32 | 0.47 | -0.29 | -0.58 | -6.51 | 0.44 | -0.25 |
| 2016 | -0.76 | -0.40 | -1.53 | -0.66 | -5.78 | -0.40 | -1.39 |
| 2017 | -0.11 | -0.06 | -1.09 | -0.15 | -4.99 | -0.90 | -1.84 |
| 2018 | -0.09 | 1.21 | 0.59 | -0.95 | -6.91 | 1.16 | 0.57 |
| 2019 | -0.75 | 0.32 | -0.50 | -1.86 | -6.32 | 0.35 | -0.36 |
| 2020 | -0.88 | 1.11 | 0.78 | -0.81 | -2.88 | 1.24 | 0.92 |
| 2021 | -0.72 | -2.16 | -2.57 | -0.70 | -3.93 | -2.10 | -2.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.10

- Top 1% of name-days: 193% of the gross P&L (12% of the absolute contributions); top 10 names: 190%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.15% against 0.14%).
- Against the market: long side 0.42% a year (Sharpe 0.43), short side -0.29% (Sharpe -0.24; positive = its names lagged the market); long share 323%. Raw: long 8.29%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | 0.15% | 0.15 | 0.31 |
| mid | -295% | -0.41% | -0.47 | 0.32 |
| high | 286% | 0.40% | 0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.076% | 54.2% | 902 |
| HERO@2005-10-27 | HERO | 0.059% | 42.2% | 327 |
| OPK@2007-06-13 | OPK | 0.059% | 42.0% | 1223 |
| PTEN@2004-01-02 | PTEN | -0.053% | -37.7% | 2094 |
| EXEL@2004-01-02 | EXEL | 0.051% | 36.5% | 1649 |
| LPI@2011-12-15 | LPI | 0.049% | 35.1% | 1277 |
| CDE@2004-01-02 | CDE | 0.048% | 34.6% | 1964 |
| ABD@2005-08-17 | ACCO | 0.047% | 33.4% | 2450 |
| ROCK@2004-01-02 | ROCK | -0.035% | -25.2% | 1506 |
| SPWRA@2008-09-30 | SPWR | -0.035% | -24.7% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00201 | 95.9% | -0.1927% | -13.8% |  |
| 2012-05-08 | SWB@2004-01-02 | SWHC | 0.01310 | -14.7% | -0.1924% | -13.8% |  |
| 2020-08-27 | OPK@2007-06-13 | OPK | -0.01004 | -17.7% | 0.1773% | 12.7% |  |
| 2019-08-07 | LC@2014-12-11 | LC | -0.01218 | 14.0% | -0.1705% | -12.2% |  |
| 2016-11-11 | GORO@2010-08-30 | GORO | 0.01087 | -14.2% | -0.1546% | -11.1% |  |
| 2016-02-18 | ROCK@2004-01-02 | ROCK | -0.00614 | 25.1% | -0.1541% | -11.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1430% | -10.2% |  |
| 2021-08-27 | LPI@2011-12-15 | LPI | 0.01072 | 12.9% | 0.1380% | 9.9% |  |
| 2013-10-18 | VNDA@2006-04-12 | VNDA | -0.00780 | -17.6% | 0.1371% | 9.8% |  |
| 2012-04-23 | CEDC@2004-01-02 | CEDC | 0.00955 | 14.1% | 0.1348% | 9.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.56

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -0.46% against -0.48%).
- Against the market: long side -0.37% a year (Sharpe -0.59), short side -0.10% (Sharpe -0.16; positive = its names lagged the market); long share 78%. Raw: long 1.88%, short -2.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | 0.18% | 0.27 | 0.10 |
| mid | 64% | -0.31% | -0.60 | 0.11 |
| high | 73% | -0.35% | -0.51 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | -0.022% | 4.6% | 839 |
| LL@2007-11-09 | LL | 0.020% | -4.2% | 679 |
| PVAC@2016-12-28 | PVAC | 0.019% | -4.0% | 50 |
| IMMU@2004-01-02 | IMMU | -0.019% | 4.0% | 207 |
| KBH@2004-01-02 | KBH | -0.017% | 3.6% | 839 |
| XEC@2004-01-02 | XEC | -0.017% | 3.6% | 817 |
| GES@2004-01-02 | GES | -0.016% | 3.4% | 839 |
| STRA@2004-01-02 | STRA | 0.016% | -3.4% | 839 |
| CMA@2004-01-02 | CMA | -0.016% | 3.3% | 839 |
| UTHR@2004-01-02 | UTHR | -0.016% | 3.3% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00121 | 146.0% | 0.1763% | -3.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1360% | 2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00090 | 124.5% | -0.1124% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00095 | 114.4% | 0.1088% | -2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00106 | 99.8% | -0.1061% | 2.2% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00137 | 69.1% | 0.0949% | -2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00074 | 112.4% | -0.0832% | 1.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00125 | -64.1% | -0.0802% | 1.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00127 | -61.3% | -0.0779% | 1.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00103 | 73.1% | 0.0754% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.41 | -0.84 |

## Trials

Trials in this window, every evaluation counted: **41,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
