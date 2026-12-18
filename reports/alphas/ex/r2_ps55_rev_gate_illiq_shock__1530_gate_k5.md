# r2_ps55_rev_gate_illiq_shock__1530_gate_k5

The gate term alone at 15:30 with k = 5.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.49 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.29 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.61 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.15 |
| residual Sharpe after momentum and reversal | 1.49 | 1.35 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.16 |
| rank IC x 100 | 0.23 | 0.22 |
| IC t-stat | 4.81 | 4.26 |
| P&L t-stat, gross, unsmoothed | 4.14 | 3.70 |
| Sharpe, gross, best-net half-life | 0.81 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.27 | **1.49** | -0.01 | -0.06 | 0.05 |
| unsmoothed (h0) | 1.27 | 1.49 | -0.01 | -0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | 0.16 | -0.03 | -0.00 | -0.05 | 0.39 | 0.13 | 0.08 | 0.21 | -0.15 | -0.16 | -0.14 | -0.13 | 0.09 | 0.24 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.61 | 1.27 | -8.43% | 9.58% | 76.0% |
| 2 | -3.61 | 1.10 | -4.33% | 5.39% | 42.7% |
| 5 | -2.35 | 0.86 | -2.90% | 3.71% | 29.4% |
| 10 | -1.58 | 0.72 | -2.04% | 2.72% | 21.6% |
| 20 | -0.87 | 0.73 | -1.22% | 1.99% | 15.8% |
| 40 | -0.31 | 0.79 | -0.49% | 1.48% | 11.7% |
| 60 | -0.09 | 0.81 | -0.15% | 1.27% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.17 | 0.12 | 0.12 | 0.01 | -0.03 | -0.04 | -0.06 | -0.05 | -0.08 | -0.08 | -0.03 | -0.00 | -0.01 | -0.03 | 0.03 | 0.05 | 0.06 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.17 | -9.79 | 1.17 | -9.79 | 0.20 | -0.66 |
| 2013 | 0.29 | 1.42 | -10.16 | 1.42 | -10.16 | 0.74 | -0.49 |
| 2014 | 0.20 | 1.56 | -9.82 | 1.56 | -9.82 | 1.46 | 0.70 |
| 2015 | 0.18 | 0.89 | -8.53 | 0.89 | -8.53 | 0.06 | -0.94 |
| 2016 | 0.16 | 0.50 | -7.67 | 0.50 | -7.67 | 1.26 | 0.14 |
| 2017 | 0.16 | 1.09 | -10.41 | 1.09 | -10.41 | 1.00 | -0.04 |
| 2018 | 0.23 | 1.15 | -9.47 | 1.15 | -9.47 | 2.13 | 1.15 |
| 2019 | 0.15 | 0.54 | -9.38 | 0.54 | -9.38 | -0.35 | -1.36 |
| 2020 | 0.37 | 2.70 | -3.09 | 2.70 | -3.09 | 0.49 | -0.22 |
| 2021 | 0.31 | 1.22 | -5.94 | 1.22 | -5.94 | 1.20 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.27

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 1.39% against 1.40%).
- Against the market: long side 0.90% a year (Sharpe 1.38), short side 0.50% (Sharpe 0.76; positive = its names lagged the market); long share 64%. Raw: long 8.78%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.80% | 1.15 | 0.33 |
| mid | 22% | 0.31% | 0.44 | 0.34 |
| high | 21% | 0.29% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVI@2004-01-02 | VVI | 0.033% | 2.4% | 2517 |
| GDP@2004-01-02 | GDP | 0.032% | 2.3% | 755 |
| CVEw@2009-11-17 | CVE | 0.031% | 2.2% | 2307 |
| ARIA@2004-01-02 |  | 0.028% | 2.0% | 1249 |
| EBIX@2004-01-02 | EBIX | 0.025% | 1.8% | 2517 |
| SM@2004-01-02 | SM | -0.025% | -1.8% | 2307 |
| EAT@2004-01-02 | EAT | -0.025% | -1.8% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.025% | 1.8% | 2517 |
| BCEI@2011-12-15 |  | 0.025% | 1.8% | 1570 |
| APA@2004-01-02 | APA | -0.024% | -1.7% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2608% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1834% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1396% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00109 | 124.5% | 0.1363% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 130.4% | -0.1129% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00054 | 199.7% | 0.1084% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00076 | 140.1% | -0.1067% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00086 | 119.6% | 0.1030% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00089 | 112.4% | 0.0998% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00100 | 98.0% | -0.0984% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.16 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **59,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
