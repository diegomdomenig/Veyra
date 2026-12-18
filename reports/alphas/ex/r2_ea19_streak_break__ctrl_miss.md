# r2_ea19_streak_break__ctrl_miss

EA19 control: misses after fewer than 4 beats (no beat streak), scored -min(|SZ|, 3); held 42 sessions, against 0 for the rest of the universe (pairs with __miss_sz).

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -711% / 14% / -113% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.15 |
| residual Sharpe after momentum and reversal | -0.01 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.15 |
| rank IC x 100 | -0.24 | 0.07 |
| IC t-stat | -2.01 | 0.56 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.40 |
| Sharpe, gross, best-net half-life | 0.15 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.01** | 0.20 | -0.03 | 0.33 |
| unsmoothed (h0) | -0.18 | -0.34 | 0.16 | -0.01 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | -0.07 | 0.03 | -0.02 | -0.08 | 0.50 | 0.06 | 0.17 | 0.16 | -0.23 | -0.23 | -0.01 | -0.14 | 0.15 | 0.34 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.18 | -1.96% | 1.41% | 11.2% |
| 2 | -0.74 | -0.03 | -1.26% | 0.96% | 7.6% |
| 5 | -0.67 | -0.09 | -1.08% | 0.70% | 5.6% |
| 10 | -0.66 | -0.17 | -1.02% | 0.52% | 4.2% |
| 20 | -0.51 | -0.09 | -0.80% | 0.42% | 3.4% |
| 40 | -0.31 | 0.07 | -0.49% | 0.37% | 2.9% |
| 60 | -0.21 | 0.15 | -0.33% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.29 | -0.27 | -0.25 | -0.24 | -0.25 | -0.24 | -0.24 | -0.22 | -0.22 | -0.20 | -0.25 | -0.23 | -0.25 | -0.28 | -0.24 | -0.31 | -0.35 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -0.03 | -0.46 | -2.01 | -2.85 | -0.03 | -0.46 |
| 2013 | -0.07 | -0.58 | -1.20 | 0.74 | -0.79 | -0.58 | -1.20 |
| 2014 | -0.46 | 1.21 | 0.69 | -0.99 | -2.41 | 1.21 | 0.69 |
| 2015 | 0.04 | 1.45 | 1.09 | 0.75 | -0.33 | 1.45 | 1.09 |
| 2016 | -0.12 | -2.45 | -2.80 | -1.69 | -2.70 | -2.45 | -2.80 |
| 2017 | 0.16 | 0.55 | 0.14 | 1.53 | 0.27 | 0.55 | 0.14 |
| 2018 | 0.03 | -0.19 | -0.60 | -1.50 | -2.58 | -0.19 | -0.60 |
| 2019 | -0.79 | -2.24 | -2.65 | -2.67 | -3.77 | -2.24 | -2.65 |
| 2020 | -0.14 | 0.35 | 0.07 | 0.67 | -0.01 | 0.35 | 0.07 |
| 2021 | -0.72 | 2.19 | 1.92 | 1.26 | 0.60 | 2.19 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -711% of the gross P&L (14% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.21% against 0.24%).
- Against the market: long side -0.07% a year (Sharpe -0.09), short side 0.31% (Sharpe 0.20; positive = its names lagged the market); long share -29%. Raw: long 7.55%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.22% | 0.26 | 0.35 |
| mid | -54% | -0.13% | -0.14 | 0.33 |
| high | 62% | 0.15% | 0.20 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.066% | -26.9% | 2393 |
| NVAX@2004-01-02 | NVAX | -0.049% | -20.2% | 985 |
| BLNK@2018-02-14 | BLNK | -0.044% | -18.1% | 336 |
| CWEI@2004-01-02 |  | -0.041% | -16.8% | 1216 |
| FTAI@2015-05-15 | FTAI | -0.040% | -16.3% | 442 |
| STRP@2013-08-01 |  | -0.037% | -15.1% | 565 |
| KPTI@2013-11-06 | KPTI | 0.036% | 14.6% | 1699 |
| MWK@2019-06-12 | ATER | 0.035% | 14.4% | 169 |
| RUN@2015-08-05 | RUN | -0.035% | -14.3% | 1300 |
| W@2014-10-02 | W | -0.034% | -14.1% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.01924 | -15.2% | 0.2920% | 12.0% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.00813 | 30.1% | -0.2452% | -10.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00137 | 168.1% | -0.2296% | -9.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02047 | 11.0% | -0.2251% | -9.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00186 | 120.1% | -0.2231% | -9.1% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.00881 | 23.0% | -0.2029% | -8.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00180 | 108.0% | -0.1943% | -8.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00127 | 151.2% | -0.1925% | -7.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00167 | 114.4% | -0.1904% | -7.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1572% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 1224% of the gross P&L (19% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.27% against -0.31%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side -0.28% (Sharpe -0.13; positive = its names lagged the market); long share 11%. Raw: long 7.59%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | -0.31% | -0.31 | 0.36 |
| mid | 121% | -0.38% | -0.36 | 0.32 |
| high | -119% | 0.37% | 0.41 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.090% | -28.5% | 2161 |
| BBBY@2004-01-02 | BBBY | -0.082% | 26.0% | 2372 |
| TSRO@2012-06-28 |  | -0.061% | 19.2% | 1407 |
| RAD@2004-01-02 | RAD | 0.058% | -18.5% | 1488 |
| SGMS@2004-01-02 | SGMS | -0.052% | 16.5% | 2393 |
| AVYA@2018-01-17 | AVYA | -0.051% | 16.2% | 756 |
| AAVL@2014-07-31 | ADVM | 0.050% | -15.9% | 650 |
| IMMU@2004-01-02 |  | -0.048% | 15.3% | 926 |
| AA@2016-11-01 | AA | 0.045% | -14.4% | 1048 |
| AZZ@2004-01-02 | AZZ | -0.044% | 14.1% | 2393 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00548 | 96.0% | -0.5263% | 16.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01120 | 43.4% | -0.4864% | 15.5% |  |
| 2020-10-16 | NAV@2004-01-02 | NAV | -0.01858 | 22.9% | -0.4248% | 13.5% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | -0.01043 | -36.4% | 0.3797% | -12.1% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.00661 | 50.7% | -0.3351% | 10.7% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | -0.01636 | 19.9% | -0.3254% | 10.3% |  |
| 2021-10-19 | TLRY@2018-07-19 | TLRY | -0.01941 | 15.8% | -0.3065% | 9.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00489 | -62.3% | 0.3046% | -9.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00226 | 134.8% | 0.3042% | -9.7% |  |
| 2020-10-14 | NAV@2004-01-02 | NAV | -0.01558 | -19.0% | 0.2965% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.18 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **49,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
