# r2_nw39_channel_reaction_drift__small

Composite, small half only (market-cap rank > 1,000; variant e).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 27% / 53% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 5.2% |
| cost-model cost a year | 3.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.06 |
| residual Sharpe after momentum and reversal | 0.41 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.54 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.89 | 1.68 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.20 |
| Sharpe, gross, best-net half-life | 0.48 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.41** | 0.18 | -0.00 | 0.03 |
| unsmoothed (h0) | -0.08 | 0.01 | 0.04 | -0.42 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.13 | -0.02 | -0.03 | 0.06 | 0.20 | 0.01 | 0.04 | 0.02 | -0.06 | -0.06 | -0.12 | -0.02 | 0.06 | 0.06 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.08 | -7.76% | 6.52% | 51.7% |
| 2 | -0.48 | -0.09 | -4.67% | 3.51% | 27.8% |
| 5 | -0.43 | -0.10 | -3.25% | 2.25% | 17.9% |
| 10 | -0.30 | -0.01 | -1.80% | 1.50% | 11.9% |
| 20 | -0.01 | 0.24 | -0.04% | 1.01% | 8.0% |
| 40 | 0.22 | 0.45 | 1.00% | 0.74% | 5.9% |
| 60 | 0.27 | 0.48 | 1.15% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | -0.02 | -0.03 | 0.04 | 0.06 | 0.08 | 0.03 | 0.01 | -0.02 | 0.02 | 0.04 | 0.06 | 0.03 | 0.02 | -0.01 | 0.03 | 0.03 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.09 | 0.82 | 0.57 | -0.14 | 1.09 | 0.82 |
| 2013 | 0.21 | 0.95 | 0.72 | 0.03 | -0.69 | 0.95 | 0.72 |
| 2014 | 0.13 | 0.26 | 0.06 | -0.75 | -1.71 | 0.26 | 0.06 |
| 2015 | -0.08 | -0.98 | -1.21 | -1.66 | -2.32 | -0.98 | -1.21 |
| 2016 | 0.24 | 0.14 | -0.14 | 0.10 | -0.38 | 0.14 | -0.14 |
| 2017 | 0.01 | 3.13 | 2.91 | 0.34 | -0.23 | 3.13 | 2.91 |
| 2018 | -0.15 | -1.01 | -1.24 | -2.52 | -3.07 | -1.01 | -1.24 |
| 2019 | 0.07 | 1.37 | 1.19 | 1.45 | 0.93 | 1.37 | 1.19 |
| 2020 | 0.33 | 0.16 | -0.02 | 0.93 | 0.48 | 0.16 | -0.02 |
| 2021 | -0.11 | -0.15 | -0.31 | -0.00 | -0.38 | -0.15 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 35% of the gross P&L (27% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.10% against 2.06%).
- Against the market: long side 1.51% a year (Sharpe 0.28), short side 0.52% (Sharpe 0.10; positive = its names lagged the market); long share 75%. Raw: long 9.39%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 2.19% | 0.78 | 0.51 |
| mid | 15% | 0.30% | 0.10 | 0.42 |
| high | -21% | -0.43% | -0.26 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.492% | -23.9% | 1847 |
| DVAX@2004-02-19 | DVAX | 0.290% | 14.1% | 874 |
| SGMO@2004-01-02 | SGMO | 0.259% | 12.6% | 1805 |
| SNTS@2004-04-01 |  | 0.247% | 12.0% | 353 |
| PRTA@2012-12-21 | PRTA | 0.222% | 10.8% | 1893 |
| CPRX@2006-11-08 | CPRX | 0.220% | 10.7% | 35 |
| MXL@2010-03-24 | MXL | 0.183% | 8.9% | 1507 |
| VNDA@2006-04-12 | VNDA | 0.172% | 8.4% | 2065 |
| TSRO@2012-06-28 |  | -0.172% | -8.4% | 1284 |
| DPII@2004-01-02 | INFI | 0.171% | 8.3% | 914 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01265 | 295.4% | -3.7388% | -18.2% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.08930 | -16.8% | 1.4973% | 7.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.02290 | 64.4% | 1.4740% | 7.2% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.12724 | 11.2% | 1.4223% | 6.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01132 | 103.9% | 1.1764% | 5.7% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.05105 | -21.3% | -1.0896% | -5.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01075 | 95.9% | 1.0315% | 5.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01306 | 77.5% | 1.0123% | 4.9% |  |
| 2017-08-09 | DVAX@2004-02-19 | DVAX | 0.12126 | -7.8% | -0.9428% | -4.6% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01505 | -61.8% | 0.9305% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 460% of the gross P&L (15% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -1.71% against -1.00%).
- Against the market: long side -1.21% a year (Sharpe -0.12), short side 0.25% (Sharpe 0.03; positive = its names lagged the market); long share 126%. Raw: long 6.31%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -325% | 3.24% | 0.39 | 0.50 |
| mid | 46% | -0.46% | -0.05 | 0.43 |
| high | 379% | -3.78% | -0.82 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -1.783% | 178.9% | 414 |
| RETA@2016-05-26 | RETA | 1.252% | -125.6% | 73 |
| CCXI@2012-02-08 | CCXI | 1.017% | -102.0% | 39 |
| OMER@2009-10-08 | OMER | -0.642% | 64.4% | 420 |
| ITEK@2015-02-18 | RCKT | 0.612% | -61.4% | 113 |
| RVNC@2014-02-06 | RVNC | -0.601% | 60.3% | 230 |
| PTIE@2004-01-02 | SAVA | -0.586% | 58.8% | 60 |
| DVAX@2004-02-19 | DVAX | 0.559% | -56.1% | 165 |
| NLNK@2011-11-11 | NLNK | 0.466% | -46.8% | 167 |
| KRYS@2017-09-20 | KRYS | 0.449% | -45.1% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.05625 | 121.7% | 6.8428% | -68.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09185 | 73.9% | -6.7838% | 68.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.10658 | 57.0% | 6.0741% | -61.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.09051 | -61.9% | 5.6071% | -56.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.06263 | 83.4% | 5.2228% | -52.5% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.07614 | -55.7% | -4.2421% | 42.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.04381 | 96.0% | 4.2049% | -42.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.03952 | 103.9% | 4.1053% | -41.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.04545 | 87.0% | -3.9539% | 39.7% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.08639 | -42.1% | -3.6410% | 36.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.02 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **76,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
