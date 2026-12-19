# r2_fc34_tenq_news_composite__half_h3

__half at DECAY 3; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.58 / 1.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.63 / 1.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 14% / -4% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 4.74 |
| IC t-stat (Newey-West, 10 lags) | 6.34 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0226 / 5.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.19 |
| residual Sharpe after momentum and reversal | 1.58 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.63 | 1.25 |
| rank IC x 100 | 0.65 | 0.65 |
| IC t-stat | 6.34 | 5.94 |
| P&L t-stat, gross, unsmoothed | 4.26 | 3.39 |
| Sharpe, gross, best-net half-life | 0.57 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.58** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.56 | 1.58 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.06 | 0.01 | -0.00 | -0.02 | 0.07 | 0.08 | -0.14 | 0.03 | 0.04 | -0.01 | 0.05 | 0.01 | 0.11 | 0.07 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 1.56 | -0.77% | 3.33% | 26.5% |
| 2 | -0.23 | 1.21 | -0.31% | 1.90% | 15.1% |
| 5 | -0.38 | 0.94 | -0.49% | 1.60% | 12.7% |
| 10 | -0.44 | 0.76 | -0.61% | 1.52% | 12.1% |
| 20 | -0.30 | 0.69 | -0.45% | 1.28% | 10.1% |
| 40 | 0.15 | 0.57 | 0.25% | 0.42% | 3.4% |
| 60 | 0.19 | 0.57 | 0.33% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.32 | 0.21 | 0.15 | 0.12 | 0.09 | -0.03 | 0.11 | 0.22 | 0.11 | 0.14 | 0.01 | 0.05 | 0.10 | 0.04 | 0.05 | -0.08 | 0.00 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.60 | -1.45 | 0.60 | -1.45 | 1.63 | 1.23 |
| 2013 | 0.50 | 1.21 | -1.27 | 1.21 | -1.27 | 1.84 | 1.31 |
| 2014 | 0.16 | 0.30 | -1.89 | 0.30 | -1.89 | 0.70 | 0.21 |
| 2015 | 0.79 | 2.82 | 0.59 | 2.82 | 0.59 | 2.22 | 1.81 |
| 2016 | 0.86 | 0.86 | -1.19 | 0.86 | -1.19 | 0.26 | -0.15 |
| 2017 | 1.96 | 4.68 | 3.01 | 4.68 | 3.01 | 0.36 | 0.01 |
| 2018 | 1.11 | 2.18 | 0.47 | 2.18 | 0.47 | 1.63 | 1.24 |
| 2019 | 0.20 | -0.25 | -2.31 | -0.25 | -2.31 | -0.73 | -1.13 |
| 2020 | 0.39 | 0.78 | -0.90 | 0.78 | -0.90 | -2.24 | -2.57 |
| 2021 | 0.42 | 2.43 | 0.12 | 2.43 | 0.12 | 1.42 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: -9% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.63 (return a year 2.71% against 2.62%).
- Against the market: long side 1.89% a year (Sharpe 1.35), short side 0.75% (Sharpe 0.52; positive = its names lagged the market); long share 72%. Raw: long 2.88%, short -0.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.52% | 1.37 | 0.07 |
| mid | 19% | 0.51% | 0.52 | 0.08 |
| high | 23% | 0.60% | 0.61 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENTA@2013-03-21 | ENTA | 0.096% | 3.6% | 60 |
| CREE@2004-01-02 | WOLF | -0.090% | -3.4% | 43 |
| BRKS@2004-01-02 | BRKS | 0.086% | 3.3% | 74 |
| SGMS@2004-01-02 | SGMS | -0.072% | -2.7% | 103 |
| VNDA@2006-04-12 | VNDA | -0.070% | -2.7% | 98 |
| DO@2004-01-02 | DO | -0.069% | -2.6% | 93 |
| ACXM@2004-01-02 | RAMP | -0.067% | -2.5% | 86 |
| LRN@2007-12-13 | LRN | 0.066% | 2.5% | 38 |
| STMP@2004-01-02 | STMP | 0.064% | 2.5% | 82 |
| HZNP@2011-07-28 | HZNP | -0.062% | -2.4% | 74 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00665 | 95.9% | -0.6381% | -2.4% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00959 | 57.2% | -0.5487% | -2.1% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.01747 | 31.1% | 0.5426% | 2.1% |  |
| 2019-02-15 | DO@2004-01-02 | DO | -0.06764 | 7.8% | -0.5284% | -2.0% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05991 | -8.3% | 0.4998% | 1.9% |  |
| 2020-04-29 | CROX@2006-02-08 | CROX | -0.04517 | 10.4% | -0.4687% | -1.8% |  |
| 2020-03-06 | GCI@2004-01-02 | TGNA | -0.01680 | 26.5% | -0.4451% | -1.7% |  |
| 2020-02-04 | MTSI@2012-03-15 | MTSI | 0.05547 | 7.5% | 0.4159% | 1.6% |  |
| 2015-02-03 | AMCC@2004-01-02 | AMCC | -0.04200 | 9.7% | -0.4053% | -1.5% |  |
| 2014-02-18 | CRAY@2004-01-02 | CRAY | 0.02914 | -13.6% | -0.3966% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.48 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **83,967**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
