# r2_nw2_news_day_continuation__ctrl_all

Control: the same score on every name (z[k], |z| >= 0.5, decayed over k+1 .. k+5), news or not.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.56 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.29 / -0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 240% / 15% / -31% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -3.03% |
| daily turnover | 12.6% |
| cost-model cost a year | 4.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -1.04% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.34 |
| residual Sharpe after momentum and reversal | -0.56 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.23 |
| rank IC x 100 | -0.02 | -0.12 |
| IC t-stat | -0.12 | -0.70 |
| P&L t-stat, gross, unsmoothed | -1.56 | -1.11 |
| Sharpe, gross, best-net half-life | -0.28 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.76 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.28 | **-0.56** | 0.72 | -0.44 | 0.76 |
| unsmoothed (h0) | -0.57 | 0.05 | -0.00 | -0.62 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.32 | 0.06 | 0.09 | -0.06 | -0.16 | 0.71 | 0.35 | 0.29 | 0.31 | -0.32 | -0.39 | -0.29 | -0.29 | 0.20 | 0.76 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.62 | -0.57 | -14.00% | 12.02% | 95.4% |
| 2 | -2.86 | -0.93 | -10.39% | 6.75% | 53.6% |
| 5 | -2.25 | -0.95 | -8.43% | 4.64% | 36.8% |
| 10 | -1.90 | -0.92 | -7.06% | 3.41% | 27.1% |
| 20 | -1.46 | -0.73 | -5.51% | 2.50% | 19.8% |
| 40 | -0.97 | -0.44 | -3.89% | 1.86% | 14.7% |
| 60 | -0.72 | -0.28 | -3.03% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.14 | 0.13 | 0.03 | -0.03 | 0.05 | 0.06 | 0.19 | 0.05 | -0.13 | -0.14 | -0.06 | 0.14 | 0.05 | -0.03 | -0.06 | -0.08 | -0.01 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | -1.89 | -2.48 | -3.39 | -11.49 | -1.89 | -2.48 |
| 2013 | 0.02 | 0.29 | -0.45 | -0.58 | -9.89 | 0.29 | -0.45 |
| 2014 | 0.39 | 0.52 | -0.09 | 2.18 | -4.22 | 0.52 | -0.09 |
| 2015 | -0.22 | 1.20 | 0.83 | -0.42 | -5.97 | 1.20 | 0.83 |
| 2016 | 0.38 | -1.60 | -2.22 | -0.27 | -5.75 | -1.60 | -2.22 |
| 2017 | -0.11 | 0.01 | -0.59 | -0.61 | -7.89 | 0.01 | -0.59 |
| 2018 | -0.46 | 0.70 | 0.14 | -1.95 | -8.25 | 0.70 | 0.14 |
| 2019 | 0.59 | -1.38 | -1.94 | 0.81 | -5.32 | -1.38 | -1.94 |
| 2020 | -0.52 | -0.72 | -0.95 | -1.67 | -3.46 | -0.72 | -0.95 |
| 2021 | 0.39 | -0.10 | -0.53 | 0.13 | -3.07 | -0.10 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.28

- Top 1% of name-days: 240% of the gross P&L (15% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.19% against -1.19%).
- Against the market: long side -0.15% a year (Sharpe -0.07), short side -1.04% (Sharpe -0.48; positive = its names lagged the market); long share 12%. Raw: long 7.71%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -0.72% | -0.54 | 0.33 |
| mid | 15% | -0.18% | -0.11 | 0.34 |
| high | 24% | -0.29% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.066% | -5.5% | 128 |
| INHX@2004-06-04 |  | -0.057% | 4.8% | 39 |
| STRP@2013-08-01 |  | 0.056% | -4.7% | 565 |
| AXSM@2015-11-19 | AXSM | 0.050% | -4.2% | 695 |
| APHA@2018-11-02 |  | 0.049% | -4.1% | 143 |
| APPY@2007-08-28 | RIOT | 0.047% | -3.9% | 439 |
| ICPT@2012-10-11 | ICPT | 0.046% | -3.8% | 2014 |
| PCYC@2004-01-02 |  | 0.040% | -3.4% | 857 |
| TNDM@2013-11-14 | TNDM | 0.040% | -3.4% | 903 |
| CLVS@2011-11-16 | CLVS | 0.039% | -3.3% | 1866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00762 | 85.8% | 0.6544% | -5.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00407 | 140.1% | -0.5705% | 4.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00171 | 281.1% | 0.4818% | -4.0% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01624 | -21.1% | 0.3420% | -2.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00264 | 110.5% | -0.2913% | 2.4% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00595 | 47.2% | 0.2808% | -2.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00246 | 109.7% | -0.2700% | 2.3% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.00706 | 32.4% | 0.2291% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2233% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00113 | 193.5% | 0.2196% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 5% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.58 (return a year -1.68% against -1.73%).
- Against the market: long side -0.91% a year (Sharpe -0.59), short side -0.82% (Sharpe -0.50; positive = its names lagged the market); long share 53%. Raw: long 6.97%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.60% | -0.50 | 0.34 |
| mid | 39% | -0.68% | -0.51 | 0.34 |
| high | 26% | -0.45% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | -0.039% | 2.3% | 2269 |
| WATT@2014-03-28 | WATT | -0.038% | 2.2% | 585 |
| HOLI@2008-08-01 | HOLI | -0.037% | 2.2% | 2304 |
| GME@2004-01-02 | GME | 0.036% | -2.1% | 2169 |
| CSTM@2013-05-23 | CSTM | -0.036% | 2.1% | 1647 |
| CTRN@2005-05-18 | CTRN | 0.033% | -1.9% | 2389 |
| BAS@2005-12-09 | BAS | -0.028% | 1.6% | 1337 |
| ICPT@2012-10-11 | ICPT | 0.028% | -1.6% | 1839 |
| CHRS@2014-11-06 | CHRS | -0.028% | 1.6% | 1397 |
| LCI@2004-01-02 | LCI | -0.027% | 1.6% | 1546 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00087 | 281.1% | 0.2437% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2138% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1956% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00157 | 121.7% | -0.1914% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00182 | 95.2% | 0.1732% | -1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00186 | -87.3% | 0.1624% | -0.9% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00187 | 85.3% | 0.1597% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1541% | 0.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00287 | 52.9% | -0.1517% | 0.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00172 | 77.5% | -0.1335% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.02 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **23,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
