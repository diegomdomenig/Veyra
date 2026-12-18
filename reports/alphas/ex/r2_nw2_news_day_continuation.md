# r2_nw2_news_day_continuation

z[k] (industry-adjusted move over sigma63) of a session k with a focused hard corporate article (HARDF: one-ticker non-LIST CORP article in its close-to-close window), no NARROW earnings article on k or k-1, |z| >= 0.5; decayed linearly over rows k+1 .. k+5 (catalogue variant a).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 22% / 121% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.07 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.13 | -0.01 |
| residual Sharpe after momentum and reversal | 0.11 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.07 |
| rank IC x 100 | -0.01 | 0.03 |
| IC t-stat | -0.16 | 0.59 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.02 |
| Sharpe, gross, best-net half-life | 0.15 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.11** | 0.18 | -0.06 | 0.15 |
| unsmoothed (h0) | -0.13 | 0.10 | 0.01 | -0.56 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | -0.02 | 0.09 | -0.06 | -0.04 | 0.34 | 0.09 | 0.11 | 0.17 | -0.13 | -0.12 | -0.07 | -0.05 | 0.10 | 0.17 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | -0.13 | -11.28% | 10.09% | 80.1% |
| 2 | -0.98 | 0.03 | -4.86% | 4.76% | 37.8% |
| 5 | -0.80 | 0.02 | -2.94% | 2.76% | 21.9% |
| 10 | -0.70 | -0.03 | -2.06% | 1.71% | 13.5% |
| 20 | -0.55 | -0.02 | -1.35% | 1.06% | 8.4% |
| 40 | -0.31 | 0.12 | -0.70% | 0.73% | 5.8% |
| 60 | -0.24 | 0.15 | -0.54% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.00 | -0.03 | 0.02 | -0.01 | 0.01 | 0.05 | 0.05 | -0.03 | -0.03 | -0.01 | 0.00 | 0.04 | -0.02 | -0.01 | -0.01 | 0.03 | -0.04 | 0.00 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.41 | -0.09 | -0.45 | -2.09 | 0.41 | -0.09 |
| 2013 | -0.12 | 0.87 | 0.35 | -0.09 | -2.27 | 0.87 | 0.35 |
| 2014 | -0.13 | -0.68 | -1.13 | -1.41 | -3.53 | -0.68 | -1.13 |
| 2015 | -0.10 | -0.47 | -0.90 | -1.13 | -2.75 | -0.47 | -0.90 |
| 2016 | 0.01 | -0.21 | -0.66 | -0.89 | -2.34 | -0.21 | -0.66 |
| 2017 | -0.05 | 2.14 | 1.76 | 1.80 | 0.35 | 2.14 | 1.76 |
| 2018 | 0.07 | 0.79 | 0.39 | -1.20 | -2.77 | 0.79 | 0.39 |
| 2019 | -0.05 | 0.32 | -0.06 | -0.68 | -2.09 | 0.32 | -0.06 |
| 2020 | 0.23 | -0.95 | -1.27 | 1.40 | 0.38 | -0.95 | -1.27 |
| 2021 | 0.05 | 0.01 | -0.34 | 0.02 | -1.17 | 0.01 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -29% of the gross P&L (22% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.36% against 0.34%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 0.40% (Sharpe 0.19; positive = its names lagged the market); long share -16%. Raw: long 7.80%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 157% | 0.53% | 0.44 | 0.27 |
| mid | 44% | 0.15% | 0.11 | 0.33 |
| high | -101% | -0.34% | -0.29 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.146% | 42.9% | 915 |
| PBYI@2012-10-19 | PBYI | -0.127% | -37.4% | 1847 |
| VRX@2004-01-02 | BHC | 0.114% | 33.5% | 2517 |
| MNK@2013-07-01 | MNK | 0.109% | 32.2% | 1257 |
| IMMU@2004-01-02 |  | 0.106% | 31.3% | 909 |
| ITCI@2014-01-31 | ITCI | -0.101% | -29.9% | 1584 |
| CPRX@2006-11-08 | CPRX | 0.086% | 25.4% | 35 |
| ADPT@2014-06-25 | ADPT | 0.077% | 22.8% | 420 |
| APPY@2007-08-28 | RIOT | 0.075% | 22.0% | 414 |
| GRWG@2019-12-02 | GRWG | -0.074% | -21.9% | 266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.04442 | -22.6% | 1.0019% | 29.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00331 | 295.4% | -0.9792% | -28.9% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.06404 | 11.2% | 0.7159% | 21.1% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.03846 | -16.8% | 0.6449% | 19.0% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01908 | 27.4% | 0.5226% | 15.4% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01726 | -30.0% | -0.5175% | -15.3% |  |
| 2017-08-02 | DVAX@2004-02-19 | DVAX | 0.08667 | 5.6% | 0.4847% | 14.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00733 | 64.4% | 0.4717% | 13.9% |  |
| 2020-04-06 | MX@2011-03-11 | MX | 0.06966 | 6.8% | 0.4716% | 13.9% |  |
| 2017-08-03 | DVAX@2004-02-19 | DVAX | 0.07833 | 5.9% | 0.4636% | 13.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 237% of the gross P&L (17% of the absolute contributions); top 10 names: -95%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.45% against -0.94%).
- Against the market: long side -1.86% a year (Sharpe -0.34), short side 0.92% (Sharpe 0.16; positive = its names lagged the market); long share 198%. Raw: long 6.14%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -158% | 1.49% | 0.36 | 0.24 |
| mid | -9% | 0.09% | 0.02 | 0.31 |
| high | 267% | -2.52% | -0.64 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.642% | -68.2% | 56 |
| AVII@2004-01-02 | SRPT | -0.491% | 52.1% | 366 |
| TSLA@2010-06-29 | TSLA | 0.427% | -45.4% | 899 |
| INSY@2013-05-02 | INSY | 0.409% | -43.4% | 234 |
| VVUS@2004-01-02 | VVUS | -0.337% | 35.8% | 133 |
| ZFGN@2014-06-19 | ZFGN | -0.318% | 33.7% | 23 |
| ITEK@2015-02-18 | RCKT | 0.275% | -29.2% | 57 |
| MNK@2013-07-01 | MNK | 0.273% | -29.0% | 254 |
| RDUS@2014-06-06 | RDUS | 0.268% | -28.5% | 143 |
| PTIE@2004-01-02 | SAVA | -0.258% | 27.4% | 31 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04386 | 77.5% | -3.4008% | 36.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05456 | 57.0% | 3.1097% | -33.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03655 | 73.9% | -2.6996% | 28.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04335 | -61.9% | 2.6856% | -28.5% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.04369 | -50.7% | -2.2157% | 23.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02544 | 83.4% | 2.1214% | -22.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.03683 | 57.0% | -2.0987% | 22.3% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.06428 | -29.3% | -1.8836% | 20.0% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.06930 | -26.7% | -1.8475% | 19.6% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.04178 | 44.0% | -1.8370% | 19.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.03 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **23,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
