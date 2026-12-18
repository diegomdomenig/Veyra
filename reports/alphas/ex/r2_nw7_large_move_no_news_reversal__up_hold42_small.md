# r2_nw7_large_move_no_news_reversal__up_hold42_small

__up_hold42 in the small half (market-cap rank > 1,000).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 18% / -2% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.34 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.76 | 0.33 |
| residual Sharpe after momentum and reversal | 0.48 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.43 |
| rank IC x 100 | -0.25 | 0.38 |
| IC t-stat | -1.55 | 3.42 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.11 |
| Sharpe, gross, best-net half-life | 0.73 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.06 |
| best-net half-life | 5 | 10 |
| style R² | 0.17 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.48** | 0.03 | 0.18 | 0.14 |
| unsmoothed (h0) | 0.76 | 0.48 | 0.03 | 0.18 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.05 | 0.14 | -0.23 | 0.30 | 0.08 | -0.13 | 0.11 | -0.10 | -0.02 | -0.02 | -0.00 | 0.02 | 0.09 | 0.17 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.76 | 0.24% | 0.89% | 7.1% |
| 2 | 0.21 | 0.75 | 0.37% | 0.68% | 5.4% |
| 5 | 0.23 | 0.73 | 0.38% | 0.60% | 4.8% |
| 10 | 0.21 | 0.69 | 0.34% | 0.54% | 4.3% |
| 20 | 0.11 | 0.57 | 0.17% | 0.46% | 3.7% |
| 40 | -0.01 | 0.41 | -0.02% | 0.39% | 3.1% |
| 60 | -0.07 | 0.33 | -0.11% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.24 | -0.24 | -0.25 | -0.26 | -0.28 | -0.30 | -0.30 | -0.31 | -0.32 | -0.35 | -0.36 | -0.37 | -0.37 | -0.40 | -0.41 | -0.41 | -0.43 | -0.42 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 2.16 | 1.34 | 2.16 | 1.34 | 1.72 | 1.10 |
| 2013 | 0.25 | 0.26 | -0.59 | 0.26 | -0.59 | 0.45 | -0.19 |
| 2014 | -0.73 | 1.46 | 0.69 | 1.46 | 0.69 | 1.17 | 0.52 |
| 2015 | 0.06 | 1.31 | 0.49 | 1.31 | 0.49 | 1.21 | 0.57 |
| 2016 | 0.26 | -1.23 | -1.91 | -1.23 | -1.91 | -0.97 | -1.46 |
| 2017 | -0.56 | 0.78 | 0.12 | 0.78 | 0.12 | 0.94 | 0.42 |
| 2018 | -0.52 | -0.00 | -0.82 | -0.00 | -0.82 | -1.15 | -1.80 |
| 2019 | -0.39 | 0.87 | 0.27 | 0.87 | 0.27 | 1.27 | 0.81 |
| 2020 | -0.36 | 1.37 | 0.93 | 1.37 | 0.93 | 1.25 | 0.86 |
| 2021 | -0.31 | 0.76 | 0.20 | 0.76 | 0.20 | 1.26 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -55% of the gross P&L (18% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.41% against 1.39%).
- Against the market: long side 0.72% a year (Sharpe 0.51), short side 0.68% (Sharpe 0.32; positive = its names lagged the market); long share 51%. Raw: long 8.59%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.47% | -0.25 | 0.55 |
| mid | 109% | 1.50% | 1.18 | 0.32 |
| high | 26% | 0.35% | 0.40 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.066% | 4.8% | 2328 |
| BE@2018-07-25 | BE | -0.059% | -4.2% | 547 |
| GME@2004-01-02 | GME | -0.056% | -4.1% | 2285 |
| MSTR@2004-01-02 | MSTR | -0.055% | -3.9% | 2517 |
| GTT@2013-06-17 | GTT | -0.047% | -3.4% | 819 |
| PCRX@2011-02-03 | PCRX | -0.045% | -3.2% | 2347 |
| ZONA@2004-01-02 | RPRX | 0.043% | 3.1% | 674 |
| NVAX@2004-01-02 | NVAX | 0.042% | 3.1% | 985 |
| SPPI@2004-01-02 | SPPI | 0.042% | 3.0% | 1592 |
| SNTA@2007-02-06 | MDGL | 0.041% | 3.0% | 1319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00285 | 193.5% | -0.5521% | -4.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00263 | 119.6% | -0.3145% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00181 | 170.8% | -0.3089% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00262 | 114.4% | -0.2995% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00173 | 172.2% | -0.2982% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00204 | 134.8% | -0.2757% | -2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00248 | 106.0% | -0.2631% | -1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00282 | 85.3% | -0.2409% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00227 | 103.9% | -0.2359% | -1.7% |  |
| 2020-06-30 | BE@2018-07-25 | BE | -0.00713 | 32.4% | -0.2308% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.08 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **55,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
