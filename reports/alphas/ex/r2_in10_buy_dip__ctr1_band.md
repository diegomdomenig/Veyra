# r2_in10_buy_dip__ctr1_band

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps) / 2) on the events with -2 < Z <= -1 (moderate falls only), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 53% / -5% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0089 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.43.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.81 |
| residual Sharpe after momentum and reversal | 1.06 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.83 |
| rank IC x 100 | -0.24 | -0.24 |
| IC t-stat | -0.76 | -0.95 |
| P&L t-stat, gross, unsmoothed | 2.36 | 2.22 |
| Sharpe, gross, best-net half-life | 0.57 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.41 |
| best-net half-life | 40 | 5 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **1.06** | -0.00 | -0.11 | 0.05 |
| unsmoothed (h0) | 0.87 | 1.06 | -0.00 | -0.11 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | 0.10 | 0.02 | -0.04 | -0.01 | 0.15 | 0.17 | 0.08 | 0.04 | -0.07 | -0.11 | -0.14 | -0.15 | 0.06 | 0.08 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.87 | 0.62% | 1.01% | 8.0% |
| 2 | 0.29 | 0.70 | 0.60% | 0.76% | 6.0% |
| 5 | 0.29 | 0.65 | 0.64% | 0.71% | 5.6% |
| 10 | 0.15 | 0.48 | 0.37% | 0.68% | 5.4% |
| 20 | 0.10 | 0.36 | 0.29% | 0.58% | 4.6% |
| 40 | 0.32 | 0.57 | 0.85% | 0.41% | 3.2% |
| 60 | 0.25 | 0.50 | 0.58% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.23 | 0.07 | -0.02 | -0.18 | -0.02 | -0.03 | 0.25 | 0.14 | 0.21 | 0.19 | 0.24 | -0.04 | -0.15 | 0.09 | 0.11 | 0.24 | 0.20 | 0.09 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.80 | 0.57 | -0.07 | 0.57 | -0.07 | 0.30 | -0.05 |
| 2013 | -0.09 | 0.70 | -0.21 | 0.70 | -0.21 | -0.36 | -0.63 |
| 2014 | 0.05 | -1.31 | -1.81 | -1.31 | -1.81 | -0.49 | -0.79 |
| 2015 | 1.33 | 2.53 | 2.02 | 2.53 | 2.02 | 1.31 | 1.09 |
| 2016 | -0.92 | 0.93 | 0.33 | 0.93 | 0.33 | -0.02 | -0.29 |
| 2017 | -0.67 | 1.28 | 0.59 | 1.28 | 0.59 | 2.35 | 2.16 |
| 2018 | -0.84 | 1.77 | 1.08 | 1.77 | 1.08 | -0.61 | -0.89 |
| 2019 | 1.02 | 0.20 | -0.59 | 0.20 | -0.59 | -0.80 | -1.09 |
| 2020 | -1.18 | 1.39 | 1.03 | 1.39 | 1.03 | 1.76 | 1.57 |
| 2021 | -0.59 | 0.32 | -0.20 | 0.32 | -0.20 | 0.33 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 119% of the gross P&L (53% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.69% against 1.71%).
- Against the market: long side 0.21% a year (Sharpe 0.10), short side 1.53% (Sharpe 0.70; positive = its names lagged the market); long share 12%. Raw: long 2.10%, short -0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.83% | 0.57 | 0.11 |
| mid | 26% | 0.45% | 0.24 | 0.11 |
| high | 25% | 0.43% | 0.35 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDP@2004-01-02 | GDP | -0.208% | -12.2% | 224 |
| MTDR@2012-02-02 | MTDR | 0.167% | 9.8% | 685 |
| DBD@2004-01-02 | DBD | -0.154% | -9.0% | 648 |
| MRNA@2018-12-07 | MRNA | 0.123% | 7.2% | 137 |
| HLF@2004-12-16 | HLF | -0.119% | -7.0% | 836 |
| EXXI@2007-08-01 | EXXI | -0.115% | -6.7% | 202 |
| CJES@2011-07-29 | CJES | -0.109% | -6.4% | 270 |
| VVI@2004-01-02 | VVI | 0.108% | 6.3% | 836 |
| REXX@2007-07-25 | REXX | 0.108% | 6.3% | 248 |
| PTLA@2013-05-22 | PTLA | 0.107% | 6.3% | 573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.02194 | 46.6% | 1.0215% | 6.0% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01789 | -41.0% | -0.7333% | -4.3% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.02446 | 27.8% | 0.6803% | 4.0% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01814 | -36.7% | -0.6647% | -3.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01001 | -64.1% | 0.6421% | 3.8% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | 0.01838 | -34.2% | -0.6295% | -3.7% |  |
| 2016-05-26 | OVAS@2013-04-30 | OVAS | 0.01828 | -29.1% | -0.5328% | -3.1% |  |
| 2014-12-08 | GDP@2004-01-02 | GDP | 0.02338 | -20.2% | -0.4727% | -2.8% |  |
| 2014-12-01 | GDP@2004-01-02 | GDP | 0.02107 | -21.8% | -0.4597% | -2.7% |  |
| 2020-02-26 | MRNA@2018-12-07 | MRNA | 0.02016 | 22.7% | 0.4581% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.31 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **41,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
