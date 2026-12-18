# r2_nw2_news_day_continuation__ern

As main with earnings days included (variant d).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -229% / 15% / 27% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.44% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.15 |
| residual Sharpe after momentum and reversal | 0.11 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.31 |
| rank IC x 100 | 0.06 | 0.10 |
| IC t-stat | 1.22 | 1.74 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.46 |
| Sharpe, gross, best-net half-life | 0.27 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.11** | 0.34 | -0.06 | 0.58 |
| unsmoothed (h0) | -0.30 | -0.03 | 0.11 | -0.55 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.09 | 0.06 | -0.06 | -0.08 | 0.70 | 0.07 | 0.25 | 0.26 | -0.30 | -0.29 | -0.20 | -0.21 | 0.22 | 0.58 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.25 | -0.30 | -11.52% | 9.72% | 77.2% |
| 2 | -1.75 | -0.32 | -5.87% | 4.56% | 36.2% |
| 5 | -1.51 | -0.33 | -3.62% | 2.57% | 20.4% |
| 10 | -1.12 | -0.19 | -2.18% | 1.55% | 12.3% |
| 20 | -0.65 | 0.02 | -1.20% | 0.98% | 7.8% |
| 40 | -0.28 | 0.21 | -0.55% | 0.70% | 5.6% |
| 60 | -0.15 | 0.27 | -0.30% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.11 | 0.05 | 0.11 | 0.06 | 0.05 | 0.11 | 0.11 | 0.05 | 0.10 | 0.10 | 0.06 | 0.09 | 0.06 | 0.06 | 0.03 | -0.03 | -0.04 | -0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.24 | -0.73 | -1.57 | -4.16 | -0.24 | -0.73 |
| 2013 | 0.08 | 1.23 | 0.65 | 1.72 | -1.13 | 1.23 | 0.65 |
| 2014 | -0.08 | 0.44 | -0.11 | -0.16 | -2.89 | 0.44 | -0.11 |
| 2015 | 0.25 | 0.53 | 0.10 | 0.46 | -1.77 | 0.53 | 0.10 |
| 2016 | 0.11 | -0.40 | -0.92 | -1.40 | -3.41 | -0.40 | -0.92 |
| 2017 | 0.09 | 1.74 | 1.25 | 1.64 | -0.66 | 1.74 | 1.25 |
| 2018 | -0.08 | 0.55 | 0.11 | -1.79 | -3.88 | 0.55 | 0.11 |
| 2019 | 0.02 | -0.52 | -0.95 | -0.84 | -2.63 | -0.52 | -0.95 |
| 2020 | 0.27 | -0.46 | -0.73 | -0.09 | -1.24 | -0.46 | -0.73 |
| 2021 | 0.21 | 0.82 | 0.44 | -0.57 | -2.37 | 0.82 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -229% of the gross P&L (15% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.61% against 0.56%).
- Against the market: long side 1.00% a year (Sharpe 0.68), short side -0.44% (Sharpe -0.38; positive = its names lagged the market); long share 178%. Raw: long 8.87%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.26% | 0.29 | 0.32 |
| mid | 14% | 0.08% | 0.08 | 0.34 |
| high | 39% | 0.22% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.049% | -8.8% | 1847 |
| ACAD@2004-05-27 | ACAD | 0.041% | 7.3% | 2217 |
| IMMU@2004-01-02 |  | 0.040% | 7.2% | 909 |
| ZS@2018-03-16 | ZS | 0.040% | 7.2% | 715 |
| MGPI@2004-01-02 | MGPI | 0.039% | 6.9% | 1298 |
| X@2004-01-02 | X | -0.038% | -6.9% | 2517 |
| APPY@2007-08-28 | RIOT | 0.038% | 6.8% | 414 |
| DVAX@2004-02-19 | DVAX | 0.037% | 6.7% | 997 |
| NVDA@2004-01-02 | NVDA | 0.037% | 6.6% | 2517 |
| CLF@2004-01-02 | CLF | -0.036% | -6.5% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00154 | 295.4% | -0.4540% | -8.2% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | 0.01360 | -22.9% | -0.3114% | -5.6% |  |
| 2019-08-05 | TENB@2018-07-26 | TENB | -0.03045 | -9.6% | 0.2920% | 5.2% |  |
| 2021-03-09 | AMRS@2010-09-28 | AMRS | 0.02028 | 12.1% | 0.2458% | 4.4% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.00789 | -30.0% | -0.2364% | -4.3% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.01393 | -16.8% | 0.2335% | 4.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00360 | 64.4% | 0.2316% | 4.2% |  |
| 2021-03-12 | AMRS@2010-09-28 | AMRS | 0.01516 | 14.6% | 0.2212% | 4.0% |  |
| 2020-04-06 | MX@2011-03-11 | MX | 0.03178 | 6.8% | 0.2152% | 3.9% |  |
| 2021-03-11 | VUZI@2015-01-28 | VUZI | 0.01018 | 20.5% | 0.2087% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 158% of the gross P&L (18% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.19% against -1.55%).
- Against the market: long side -0.32% a year (Sharpe -0.08), short side -1.23% (Sharpe -0.30; positive = its names lagged the market); long share 21%. Raw: long 7.75%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.41% | -0.15 | 0.27 |
| mid | 50% | -0.78% | -0.23 | 0.31 |
| high | 23% | -0.35% | -0.13 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.480% | -31.0% | 98 |
| AVII@2004-01-02 | SRPT | -0.288% | 18.7% | 497 |
| INSY@2013-05-02 | INSY | 0.281% | -18.2% | 291 |
| DSW@2005-06-29 | DBI | -0.225% | 14.5% | 225 |
| HRTX@2014-01-23 | HRTX | -0.196% | 12.7% | 243 |
| GCO@2004-01-02 | GCO | -0.174% | 11.3% | 275 |
| HOME@2016-08-04 | HOME | -0.172% | 11.1% | 80 |
| CARA@2014-01-31 | CARA | 0.170% | -11.0% | 204 |
| AMBA@2012-10-10 | AMBA | 0.157% | -10.1% | 151 |
| TSLA@2010-06-29 | TSLA | 0.153% | -9.9% | 1226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04873 | 57.0% | 2.7772% | -18.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03123 | 73.9% | -2.3063% | 14.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.01908 | 85.2% | -1.6249% | 10.5% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | 0.05773 | -23.5% | -1.3561% | 8.8% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02493 | -50.7% | -1.2641% | 8.2% |  |
| 2021-12-31 | BBIO@2019-06-27 | BBIO | -0.08147 | 14.6% | -1.1926% | 7.7% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.03381 | -32.3% | 1.0937% | -7.1% |  |
| 2016-01-04 | TDSC@2004-01-02 | DDD | -0.08003 | 13.1% | -1.0499% | 6.8% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | 0.03385 | 30.9% | 1.0466% | -6.8% |  |
| 2017-01-04 | ICPT@2012-10-11 | ICPT | -0.18479 | 5.6% | -1.0393% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **23,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
