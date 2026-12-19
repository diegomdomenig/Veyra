# r2_nw71_busy_day_distraction__ctrl_all

Control: z[k] B[k] on every name with |z[k]| >= 0.5, news or not, decayed over rows k+1 .. k+10.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.47 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.26 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 272% / 15% / -55% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -2.54% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / -0.80% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.59 | -0.37 |
| residual Sharpe after momentum and reversal | -0.47 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.24 |
| rank IC x 100 | -0.03 | -0.14 |
| IC t-stat | -0.23 | -0.89 |
| P&L t-stat, gross, unsmoothed | -1.64 | -1.21 |
| Sharpe, gross, best-net half-life | -0.23 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.23 | **-0.47** | 0.65 | -0.37 | 0.75 |
| unsmoothed (h0) | -0.59 | 0.02 | -0.00 | -0.60 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.31 | 0.05 | 0.10 | -0.06 | -0.17 | 0.71 | 0.33 | 0.29 | 0.33 | -0.32 | -0.37 | -0.28 | -0.28 | 0.19 | 0.75 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.62 | -0.59 | -13.52% | 11.54% | 91.6% |
| 2 | -2.80 | -0.91 | -9.64% | 6.27% | 49.7% |
| 5 | -2.19 | -0.90 | -7.61% | 4.22% | 33.5% |
| 10 | -1.83 | -0.86 | -6.23% | 3.06% | 24.3% |
| 20 | -1.38 | -0.66 | -4.74% | 2.22% | 17.6% |
| 40 | -0.91 | -0.38 | -3.28% | 1.64% | 13.1% |
| 60 | -0.67 | -0.23 | -2.54% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.13 | 0.09 | 0.08 | 0.01 | 0.07 | 0.06 | 0.14 | 0.01 | -0.13 | -0.12 | -0.06 | 0.13 | 0.07 | 0.01 | -0.01 | -0.05 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -1.66 | -2.25 | -2.80 | -10.81 | -1.66 | -2.25 |
| 2013 | -0.14 | 0.07 | -0.67 | -0.84 | -10.13 | 0.07 | -0.67 |
| 2014 | 0.38 | 0.44 | -0.21 | 1.91 | -4.64 | 0.44 | -0.21 |
| 2015 | -0.29 | 1.04 | 0.62 | -0.65 | -6.33 | 1.04 | 0.62 |
| 2016 | 0.36 | -1.16 | -1.80 | -0.08 | -5.71 | -1.16 | -1.80 |
| 2017 | 0.06 | 0.18 | -0.39 | -0.30 | -7.85 | 0.18 | -0.39 |
| 2018 | -0.47 | 0.84 | 0.30 | -1.97 | -8.32 | 0.84 | 0.30 |
| 2019 | 0.54 | -1.00 | -1.52 | 0.81 | -5.05 | -1.00 | -1.52 |
| 2020 | -0.60 | -0.84 | -1.07 | -1.80 | -3.54 | -0.84 | -1.07 |
| 2021 | 0.35 | 0.07 | -0.36 | 0.14 | -3.02 | 0.07 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.23

- Top 1% of name-days: 272% of the gross P&L (15% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.97% against -0.88%).
- Against the market: long side -0.08% a year (Sharpe -0.04), short side -0.80% (Sharpe -0.42; positive = its names lagged the market); long share 9%. Raw: long 7.78%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | -0.64% | -0.52 | 0.33 |
| mid | -11% | 0.10% | 0.06 | 0.34 |
| high | 38% | -0.34% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.085% | -9.6% | 2014 |
| IPOC@2020-06-12 | CLOV | 0.063% | -7.1% | 128 |
| CLVS@2011-11-16 | CLVS | 0.047% | -5.4% | 1866 |
| APHA@2018-11-02 |  | 0.046% | -5.2% | 143 |
| BCEI@2011-12-15 |  | 0.044% | -5.0% | 1590 |
| AXSM@2015-11-19 | AXSM | 0.044% | -4.9% | 695 |
| STRP@2013-08-01 |  | 0.042% | -4.8% | 565 |
| GME@2004-01-02 | GME | 0.039% | -4.5% | 2285 |
| DVAX@2004-02-19 | DVAX | 0.038% | -4.3% | 1029 |
| CPE@2004-01-02 | CPE | 0.037% | -4.2% | 1426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00269 | 281.1% | 0.7571% | -8.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00753 | 85.8% | 0.6459% | -7.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00186 | 193.5% | 0.3597% | -4.1% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01446 | -21.1% | 0.3043% | -3.4% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00542 | 47.2% | 0.2557% | -2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00181 | 140.1% | -0.2537% | 2.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00222 | 110.5% | -0.2452% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2196% | 2.5% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.00665 | 32.4% | 0.2158% | -2.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00190 | 109.7% | -0.2090% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 18% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -1.71% against -1.73%).
- Against the market: long side -0.97% a year (Sharpe -0.64), short side -0.76% (Sharpe -0.48; positive = its names lagged the market); long share 56%. Raw: long 6.90%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.56% | -0.49 | 0.34 |
| mid | 38% | -0.65% | -0.50 | 0.34 |
| high | 30% | -0.51% | -0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.053% | -3.1% | 2266 |
| GCO@2004-01-02 | GCO | -0.036% | 2.1% | 2455 |
| ICPT@2012-10-11 | ICPT | 0.034% | -2.0% | 1947 |
| IHP@2004-01-02 | DIN | -0.034% | 2.0% | 2505 |
| CSTM@2013-05-23 | CSTM | -0.031% | 1.8% | 1699 |
| CLF@2004-01-02 | CLF | 0.030% | -1.8% | 2220 |
| WATT@2014-03-28 | WATT | -0.029% | 1.7% | 645 |
| HOLI@2008-08-01 | HOLI | -0.029% | 1.7% | 2387 |
| AMBC@2013-05-01 | AMBC | 0.028% | -1.6% | 1920 |
| CTRN@2005-05-18 | CTRN | 0.027% | -1.6% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00102 | 281.1% | 0.2859% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2273% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00142 | 121.7% | -0.1728% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00178 | 95.2% | 0.1695% | -1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00184 | -87.3% | 0.1608% | -0.9% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00184 | 85.3% | 0.1566% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1444% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00125 | 112.4% | 0.1407% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1360% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00120 | 112.2% | 0.1350% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.00 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **81,573**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
