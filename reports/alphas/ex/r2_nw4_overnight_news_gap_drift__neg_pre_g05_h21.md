# r2_nw4_overnight_news_gap_drift__neg_pre_g05_h21

As __neg_pre_h21 with g[t] <= -0.5.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -153% / 34% / 22% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.67 |
| residual Sharpe after momentum and reversal | 0.74 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.55 |
| rank IC x 100 | -0.06 | -0.21 |
| IC t-stat | -0.34 | -1.38 |
| P&L t-stat, gross, unsmoothed | 2.22 | 2.27 |
| Sharpe, gross, best-net half-life | 0.55 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.22 |
| best-net half-life | 60 | 40 |
| style R² | 0.11 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.74** | 0.02 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.74 | 0.02 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | -0.07 | 0.13 | -0.14 | -0.15 | 0.19 | 0.02 | 0.08 | 0.05 | -0.05 | -0.03 | 0.05 | 0.02 | -0.00 | 0.11 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.67 | -0.25% | 1.66% | 13.2% |
| 2 | -0.03 | 0.56 | -0.07% | 1.14% | 9.1% |
| 5 | -0.03 | 0.50 | -0.07% | 0.94% | 7.5% |
| 10 | -0.03 | 0.47 | -0.06% | 0.76% | 6.0% |
| 20 | 0.07 | 0.53 | 0.13% | 0.57% | 4.5% |
| 40 | 0.16 | 0.57 | 0.27% | 0.44% | 3.5% |
| 60 | 0.16 | 0.55 | 0.26% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.14 | -0.15 | -0.22 | -0.17 | -0.12 | -0.06 | 0.02 | 0.04 | 0.06 | 0.13 | 0.15 | 0.15 | 0.17 | 0.20 | 0.24 | 0.23 | 0.27 | 0.25 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.47 | -0.55 | 0.47 | -0.55 | -0.29 | -0.75 |
| 2013 | -0.49 | 2.15 | 1.28 | 2.15 | 1.28 | -0.55 | -1.04 |
| 2014 | 0.16 | 0.31 | -0.73 | 0.31 | -0.73 | 2.76 | 2.29 |
| 2015 | 0.32 | 1.92 | 1.11 | 1.92 | 1.11 | 0.70 | 0.25 |
| 2016 | -1.14 | -0.78 | -1.49 | -0.78 | -1.49 | 0.58 | 0.19 |
| 2017 | -0.16 | 0.36 | -0.46 | 0.36 | -0.46 | 1.62 | 1.23 |
| 2018 | 0.24 | 1.60 | 0.90 | 1.60 | 0.90 | 1.45 | 1.06 |
| 2019 | 0.51 | -0.05 | -0.80 | -0.05 | -0.80 | -1.03 | -1.45 |
| 2020 | 0.75 | 0.46 | -0.19 | 0.46 | -0.19 | 0.15 | -0.19 |
| 2021 | -1.03 | 0.67 | 0.01 | 0.67 | 0.01 | 0.32 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -153% of the gross P&L (34% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.31% against 1.66%).
- Against the market: long side -0.51% a year (Sharpe -0.34), short side 2.18% (Sharpe 0.76; positive = its names lagged the market); long share -31%. Raw: long 7.48%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.39% | 0.27 | 0.24 |
| mid | 73% | 1.21% | 0.77 | 0.31 |
| high | 4% | 0.06% | 0.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.120% | -7.2% | 2510 |
| MCRB@2015-06-26 | MCRB | 0.115% | 6.9% | 710 |
| MPET@2004-01-02 | TELL | 0.106% | 6.4% | 515 |
| BWS@2004-01-02 | CAL | 0.100% | 6.0% | 2510 |
| AFFY@2006-12-15 | AFFY | 0.096% | 5.8% | 290 |
| PTCT@2013-06-20 | PTCT | -0.096% | -5.8% | 1819 |
| LE@2014-04-07 | LE | -0.087% | -5.2% | 1694 |
| ICPT@2012-10-11 | ICPT | 0.086% | 5.2% | 2007 |
| WFR@2004-01-02 | SUNE | 0.084% | 5.0% | 671 |
| NKTR@2004-01-02 | NKTR | 0.083% | 5.0% | 2510 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.01071 | -85.4% | 0.9141% | 5.5% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01023 | 88.3% | -0.9039% | -5.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00794 | 74.6% | -0.5920% | -3.6% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00937 | -61.8% | 0.5794% | 3.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01241 | -44.4% | 0.5516% | 3.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01124 | 45.9% | -0.5162% | -3.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00960 | 51.7% | -0.4963% | -3.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00744 | 65.2% | -0.4851% | -2.9% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.01108 | -41.8% | 0.4632% | 2.8% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01135 | -40.7% | 0.4617% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.06 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **45,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
