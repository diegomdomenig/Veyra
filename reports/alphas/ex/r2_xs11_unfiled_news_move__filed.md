# r2_xs11_unfiled_news_move__filed

Complement of (ii): the same moves where an 8-K was accepted by k+4; -z[k] held 10 sessions from k+5.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 15% / -102% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.63% |
| daily turnover | 11.5% |
| cost-model cost a year | 6.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.18% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.25 |
| residual Sharpe after momentum and reversal | 0.14 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.31 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 1.40 | 1.61 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.84 |
| Sharpe, gross, best-net half-life | 0.01 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.15 |
| best-net half-life | 10 | 2 |
| style R² | 0.07 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.14** | -0.05 | 0.20 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.14 | -0.05 | 0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.20 | 0.09 | -0.11 | 0.04 | 0.12 | -0.09 | -0.10 | -0.03 | -0.11 | 0.02 | 0.05 | 0.02 | -0.00 | -0.01 | 0.07 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.20 | -4.67% | 6.27% | 49.8% |
| 2 | -0.40 | 0.06 | -3.11% | 3.35% | 26.6% |
| 5 | -0.36 | 0.03 | -2.24% | 2.17% | 17.3% |
| 10 | -0.33 | 0.01 | -1.63% | 1.45% | 11.5% |
| 20 | -0.39 | -0.09 | -1.57% | 0.95% | 7.5% |
| 40 | -0.50 | -0.23 | -1.69% | 0.67% | 5.3% |
| 60 | -0.56 | -0.29 | -1.75% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.03 | 0.06 | 0.07 | 0.06 | 0.09 | 0.05 | 0.04 | 0.01 | 0.01 | -0.00 | 0.01 | 0.00 | -0.02 | -0.03 | -0.03 | 0.02 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.87 | -1.96 | -0.87 | -1.96 | -1.18 | -1.63 |
| 2013 | -0.01 | -0.07 | -0.76 | -0.07 | -0.76 | -0.13 | -0.54 |
| 2014 | -0.00 | 1.16 | 0.21 | 1.16 | 0.21 | 1.78 | 1.39 |
| 2015 | 0.03 | -0.49 | -1.35 | -0.49 | -1.35 | -0.50 | -0.94 |
| 2016 | 0.22 | -1.06 | -1.82 | -1.06 | -1.82 | 0.14 | -0.26 |
| 2017 | 0.04 | 0.79 | 0.16 | 0.79 | 0.16 | -1.04 | -1.38 |
| 2018 | 0.25 | 1.65 | 0.85 | 1.65 | 0.85 | -0.23 | -0.57 |
| 2019 | 0.02 | -0.66 | -1.21 | -0.66 | -1.21 | -0.37 | -0.66 |
| 2020 | 0.21 | 1.65 | 1.11 | 1.65 | 1.11 | 1.66 | 1.41 |
| 2021 | -0.10 | -0.22 | -0.77 | -0.22 | -0.77 | -0.65 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 10% of the gross P&L (15% of the absolute contributions); top 10 names: -102%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 2.22% against 1.85%).
- Against the market: long side -0.86% a year (Sharpe -0.11), short side 2.60% (Sharpe 0.38; positive = its names lagged the market); long share -49%. Raw: long 6.80%, short -4.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | -1.43% | -0.27 | 0.23 |
| mid | 96% | 1.78% | 0.28 | 0.33 |
| high | 81% | 1.50% | 0.27 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QURE@2014-02-05 | QURE | -0.751% | -40.6% | 110 |
| PBYI@2012-10-19 | PBYI | 0.750% | 40.5% | 191 |
| LC@2014-12-11 | LC | -0.535% | -28.9% | 12 |
| AVII@2004-01-02 | SRPT | -0.527% | -28.5% | 203 |
| ACAD@2004-05-27 | ACAD | -0.493% | -26.6% | 162 |
| SLE@2004-01-02 | HSH | 0.445% | 24.0% | 45 |
| CNC@2004-01-02 | CNC | -0.386% | -20.9% | 188 |
| DXC@2017-04-03 | DXC | -0.381% | -20.6% | 40 |
| VRX@2004-01-02 | BHC | -0.374% | -20.2% | 223 |
| STZ@2004-01-02 | STZ | 0.369% | 19.9% | 76 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | QURE@2014-02-05 | QURE | -0.15060 | 34.3% | -5.1660% | -27.9% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.11823 | -30.6% | -3.6126% | -19.5% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.09656 | 37.2% | 3.5952% | 19.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.05473 | 64.4% | -3.5230% | -19.0% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | -0.08308 | -38.1% | 3.1613% | 17.1% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.07429 | -40.7% | -3.0213% | -16.3% |  |
| 2017-09-07 | ITCI@2014-01-31 | ITCI | -0.18232 | 16.5% | -3.0082% | -16.3% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | -0.06253 | 45.5% | -2.8476% | -15.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.06347 | -44.4% | -2.8211% | -15.2% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | 0.06156 | -45.4% | -2.7957% | -15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.10 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **16,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
