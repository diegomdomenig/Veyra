# r2_nw71_busy_day_distraction__1530

[1530] a focused hard corporate article known by 15:30 of t (not earnings), |z1530[t]| >= 0.5: z1530[t] B at row t, then z[t] B decayed over t+1 .. t+9; B from the names with a NARROW earnings article known by 15:30 of t.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.59 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.30 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 44% / 16% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.32 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.14 | 0.25 |
| residual Sharpe after momentum and reversal | 0.59 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.29 |
| rank IC x 100 | -0.08 | -0.02 |
| IC t-stat | -1.80 | -0.43 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.76 |
| Sharpe, gross, best-net half-life | 0.25 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.31 | **0.59** | 0.05 | -0.38 | 0.12 |
| unsmoothed (h0) | 0.14 | 0.41 | 0.06 | -0.49 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.04 | 0.10 | -0.06 | -0.04 | 0.34 | 0.10 | 0.12 | 0.15 | -0.13 | -0.13 | -0.06 | -0.06 | 0.10 | 0.16 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.14 | -5.51% | 6.01% | 47.7% |
| 2 | -0.56 | 0.31 | -2.31% | 3.33% | 26.4% |
| 5 | -0.47 | 0.26 | -1.56% | 2.16% | 17.2% |
| 10 | -0.48 | 0.15 | -1.29% | 1.44% | 11.4% |
| 20 | -0.39 | 0.14 | -0.88% | 0.94% | 7.4% |
| 40 | -0.19 | 0.25 | -0.39% | 0.65% | 5.1% |
| 60 | -0.16 | 0.25 | -0.31% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.01 | 0.03 | 0.05 | 0.03 | 0.06 | 0.04 | 0.09 | 0.07 | 0.03 | 0.01 | 0.03 | 0.05 | 0.07 | 0.03 | 0.05 | 0.04 | 0.04 | 0.02 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.11 | -1.04 | -0.21 | -1.55 | 0.67 | 0.18 |
| 2013 | 0.13 | 0.34 | -0.87 | 0.67 | -0.99 | 1.18 | 0.70 |
| 2014 | -0.42 | -0.82 | -2.09 | -0.71 | -2.31 | -0.60 | -1.08 |
| 2015 | 0.00 | -0.24 | -1.27 | -0.88 | -2.24 | -0.49 | -0.90 |
| 2016 | -0.31 | -0.22 | -1.08 | -1.06 | -2.19 | -0.15 | -0.60 |
| 2017 | -0.06 | 0.73 | -0.17 | 1.50 | 0.16 | 1.43 | 1.02 |
| 2018 | -0.10 | -1.12 | -2.09 | -1.49 | -2.88 | 1.06 | 0.65 |
| 2019 | -0.23 | 0.57 | -0.20 | 1.11 | 0.02 | 0.63 | 0.21 |
| 2020 | 0.17 | 1.22 | 0.64 | 0.32 | -0.45 | -0.77 | -1.11 |
| 2021 | -0.08 | 1.29 | 0.56 | 1.39 | 0.44 | 0.17 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.31

- Top 1% of name-days: 133% of the gross P&L (44% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.15% against 1.27%).
- Against the market: long side -1.10% a year (Sharpe -0.33), short side 2.37% (Sharpe 0.68; positive = its names lagged the market); long share -86%. Raw: long 6.77%, short -5.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 1.45% | 0.63 | 0.24 |
| mid | 69% | 0.87% | 0.31 | 0.31 |
| high | -83% | -1.06% | -0.47 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.401% | 31.7% | 754 |
| MNK@2013-07-01 | MNK | 0.178% | 14.0% | 1258 |
| FSLR@2006-11-17 | FSLR | -0.160% | -12.6% | 2371 |
| TLRY@2018-07-19 | TLRY | -0.160% | -12.6% | 505 |
| AVII@2004-01-02 | SRPT | -0.159% | -12.5% | 2202 |
| PTIE@2004-01-02 | SAVA | -0.156% | -12.3% | 134 |
| CCXI@2012-02-08 | CCXI | 0.144% | 11.4% | 393 |
| SLDB@2018-01-26 | SLDB | -0.142% | -11.2% | 63 |
| AER@2006-11-21 | AER | 0.133% | 10.5% | 2032 |
| SSYS@2004-01-02 | SSYS | 0.127% | 10.0% | 2240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03055 | 57.0% | 1.7413% | 13.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02984 | 51.7% | -1.5428% | -12.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02170 | -61.9% | 1.3444% | 10.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01001 | 121.7% | 1.2178% | 9.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01374 | 77.5% | -1.0657% | -8.4% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02461 | -39.7% | -0.9761% | -7.7% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02123 | 45.5% | 0.9667% | 7.6% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01380 | 68.1% | 0.9395% | 7.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.01031 | 83.9% | -0.8653% | -6.8% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.01477 | 55.9% | -0.8252% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -3% of the gross P&L (17% of the absolute contributions); top 10 names: 130%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.70% against 0.75%).
- Against the market: long side -1.45% a year (Sharpe -0.34), short side 2.20% (Sharpe 0.51; positive = its names lagged the market); long share -195%. Raw: long 6.42%, short -5.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | 1.47% | 0.48 | 0.23 |
| mid | 142% | 1.06% | 0.29 | 0.31 |
| high | -238% | -1.78% | -0.63 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.605% | 80.8% | 96 |
| AVII@2004-01-02 | SRPT | -0.362% | -48.3% | 684 |
| MNK@2013-07-01 | MNK | 0.209% | 27.9% | 462 |
| SLDB@2018-01-26 | SLDB | -0.209% | -27.9% | 20 |
| EBS@2006-11-15 | EBS | 0.208% | 27.8% | 519 |
| ZFGN@2014-06-19 | ZFGN | -0.206% | -27.5% | 31 |
| CCXI@2012-02-08 | CCXI | 0.194% | 25.9% | 63 |
| MRNA@2018-12-07 | MRNA | 0.190% | 25.3% | 382 |
| SGMS@2004-01-02 | SGMS | 0.177% | 23.7% | 559 |
| ICPT@2012-10-11 | ICPT | 0.166% | 22.2% | 386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04916 | 57.0% | 2.8021% | 37.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02918 | 68.1% | 1.9862% | 26.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03118 | -61.9% | 1.9319% | 25.8% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.02780 | 61.6% | 1.7125% | 22.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02004 | 77.5% | -1.5537% | -20.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01212 | 121.7% | 1.4750% | 19.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02834 | 51.7% | -1.4652% | -19.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.02278 | -62.8% | 1.4310% | 19.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02325 | 57.0% | -1.3249% | -17.7% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.03587 | 35.7% | -1.2792% | -17.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.11 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **81,503**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
