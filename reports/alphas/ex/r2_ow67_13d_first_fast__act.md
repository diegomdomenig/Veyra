# r2_ow67_13d_first_fast__act

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; ACTFLAG required (variant c).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 54% / -134% |
| rank IC (1 session ahead), mean | 0.0115 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 5.7% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / -0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.09 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.19 |
| residual Sharpe after momentum and reversal | 0.05 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.15 |
| rank IC x 100 | 1.15 | -0.02 |
| IC t-stat | 3.23 | -0.12 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.57 |
| Sharpe, gross, best-net half-life | -0.16 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.21 |
| best-net half-life | 20 | 60 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.07 | **0.05** | -0.10 | -0.27 | 0.02 |
| unsmoothed (h0) | -0.07 | 0.05 | -0.10 | -0.27 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.10 | 0.02 | -0.03 | 0.04 | -0.11 | -0.03 | -0.09 | 0.06 | 0.05 | 0.08 | 0.03 | 0.12 | -0.02 | 0.04 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.07 | -4.26% | 3.53% | 28.0% |
| 2 | -0.70 | -0.43 | -7.16% | 2.53% | 20.1% |
| 5 | -0.51 | -0.26 | -3.92% | 1.70% | 13.5% |
| 10 | -0.36 | -0.15 | -2.24% | 1.06% | 8.4% |
| 20 | -0.35 | -0.16 | -1.79% | 0.71% | 5.7% |
| 40 | -0.38 | -0.20 | -1.77% | 0.56% | 4.5% |
| 60 | -0.37 | -0.20 | -1.66% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.15 | 0.90 | 0.49 | 0.47 | 0.12 | 0.27 | 0.25 | 0.58 | 0.64 | 0.58 | 0.57 | 0.18 | 0.06 | 0.44 | 0.62 | 0.55 | 0.64 | 0.42 | 0.25 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -1.86 | -2.45 | -1.86 | -2.45 | 0.61 | 0.38 |
| 2013 | 1.18 | 1.68 | 1.09 | 1.68 | 1.09 | -0.34 | -0.60 |
| 2014 | 1.12 | -1.23 | -2.00 | -1.23 | -2.00 | -0.53 | -0.80 |
| 2015 | 1.41 | 0.18 | -0.35 | 0.18 | -0.35 | -0.04 | -0.26 |
| 2016 | -0.82 | 0.06 | -0.37 | 0.06 | -0.37 | 0.66 | 0.44 |
| 2017 | 0.29 | 0.04 | -0.45 | 0.04 | -0.45 | -0.88 | -1.05 |
| 2018 | 0.91 | 1.00 | 0.58 | 1.00 | 0.58 | 0.47 | 0.33 |
| 2019 | 0.17 | 0.26 | -0.16 | 0.26 | -0.16 | -1.06 | -1.24 |
| 2020 | 3.51 | -1.59 | -1.83 | -1.59 | -1.83 | -0.78 | -0.93 |
| 2021 | 4.40 | 1.01 | 0.58 | 1.01 | 0.58 | 0.59 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.07

- Top 1% of name-days: -10% of the gross P&L (54% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.51% against -0.58%).
- Against the market: long side -1.26% a year (Sharpe -0.15), short side 0.64% (Sharpe 0.19; positive = its names lagged the market); long share 201%. Raw: long 2.74%, short -3.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -348% | 2.02% | 0.42 | 0.18 |
| mid | 537% | -3.12% | -0.50 | 0.20 |
| high | -89% | 0.52% | 0.12 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.133% | 194.8% | 1433 |
| MW@2004-01-02 | TLRD | 0.812% | -139.7% | 1142 |
| CUTR@2004-03-31 | CUTR | 0.587% | -101.0% | 546 |
| LXU@2004-01-02 | LXU | 0.566% | -97.3% | 940 |
| BLI@2004-01-02 | BIG | -0.533% | 91.7% | 1433 |
| AXON@2015-06-11 | AXON | 0.476% | -82.0% | 111 |
| BWLD@2004-01-02 |  | 0.455% | -78.3% | 918 |
| RDC@2004-01-02 |  | -0.449% | 77.2% | 1077 |
| MTW@2004-01-02 | MTW | -0.429% | 73.8% | 1371 |
| SEND@2017-11-15 |  | 0.428% | -73.5% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 128.4% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.16396 | 35.5% | 5.8275% | -100.4% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -89.7% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 85.1% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | -68.1% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 66.3% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | -64.2% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -64.0% |  |
| 2019-09-09 | MW@2004-01-02 | TLRD | 0.30591 | 12.1% | 3.7131% | -64.0% |  |
| 2020-05-01 | CAKE@2004-01-02 | CAKE | 0.37473 | -9.7% | -3.6313% | 62.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.14 | 0.82 | 1.29 |

## Trials

Trials in this window, every evaluation counted: **53,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
