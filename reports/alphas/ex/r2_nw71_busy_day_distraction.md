# r2_nw71_busy_day_distraction

Hard news on a busy day: z[k] (industry-adjusted move over sigma63) of a session k with a focused hard corporate article (HARDF), not earnings (ERNX), |z| >= 0.5, times B[k], the percentile of the number of universe names with a NARROW earnings article that session among the trailing 252 sessions; decayed over rows k+1 .. k+10 (variant a).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.17 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 44% / -20% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.18 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.12 | 0.14 |
| residual Sharpe after momentum and reversal | 0.43 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.16 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.14 | 0.69 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.44 |
| Sharpe, gross, best-net half-life | 0.15 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.19 | **0.43** | 0.05 | -0.32 | 0.09 |
| unsmoothed (h0) | 0.12 | 0.38 | 0.04 | -0.43 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.04 | 0.11 | -0.05 | -0.04 | 0.33 | 0.07 | 0.12 | 0.15 | -0.13 | -0.12 | -0.06 | -0.06 | 0.09 | 0.16 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.12 | -5.58% | 5.90% | 46.9% |
| 2 | -0.71 | 0.19 | -2.81% | 3.31% | 26.3% |
| 5 | -0.67 | 0.09 | -2.12% | 2.16% | 17.2% |
| 10 | -0.65 | -0.01 | -1.71% | 1.44% | 11.5% |
| 20 | -0.52 | 0.02 | -1.16% | 0.94% | 7.5% |
| 40 | -0.32 | 0.13 | -0.64% | 0.66% | 5.2% |
| 60 | -0.27 | 0.15 | -0.53% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.06 | 0.04 | 0.01 | 0.08 | 0.04 | 0.06 | 0.02 | 0.03 | -0.03 | 0.01 | 0.01 | 0.03 | -0.00 | 0.02 | 0.02 | 0.02 | 0.02 | 0.10 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.19 | -1.15 | 0.10 | -1.47 | 0.18 | -0.32 |
| 2013 | -0.03 | -0.03 | -1.25 | -0.05 | -1.85 | 0.73 | 0.23 |
| 2014 | -0.30 | -1.21 | -2.55 | -0.91 | -2.76 | -0.87 | -1.36 |
| 2015 | 0.25 | -0.03 | -1.11 | -0.37 | -1.78 | -0.06 | -0.52 |
| 2016 | -0.14 | 0.39 | -0.53 | 0.08 | -1.15 | 0.08 | -0.36 |
| 2017 | -0.04 | 0.32 | -0.59 | 1.12 | -0.18 | 1.37 | 0.95 |
| 2018 | -0.13 | -0.89 | -1.77 | -1.71 | -3.02 | 1.07 | 0.65 |
| 2019 | -0.02 | 0.26 | -0.53 | 0.26 | -0.86 | 0.39 | -0.02 |
| 2020 | 0.26 | 1.04 | 0.45 | 0.79 | -0.05 | -0.94 | -1.27 |
| 2021 | 0.14 | 0.86 | 0.04 | 0.89 | -0.19 | 0.08 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.19

- Top 1% of name-days: 117% of the gross P&L (44% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.64% against 0.75%).
- Against the market: long side -0.95% a year (Sharpe -0.30), short side 1.71% (Sharpe 0.49; positive = its names lagged the market); long share -126%. Raw: long 6.93%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 1.17% | 0.53 | 0.24 |
| mid | 76% | 0.57% | 0.21 | 0.31 |
| high | -131% | -0.99% | -0.45 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.322% | 42.8% | 822 |
| TLRY@2018-07-19 | TLRY | -0.170% | -22.6% | 503 |
| PTIE@2004-01-02 | SAVA | -0.163% | -21.6% | 133 |
| MNK@2013-07-01 | MNK | 0.156% | 20.8% | 1257 |
| TSRO@2012-06-28 |  | -0.151% | -20.1% | 1284 |
| FSLR@2006-11-17 | FSLR | -0.141% | -18.8% | 2404 |
| ALNY@2004-05-28 | ALNY | -0.138% | -18.3% | 2517 |
| AER@2006-11-21 | AER | 0.133% | 17.7% | 1993 |
| SSYS@2004-01-02 | SSYS | 0.129% | 17.2% | 2309 |
| ALDR@2014-05-08 |  | -0.129% | -17.2% | 1093 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02816 | 51.7% | -1.4561% | -19.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02365 | 57.0% | 1.3478% | 17.9% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02677 | -39.7% | -1.0621% | -14.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00846 | 121.7% | 1.0289% | 13.7% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02118 | 45.5% | 0.9647% | 12.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00928 | 103.9% | 0.9641% | 12.8% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02287 | -40.7% | 0.9301% | 12.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.01103 | 83.9% | -0.9255% | -12.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01443 | -61.9% | 0.8941% | 11.9% |  |
| 2016-04-04 | VA@2014-11-14 | VA | 0.01900 | 41.7% | 0.7919% | 10.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -151% of the gross P&L (16% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.58% against 0.57%).
- Against the market: long side -1.23% a year (Sharpe -0.31), short side 1.81% (Sharpe 0.45; positive = its names lagged the market); long share -211%. Raw: long 6.65%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | 0.98% | 0.36 | 0.24 |
| mid | 188% | 1.08% | 0.31 | 0.31 |
| high | -258% | -1.48% | -0.53 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.532% | 92.7% | 106 |
| AVII@2004-01-02 | SRPT | -0.231% | -40.3% | 649 |
| PTIE@2004-01-02 | SAVA | -0.224% | -39.0% | 57 |
| MNK@2013-07-01 | MNK | 0.198% | 34.4% | 441 |
| RDUS@2014-06-06 | RDUS | 0.185% | 32.2% | 267 |
| RVNC@2014-02-06 | RVNC | -0.185% | -32.2% | 231 |
| LJPC@2004-01-02 | LJPC | -0.179% | -31.2% | 89 |
| CCXI@2012-02-08 | CCXI | 0.178% | 31.0% | 63 |
| ZFGN@2014-06-19 | ZFGN | -0.176% | -30.6% | 40 |
| TLRY@2018-07-19 | TLRY | -0.167% | -29.2% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05252 | 57.0% | 2.9933% | 52.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02265 | 77.5% | -1.7565% | -30.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02829 | -61.9% | 1.7524% | 30.5% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02795 | 51.7% | -1.4453% | -25.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02752 | -50.7% | -1.3957% | -24.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02316 | 57.0% | -1.3196% | -23.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01027 | 121.7% | 1.2500% | 21.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01253 | 83.4% | 1.0453% | 18.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.01969 | -51.9% | -1.0209% | -17.8% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | 0.03588 | -26.8% | -0.9613% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.01 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **80,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
