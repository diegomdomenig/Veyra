# r2_ea19_streak_break__rec

EA19 as a record, not an unbroken run: a miss scores -max(B, 0), a beat +max(-B, 0), where B = (beats - misses) / n over the previous 8 releases (at least 4); held 42 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.17 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.08 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -447% / 16% / -732% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.16 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.46 | -0.59 |
| residual Sharpe after momentum and reversal | -0.17 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.18 |
| rank IC x 100 | 0.22 | -0.15 |
| IC t-stat | 0.79 | -0.55 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.73 |
| Sharpe, gross, best-net half-life | -0.06 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.50 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.06 | **-0.17** | 0.15 | -0.01 | 0.18 |
| unsmoothed (h0) | -0.46 | -0.57 | 0.14 | -0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.01 | 0.32 | 0.09 | 0.04 | -0.10 | 0.39 | 0.07 | -0.07 | 0.03 | -0.23 | -0.26 | -0.40 | -0.25 | 0.21 | 0.44 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | -0.46 | -2.91% | 1.67% | 13.3% |
| 2 | -1.03 | -0.36 | -2.09% | 1.11% | 8.8% |
| 5 | -0.77 | -0.23 | -1.48% | 0.78% | 6.2% |
| 10 | -0.51 | -0.06 | -0.95% | 0.59% | 4.6% |
| 20 | -0.45 | -0.06 | -0.84% | 0.47% | 3.8% |
| 40 | -0.65 | -0.29 | -1.18% | 0.40% | 3.2% |
| 60 | -0.92 | -0.57 | -1.65% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.35 | 0.34 | 0.46 | 0.40 | 0.33 | 0.33 | 0.33 | 0.31 | 0.27 | 0.24 | 0.18 | 0.11 | 0.07 | 0.04 | -0.00 | 0.15 | 0.14 | 0.27 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | -0.17 | -0.61 | -1.03 | -1.92 | 0.15 | -0.24 |
| 2023 | 0.45 | 0.05 | -0.41 | 0.11 | -0.78 | -0.28 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.06

- Top 1% of name-days: -447% of the gross P&L (16% of the absolute contributions); top 10 names: -732%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.14% against -0.11%).
- Against the market: long side 0.33% a year (Sharpe 0.27), short side -0.40% (Sharpe -0.23; positive = its names lagged the market); long share -439%. Raw: long 1.22%, short -1.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -58% | 0.07% | 0.07 | 0.35 |
| mid | 467% | -0.53% | -0.47 | 0.34 |
| high | -308% | 0.35% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.471% | -415.7% | 481 |
| SNTA@2007-02-06 | MDGL | -0.217% | 191.7% | 501 |
| AFRM@2021-01-13 | AFRM | 0.177% | -156.1% | 500 |
| SI@2019-11-07 | SI | 0.169% | -149.2% | 314 |
| CHRS@2014-11-06 | CHRS | -0.142% | 125.3% | 375 |
| SBNY@2004-03-23 |  | 0.135% | -118.9% | 314 |
| PBF@2012-12-13 | PBF | 0.120% | -105.7% | 501 |
| SIVB@2004-01-02 |  | 0.119% | -105.0% | 314 |
| PTGX@2016-08-11 | PTGX | -0.112% | 98.5% | 480 |
| FRO@2004-01-02 | FRO | 0.110% | -96.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00136 | 268.1% | -0.3636% | 161.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00141 | 118.4% | 0.1674% | -74.3% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00257 | -49.9% | -0.1284% | 57.0% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00230 | -55.0% | 0.1263% | -56.1% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00180 | 69.7% | 0.1255% | -55.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00142 | -83.1% | 0.1181% | -52.5% | yes |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00199 | -57.7% | 0.1146% | -50.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00057 | 198.9% | -0.1131% | 50.2% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00182 | 56.0% | 0.1018% | -45.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00149 | 68.4% | -0.1017% | 45.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 177% of the gross P&L (21% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.92% against -0.99%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.99% (Sharpe -0.45; positive = its names lagged the market); long share -5%. Raw: long 0.95%, short -1.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -71% | 0.70% | 0.59 | 0.35 |
| mid | 170% | -1.68% | -1.31 | 0.34 |
| high | 1% | -0.01% | -0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.372% | -37.8% | 481 |
| ACCD@2020-07-02 | ACCD | -0.300% | 30.4% | 501 |
| SNTA@2007-02-06 | MDGL | -0.205% | 20.7% | 501 |
| TLRY@2018-07-19 | TLRY | -0.177% | 17.9% | 83 |
| MARA@2014-07-28 | MARA | 0.174% | -17.7% | 481 |
| RETA@2016-05-26 |  | -0.168% | 17.0% | 439 |
| PLCE@2004-01-02 | PLCE | -0.162% | 16.5% | 501 |
| AZZ@2004-01-02 | AZZ | -0.162% | 16.4% | 501 |
| CHWY@2019-06-14 | CHWY | 0.155% | -15.7% | 501 |
| FATE@2013-10-01 | FATE | -0.153% | 15.5% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00201 | 198.9% | -0.4004% | 20.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00131 | 268.1% | -0.3520% | 17.9% |  |
| 2023-07-13 | VSAT@2004-01-02 | VSAT | -0.00925 | -28.5% | 0.2633% | -13.4% |  |
| 2022-07-13 | GOSS@2019-02-08 | GOSS | 0.00766 | 31.9% | 0.2444% | -12.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00323 | -61.5% | -0.1985% | 10.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00165 | 118.4% | 0.1949% | -9.9% |  |
| 2023-07-12 | SILK@2019-04-04 | SILK | -0.00644 | -28.6% | 0.1841% | -9.4% |  |
| 2022-01-18 | ACCD@2020-07-02 | ACCD | 0.01665 | -10.5% | -0.1755% | 8.9% |  |
| 2022-01-21 | SI@2019-11-07 | SI | -0.01302 | -13.5% | 0.1752% | -8.9% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00350 | -49.9% | -0.1747% | 8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.03 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **3,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
