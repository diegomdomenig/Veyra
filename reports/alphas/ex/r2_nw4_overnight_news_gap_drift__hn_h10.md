# r2_nw4_overnight_news_gap_drift__hn_h10

Within every name with a focused hard OVN article (not earnings), any gap: g[t] held 10 sessions, gated (does the gap order the news names?).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.02 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.09 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 199% / 39% / 220% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.04 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.26 |
| residual Sharpe after momentum and reversal | -0.02 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.02 |
| rank IC x 100 | -0.01 | -0.06 |
| IC t-stat | -0.25 | -1.29 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.80 |
| Sharpe, gross, best-net half-life | -0.07 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.03 | **-0.02** | 0.06 | -0.05 | 0.01 |
| unsmoothed (h0) | -0.26 | -0.22 | 0.05 | -0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.05 | 0.03 | -0.00 | 0.07 | 0.25 | -0.04 | 0.09 | 0.04 | -0.09 | -0.08 | -0.06 | -0.02 | 0.08 | 0.08 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | -0.26 | -6.39% | 4.92% | 39.1% |
| 2 | -0.97 | -0.10 | -3.65% | 3.04% | 24.1% |
| 5 | -0.78 | -0.03 | -2.44% | 2.10% | 16.7% |
| 10 | -0.75 | -0.12 | -1.98% | 1.42% | 11.3% |
| 20 | -0.70 | -0.19 | -1.60% | 0.93% | 7.4% |
| 40 | -0.52 | -0.09 | -1.08% | 0.64% | 5.1% |
| 60 | -0.47 | -0.07 | -0.95% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.03 | -0.03 | -0.00 | 0.03 | 0.10 | 0.08 | 0.06 | 0.03 | 0.04 | 0.05 | 0.06 | 0.06 | 0.06 | 0.04 | 0.00 | 0.00 | -0.01 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.68 | -1.64 | -0.87 | -2.29 | -0.47 | -0.97 |
| 2013 | 0.07 | 2.45 | 1.63 | 1.77 | 0.52 | 1.57 | 1.16 |
| 2014 | -0.11 | -3.05 | -4.02 | -1.91 | -3.26 | -1.99 | -2.36 |
| 2015 | 0.03 | -0.13 | -1.05 | -1.46 | -2.69 | 0.32 | -0.11 |
| 2016 | -0.21 | -1.32 | -2.02 | -1.68 | -2.76 | -2.25 | -2.65 |
| 2017 | -0.02 | 0.41 | -0.36 | 0.72 | -0.37 | 2.02 | 1.60 |
| 2018 | -0.02 | -0.08 | -0.83 | 0.24 | -0.94 | 0.21 | -0.23 |
| 2019 | 0.01 | -0.25 | -0.92 | 0.30 | -0.74 | 0.42 | 0.00 |
| 2020 | 0.02 | 1.17 | 0.59 | -0.50 | -1.40 | -0.92 | -1.26 |
| 2021 | 0.18 | 0.26 | -0.42 | 0.38 | -0.59 | 0.90 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.03

- Top 1% of name-days: 199% of the gross P&L (39% of the absolute contributions); top 10 names: 220%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.26% against -0.09%).
- Against the market: long side -1.12% a year (Sharpe -0.39), short side 1.04% (Sharpe 0.35; positive = its names lagged the market); long share 1394%. Raw: long 6.75%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -867% | 0.80% | 0.42 | 0.27 |
| mid | 39% | -0.04% | -0.02 | 0.33 |
| high | 929% | -0.86% | -0.50 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.149% | 161.4% | 2517 |
| ARIA@2004-01-02 |  | 0.144% | -155.9% | 1257 |
| RETA@2016-05-26 | RETA | 0.139% | -150.9% | 823 |
| AKS@2004-01-02 | AKS | -0.129% | 140.2% | 742 |
| ARRY@2004-01-02 |  | 0.122% | -132.5% | 857 |
| MCRB@2015-06-26 | MCRB | 0.122% | -132.0% | 603 |
| XENT@2014-07-24 | XENT | -0.120% | 129.5% | 1606 |
| GEB@2004-01-02 | INO | -0.115% | 124.9% | 1290 |
| ADXS@2013-10-17 | ADXS | -0.114% | 123.9% | 643 |
| RLYP@2013-11-15 |  | -0.103% | 111.6% | 405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02070 | -44.4% | 0.9199% | -99.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01759 | 51.7% | -0.9094% | 98.6% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.01724 | -50.9% | -0.8777% | 95.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.01730 | 45.5% | 0.7879% | -85.4% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01870 | -40.7% | 0.7606% | -82.4% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.02151 | 31.3% | -0.6739% | 73.0% |  |
| 2020-11-04 | PRTA@2012-12-21 | PRTA | 0.02725 | 22.7% | 0.6190% | -67.1% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.01391 | 43.1% | -0.5991% | 64.9% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | -0.02290 | -25.8% | 0.5911% | -64.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00900 | 64.4% | 0.5794% | -62.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 56% of the gross P&L (18% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.28% against -1.22%).
- Against the market: long side -2.36% a year (Sharpe -0.60), short side 1.15% (Sharpe 0.30; positive = its names lagged the market); long share 195%. Raw: long 5.51%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -142% | 1.74% | 0.59 | 0.26 |
| mid | 56% | -0.68% | -0.22 | 0.33 |
| high | 187% | -2.28% | -0.93 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.297% | -24.3% | 138 |
| ARIA@2004-01-02 |  | 0.288% | -23.6% | 631 |
| AVII@2004-01-02 | SRPT | -0.203% | 16.6% | 811 |
| ESPR@2013-06-26 | ESPR | -0.187% | 15.3% | 333 |
| SNTA@2007-02-06 | MDGL | 0.185% | -15.2% | 176 |
| ZGNX@2010-11-23 | ZGNX | 0.179% | -14.7% | 386 |
| NVAX@2004-01-02 | NVAX | -0.176% | 14.4% | 449 |
| ALNY@2004-05-28 | ALNY | -0.170% | 13.9% | 1085 |
| PRTA@2012-12-21 | PRTA | 0.169% | -13.9% | 348 |
| GBT@2015-08-12 | GBT | -0.168% | 13.7% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02305 | 72.0% | 1.6606% | -13.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02642 | 57.0% | 1.5058% | -12.3% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.02691 | -50.9% | -1.3703% | 11.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.02032 | 61.6% | 1.2517% | -10.3% |  |
| 2017-08-25 | ADMS@2014-04-10 | ADMS | 0.03105 | 40.1% | 1.2437% | -10.2% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02922 | -40.7% | 1.1882% | -9.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02221 | 51.7% | -1.1486% | 9.4% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.02374 | 45.9% | -1.0899% | 8.9% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02376 | 45.5% | 1.0819% | -8.9% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.03545 | 28.8% | -1.0221% | 8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.06 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **43,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
