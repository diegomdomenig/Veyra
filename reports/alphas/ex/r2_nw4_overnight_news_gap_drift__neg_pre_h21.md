# r2_nw4_overnight_news_gap_drift__neg_pre_h21

As __neg_h21 with the article on t's calendar day before 09:30 only (PRE slot: the event study's strongest drift).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -138% / 40% / 40% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0035 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.72 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.71 |
| residual Sharpe after momentum and reversal | 0.74 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.62 |
| rank IC x 100 | -0.20 | -0.26 |
| IC t-stat | -1.03 | -1.56 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.35 |
| Sharpe, gross, best-net half-life | 0.58 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.29 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.74** | 0.03 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.69 | 0.74 | 0.03 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.08 | 0.10 | -0.10 | -0.16 | 0.17 | 0.02 | 0.05 | 0.06 | -0.04 | -0.02 | 0.09 | 0.05 | 0.01 | 0.10 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.69 | -0.14% | 1.85% | 14.7% |
| 2 | 0.16 | 0.68 | 0.43% | 1.20% | 9.6% |
| 5 | 0.09 | 0.55 | 0.23% | 0.98% | 7.7% |
| 10 | 0.02 | 0.45 | 0.05% | 0.78% | 6.2% |
| 20 | 0.13 | 0.52 | 0.27% | 0.56% | 4.5% |
| 40 | 0.23 | 0.59 | 0.43% | 0.43% | 3.4% |
| 60 | 0.23 | 0.58 | 0.41% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.33 | -0.38 | -0.42 | -0.38 | -0.36 | -0.26 | -0.21 | -0.23 | -0.22 | -0.14 | -0.11 | -0.07 | 0.03 | 0.03 | 0.09 | 0.04 | 0.08 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.24 | -0.76 | 0.24 | -0.76 | -0.55 | -1.02 |
| 2013 | -0.65 | 1.34 | 0.38 | 1.34 | 0.38 | -0.20 | -0.64 |
| 2014 | 0.08 | -0.24 | -1.41 | -0.24 | -1.41 | 2.46 | 2.02 |
| 2015 | 0.59 | 2.78 | 2.05 | 2.78 | 2.05 | 0.68 | 0.28 |
| 2016 | -1.42 | -0.96 | -1.65 | -0.96 | -1.65 | 0.80 | 0.44 |
| 2017 | -0.22 | 0.65 | -0.11 | 0.65 | -0.11 | 1.79 | 1.43 |
| 2018 | 0.06 | 1.95 | 1.29 | 1.95 | 1.29 | 0.95 | 0.60 |
| 2019 | -0.30 | -0.17 | -0.94 | -0.17 | -0.94 | -0.58 | -0.92 |
| 2020 | 0.95 | 0.80 | 0.26 | 0.80 | 0.26 | 0.24 | -0.07 |
| 2021 | -1.21 | 0.41 | -0.19 | 0.41 | -0.19 | 0.49 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -138% of the gross P&L (40% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.55% against 1.92%).
- Against the market: long side -0.56% a year (Sharpe -0.37), short side 2.50% (Sharpe 0.79; positive = its names lagged the market); long share -29%. Raw: long 6.71%, short -4.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.14% | 0.70 | 0.22 |
| mid | 39% | 0.74% | 0.40 | 0.27 |
| high | 2% | 0.04% | 0.02 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MCRB@2015-06-26 | MCRB | 0.161% | 8.4% | 632 |
| MPET@2004-01-02 | TELL | 0.131% | 6.8% | 399 |
| AFFY@2006-12-15 | AFFY | 0.125% | 6.5% | 288 |
| DCPH@2017-09-28 | DCPH | 0.120% | 6.3% | 555 |
| OCN@2004-01-02 | OCN | 0.117% | 6.1% | 1041 |
| BWS@2004-01-02 | CAL | 0.117% | 6.1% | 2180 |
| ALNY@2004-05-28 | ALNY | -0.114% | -6.0% | 2180 |
| WFR@2004-01-02 | SUNE | 0.104% | 5.4% | 594 |
| ICPT@2012-10-11 | ICPT | 0.100% | 5.2% | 1696 |
| ATRA@2014-10-16 | ATRA | -0.099% | -5.2% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.01407 | -85.4% | 1.2012% | 6.3% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01209 | 88.3% | -1.0684% | -5.6% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01427 | -61.8% | 0.8826% | 4.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.01122 | -75.5% | 0.8470% | 4.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00923 | 74.6% | -0.6888% | -3.6% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01462 | 45.9% | -0.6710% | -3.5% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01200 | 51.7% | -0.6203% | -3.2% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01120 | -53.5% | 0.5993% | 3.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00889 | 65.2% | -0.5796% | -3.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01384 | -40.7% | 0.5629% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.25 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **43,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
