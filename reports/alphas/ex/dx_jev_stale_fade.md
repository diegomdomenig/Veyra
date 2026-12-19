# dx_jev_stale_fade

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=1, rank].

Family D, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.34 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.62 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 33% / -45% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0122 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / -0.95% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.47 | **0.34** | -0.02 | 0.13 | 0.04 |
| unsmoothed (h0) | 0.37 | 0.31 | 0.04 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | -0.06 | 0.07 | -0.05 | -0.03 | -0.13 | -0.10 | -0.03 | -0.09 | 0.09 | 0.11 | 0.06 | 0.05 | -0.03 | 0.06 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | 0.37 | -19.76% | 21.93% | 174.0% |
| 2 | -1.80 | 0.28 | -7.02% | 7.88% | 62.5% |
| 5 | -0.98 | 0.44 | -2.97% | 4.06% | 32.2% |
| 10 | -0.58 | 0.47 | -1.48% | 2.45% | 19.5% |
| 20 | -0.48 | 0.32 | -1.09% | 1.55% | 12.3% |
| 40 | -0.46 | 0.15 | -1.01% | 1.08% | 8.6% |
| 60 | -0.42 | 0.12 | -0.92% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | 0.09 | -0.19 | -0.28 | -0.20 | 0.27 | -0.51 | -0.08 | -0.21 | 0.15 | -0.34 | 0.06 | -0.31 | 0.07 | 0.12 | 0.33 | -0.16 | 0.11 | 0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.74 | 0.91 | -0.54 | 0.55 | -4.72 | 1.14 | 0.44 |
| 2013 | 0.32 | 2.03 | 0.67 | 0.84 | -3.95 | 1.41 | 0.75 |
| 2014 | 0.66 | 1.83 | 0.02 | 1.56 | -3.84 | 0.19 | -0.74 |
| 2015 | 0.41 | -0.39 | -1.77 | -0.85 | -5.26 | -1.29 | -1.95 |
| 2016 | -0.58 | 1.83 | 0.73 | 0.08 | -2.87 | 1.83 | 1.21 |
| 2017 | -0.40 | 1.86 | 0.50 | 0.07 | -3.38 | 0.61 | 0.07 |
| 2018 | -0.90 | -2.17 | -3.33 | -1.21 | -4.35 | -1.79 | -2.33 |
| 2019 | -1.07 | -1.10 | -2.19 | -0.43 | -4.20 | 0.60 | 0.01 |
| 2020 | 0.73 | 1.76 | 1.01 | 1.36 | -0.92 | -0.44 | -0.87 |
| 2021 | 0.09 | -0.60 | -1.25 | 1.54 | -1.21 | -0.39 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.47

- Top 1% of name-days: 85% of the gross P&L (33% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.45% against 1.22%).
- Against the market: long side 1.03% a year (Sharpe 0.46), short side 0.20% (Sharpe 0.08; positive = its names lagged the market); long share 84%. Raw: long 8.80%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.10% | 0.14 | 0.12 |
| mid | 70% | 0.85% | 0.63 | 0.25 |
| high | 22% | 0.26% | 0.12 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.494% | -40.5% | 2284 |
| WFR@2004-01-02 | SUNE | 0.238% | 19.5% | 671 |
| NVAX@2004-01-02 | NVAX | -0.199% | -16.3% | 985 |
| TSLA@2010-06-29 | TSLA | 0.158% | 12.9% | 2516 |
| QCOM@2004-01-02 | QCOM | -0.128% | -10.5% | 2516 |
| PCG@2004-01-02 | PCG | -0.119% | -9.7% | 2516 |
| MRNA@2018-12-07 | MRNA | 0.105% | 8.6% | 525 |
| AVII@2004-01-02 | SRPT | -0.100% | -8.2% | 2328 |
| BBG@2004-12-10 | HPR | -0.092% | -7.6% | 1363 |
| DISH@2004-01-02 | DISH | 0.083% | 6.8% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01256 | 134.8% | -1.6934% | -13.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01470 | 92.7% | -1.3631% | -11.2% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.03313 | -39.4% | 1.3047% | 10.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01168 | 103.9% | -1.2141% | -10.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01170 | 67.9% | -0.7942% | -6.5% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01526 | 51.1% | -0.7794% | -6.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01015 | -60.0% | 0.6090% | 5.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00919 | 62.5% | -0.5748% | -4.7% |  |
| 2021-05-05 | FEAC@2020-04-27 | SKLZ | -0.06557 | -8.7% | 0.5722% | 4.7% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01198 | -44.3% | 0.5304% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 124% of the gross P&L (56% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.54% against 2.41%).
- Against the market: long side 0.29% a year (Sharpe 0.06), short side 2.11% (Sharpe 0.42; positive = its names lagged the market); long share 12%. Raw: long 8.03%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.68% | 0.76 | 0.19 |
| mid | 21% | 0.50% | 0.12 | 0.26 |
| high | 10% | 0.24% | 0.05 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.372% | -15.4% | 2177 |
| WFR@2004-01-02 | SUNE | 0.368% | 15.2% | 671 |
| QCOM@2004-01-02 | QCOM | -0.337% | -13.9% | 2514 |
| SFIX@2017-11-17 | SFIX | -0.313% | -13.0% | 795 |
| BGC@2004-01-02 |  | -0.268% | -11.1% | 1617 |
| GME@2004-01-02 | GME | -0.262% | -10.9% | 2282 |
| UNFI@2004-01-02 | UNFI | 0.260% | 10.8% | 2514 |
| AL@2011-04-19 | AL | 0.252% | 10.4% | 2452 |
| IPOA@2017-09-29 | SPCE | 0.248% | 10.3% | 545 |
| FL@2004-01-02 | FL | -0.247% | -10.2% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-22 | GME@2004-01-02 | GME | -0.07407 | 51.1% | -3.7837% | -15.7% |  |
| 2017-12-04 | BGC@2004-01-02 | BGC | -0.07727 | 35.1% | -2.7115% | -11.2% |  |
| 2017-08-18 | FL@2004-01-02 | FL | 0.09684 | -27.9% | -2.7043% | -11.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.04512 | 57.4% | 2.5914% | 10.7% |  |
| 2020-10-16 | NAV@2004-01-02 | NAV | 0.10921 | 22.9% | 2.4974% | 10.4% |  |
| 2016-02-26 | WTW@2004-01-02 | WTW | -0.08464 | -29.2% | 2.4711% | 10.2% |  |
| 2016-03-01 | OCN@2004-01-02 | OCN | 0.04912 | -44.3% | -2.1774% | -9.0% |  |
| 2019-04-16 | QCOM@2004-01-02 | QCOM | -0.08555 | 23.2% | -1.9854% | -8.2% |  |
| 2021-03-03 | TTD@2016-09-21 | TTD | 0.15278 | -12.8% | -1.9526% | -8.1% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.06063 | -32.0% | 1.9426% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.15 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **84,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
