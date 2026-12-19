# r2_an52_pt_batch_relative__u

As main with the upside at issue U = T / P[k-1] - 1 in place of dT, on every item with a valid target (no old target needed): batch = one broker, one session, one 2-digit SIC, at least 4 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 12.3% |
| cost-model cost a year | 5.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.77% / 1.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.94 |
| residual Sharpe after momentum and reversal | 0.72 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 1.01 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 2.76 | 3.12 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.80 |
| Sharpe, gross, best-net half-life | 0.85 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.58 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.72** | 0.03 | 0.17 | 0.03 |
| unsmoothed (h0) | 0.85 | 0.72 | 0.03 | 0.17 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.04 | -0.06 | 0.05 | 0.06 | 0.02 | -0.18 | 0.02 | -0.04 | -0.05 | 0.01 | -0.02 | -0.03 | 0.04 | 0.04 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.85 | 1.65% | 1.55% | 12.3% |
| 2 | 0.28 | 0.65 | 1.10% | 1.15% | 9.1% |
| 5 | 0.17 | 0.51 | 0.62% | 0.94% | 7.4% |
| 10 | 0.10 | 0.42 | 0.30% | 0.75% | 5.9% |
| 20 | 0.11 | 0.41 | 0.28% | 0.57% | 4.5% |
| 40 | 0.09 | 0.39 | 0.20% | 0.43% | 3.4% |
| 60 | 0.05 | 0.35 | 0.11% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 | 0.09 | 0.10 | 0.12 | 0.12 | 0.10 | 0.10 | 0.12 | 0.12 | 0.13 | 0.10 | 0.08 | 0.10 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.19 | -0.26 | 0.19 | -0.26 | 0.19 | -0.26 |
| 2013 | -0.02 | 0.67 | -0.03 | 0.67 | -0.03 | 0.67 | -0.03 |
| 2014 | 0.06 | 0.29 | -0.24 | 0.29 | -0.24 | 0.29 | -0.24 |
| 2015 | 0.16 | 1.93 | 1.53 | 1.93 | 1.53 | 1.93 | 1.53 |
| 2016 | 0.15 | 0.47 | 0.04 | 0.47 | 0.04 | 0.47 | 0.04 |
| 2017 | 0.20 | 0.87 | 0.62 | 0.87 | 0.62 | 0.87 | 0.62 |
| 2018 | -0.40 | -0.47 | -1.16 | -0.47 | -1.16 | -0.47 | -1.16 |
| 2019 | 0.16 | 1.64 | 0.99 | 1.64 | 0.99 | 1.64 | 0.99 |
| 2020 | 0.54 | 1.39 | 0.95 | 1.39 | 0.95 | 1.39 | 0.95 |
| 2021 | 0.20 | 1.78 | 1.15 | 1.78 | 1.15 | 1.78 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 43% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.18% against 3.44%).
- Against the market: long side 1.77% a year (Sharpe 0.42), short side 1.68% (Sharpe 0.44; positive = its names lagged the market); long share 51%. Raw: long 9.65%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.39% | 0.57 | 0.09 |
| mid | 44% | 1.52% | 0.66 | 0.26 |
| high | 16% | 0.54% | 0.19 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.714% | 20.7% | 361 |
| WLL@2004-01-02 | WLL | -0.452% | -13.1% | 1100 |
| VRX@2004-01-02 | BHC | 0.367% | 10.7% | 599 |
| LPI@2011-12-15 | LPI | 0.231% | 6.7% | 472 |
| AMLN@2004-01-02 | AMLN | -0.224% | -6.5% | 81 |
| KMRT@2004-01-02 | SHLD | -0.223% | -6.5% | 42 |
| HPQ@2004-01-02 | HPQ | 0.213% | 6.2% | 715 |
| RIG@2004-01-02 | RIG | 0.194% | 5.6% | 784 |
| VVUS@2004-01-02 | VVUS | -0.193% | -5.6% | 190 |
| BLUE@2013-06-19 | BLUE | -0.192% | -5.6% | 591 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.05080 | 119.6% | 6.0757% | 17.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.03792 | -48.7% | 1.8467% | 5.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02371 | 77.5% | -1.8387% | -5.3% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03450 | -37.5% | -1.2953% | -3.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02077 | 54.5% | -1.1308% | -3.3% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.03462 | 30.0% | 1.0397% | 3.0% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.04630 | 21.6% | 0.9983% | 2.9% |  |
| 2012-02-08 | ONE@2010-06-17 | ONE | 0.05796 | -15.5% | -0.8974% | -2.6% |  |
| 2015-11-06 | HZNP@2011-07-28 | HZNP | 0.04110 | 21.7% | 0.8905% | 2.6% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.01365 | -61.6% | 0.8416% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.15 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,011**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
