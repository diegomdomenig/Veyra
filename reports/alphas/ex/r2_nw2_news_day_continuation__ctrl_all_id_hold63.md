# r2_nw2_news_day_continuation__ctrl_all_id_hold63

Control for __id_hold63: zi[k] on every name with |z[k]| >= 0.5, held 63 sessions (the newest such day replaces older ones).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.39 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.31 / -0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 189% / 16% / -30% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -2.47% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / -0.81% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.69 | -0.41 |
| residual Sharpe after momentum and reversal | -0.39 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.27 |
| rank IC x 100 | 0.01 | -0.06 |
| IC t-stat | 0.06 | -0.39 |
| P&L t-stat, gross, unsmoothed | -1.79 | -1.31 |
| Sharpe, gross, best-net half-life | -0.26 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.26 | **-0.39** | 0.53 | -0.35 | 0.66 |
| unsmoothed (h0) | -0.69 | -0.10 | -0.01 | -0.58 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.29 | 0.06 | 0.09 | -0.07 | -0.17 | 0.66 | 0.35 | 0.27 | 0.28 | -0.29 | -0.37 | -0.28 | -0.28 | 0.17 | 0.68 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.42 | -0.69 | -12.20% | 10.06% | 79.8% |
| 2 | -2.90 | -1.03 | -9.31% | 5.77% | 45.8% |
| 5 | -2.29 | -1.00 | -7.39% | 3.93% | 31.2% |
| 10 | -1.92 | -0.92 | -6.01% | 2.87% | 22.8% |
| 20 | -1.47 | -0.71 | -4.56% | 2.10% | 16.7% |
| 40 | -0.99 | -0.43 | -3.20% | 1.56% | 12.4% |
| 60 | -0.73 | -0.26 | -2.47% | 1.34% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.08 | -0.13 | 0.06 | -0.05 | -0.07 | 0.04 | 0.06 | 0.16 | -0.00 | -0.17 | -0.11 | -0.03 | 0.08 | 0.02 | -0.01 | -0.02 | -0.05 | 0.02 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.64 | -1.73 | -2.35 | -3.96 | -11.35 | -1.73 | -2.35 |
| 2013 | 0.11 | 0.13 | -0.66 | -0.35 | -8.95 | 0.13 | -0.66 |
| 2014 | 0.35 | 0.62 | 0.01 | 1.44 | -4.48 | 0.62 | 0.01 |
| 2015 | -0.20 | 1.17 | 0.72 | -0.55 | -5.97 | 1.17 | 0.72 |
| 2016 | 0.31 | -1.01 | -1.73 | -0.70 | -5.83 | -1.01 | -1.73 |
| 2017 | -0.09 | 0.22 | -0.42 | -1.07 | -7.95 | 0.22 | -0.42 |
| 2018 | -0.48 | 0.92 | 0.33 | -2.17 | -8.03 | 0.92 | 0.33 |
| 2019 | 0.69 | -1.47 | -2.06 | 1.53 | -4.24 | -1.47 | -2.06 |
| 2020 | -0.30 | -0.86 | -1.11 | -1.55 | -3.19 | -0.86 | -1.11 |
| 2021 | 0.32 | -0.30 | -0.75 | -0.20 | -3.33 | -0.30 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.26

- Top 1% of name-days: 189% of the gross P&L (16% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -1.02% against -0.88%).
- Against the market: long side -0.07% a year (Sharpe -0.03), short side -0.81% (Sharpe -0.46; positive = its names lagged the market); long share 7%. Raw: long 7.78%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -0.50% | -0.43 | 0.34 |
| mid | 13% | -0.11% | -0.08 | 0.34 |
| high | 30% | -0.26% | -0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.125% | -14.2% | 2014 |
| STRP@2013-08-01 |  | 0.088% | -9.9% | 565 |
| ACAD@2004-05-27 | ACAD | 0.083% | -9.4% | 2245 |
| IPOC@2020-06-12 | CLOV | 0.060% | -6.8% | 128 |
| INHX@2004-06-04 |  | -0.058% | 6.6% | 40 |
| CPE@2004-01-02 | CPE | 0.054% | -6.1% | 1426 |
| ASPX@2014-02-05 |  | -0.053% | 6.0% | 82 |
| HZNP@2011-07-28 | HZNP | 0.042% | -4.8% | 2016 |
| SRNE@2013-10-25 | SRNE | -0.041% | 4.6% | 885 |
| ROSG@2007-02-27 | ROSG | -0.037% | 4.2% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00359 | 281.1% | 1.0078% | -11.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00587 | 85.8% | 0.5036% | -5.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00351 | 140.1% | -0.4919% | 5.6% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01052 | 42.9% | 0.4513% | -5.1% |  |
| 2015-03-30 | ASPX@2014-02-05 | ASPX | -0.00802 | 41.5% | -0.3333% | 3.8% |  |
| 2014-04-28 | FURX@2010-06-15 | FURX | -0.01136 | 28.6% | -0.3244% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00149 | 199.7% | 0.2967% | -3.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00454 | 64.4% | 0.2919% | -3.3% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00597 | -48.6% | 0.2900% | -3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00278 | 95.2% | 0.2646% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.69

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.70 (return a year -1.84% against -1.89%).
- Against the market: long side -0.81% a year (Sharpe -0.57), short side -1.09% (Sharpe -0.74; positive = its names lagged the market); long share 43%. Raw: long 7.06%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.52% | -0.47 | 0.34 |
| mid | 40% | -0.76% | -0.62 | 0.34 |
| high | 32% | -0.61% | -0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | -0.033% | 1.7% | 2390 |
| SAH@2004-01-02 | SAH | -0.031% | 1.6% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.031% | -1.6% | 2517 |
| LCI@2004-01-02 | LCI | -0.030% | 1.6% | 1639 |
| GCO@2004-01-02 | GCO | -0.028% | 1.5% | 2517 |
| WATT@2014-03-28 | WATT | -0.027% | 1.4% | 669 |
| CSTM@2013-05-23 | CSTM | -0.027% | 1.4% | 1702 |
| NVDA@2004-01-02 | NVDA | 0.026% | -1.4% | 2517 |
| CLF@2004-01-02 | CLF | 0.026% | -1.4% | 2223 |
| INSM@2004-01-02 | INSM | -0.026% | 1.4% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00090 | 281.1% | 0.2524% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2070% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1674% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00133 | 121.7% | -0.1615% | 0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00114 | 140.1% | -0.1600% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1519% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00126 | 112.4% | 0.1416% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1387% | 0.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00158 | 87.0% | 0.1371% | -0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00155 | -87.3% | 0.1351% | -0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.00 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **25,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
