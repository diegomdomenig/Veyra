# r2_an14_rc_valuation_vs_fundamental__all_up

Control: every upgrade against every other universe name at 0 (ungated rank), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 13% / 35% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.61 |
| residual Sharpe after momentum and reversal | 1.02 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.71 |
| rank IC x 100 | -0.04 | 0.18 |
| IC t-stat | -0.39 | 1.98 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.15 |
| Sharpe, gross, best-net half-life | 0.86 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **1.02** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.92 | 1.02 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.29 | 0.20 | -0.11 | 0.09 | -0.04 | -0.05 | -0.25 | 0.15 | 0.03 | 0.16 | 0.20 | 0.22 | -0.10 | 0.23 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.92 | -0.09% | 0.85% | 6.8% |
| 2 | -0.04 | 0.78 | -0.04% | 0.65% | 5.1% |
| 5 | 0.02 | 0.77 | 0.02% | 0.57% | 4.5% |
| 10 | 0.13 | 0.82 | 0.15% | 0.52% | 4.1% |
| 20 | 0.25 | 0.87 | 0.29% | 0.45% | 3.6% |
| 40 | 0.33 | 0.87 | 0.40% | 0.39% | 3.1% |
| 60 | 0.38 | 0.86 | 0.47% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.04 | -0.04 | -0.03 | -0.02 | 0.00 | -0.00 | 0.03 | 0.02 | 0.02 | 0.03 | 0.04 | 0.03 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.91 | 0.78 | 1.91 | 0.78 | 1.47 | 0.93 |
| 2013 | 0.38 | 2.39 | 1.22 | 2.39 | 1.22 | 1.62 | 1.03 |
| 2014 | -0.01 | 1.29 | 0.10 | 1.29 | 0.10 | 0.51 | -0.02 |
| 2015 | 0.19 | 2.62 | 1.57 | 2.62 | 1.57 | 0.78 | 0.28 |
| 2016 | 0.08 | -0.07 | -1.05 | -0.07 | -1.05 | 0.45 | 0.02 |
| 2017 | -0.63 | -0.72 | -1.83 | -0.72 | -1.83 | -0.02 | -0.56 |
| 2018 | -0.16 | 1.14 | -0.05 | 1.14 | -0.05 | 3.02 | 2.44 |
| 2019 | -0.06 | 1.69 | 0.64 | 1.69 | 0.64 | 1.45 | 0.89 |
| 2020 | -0.35 | -0.87 | -1.70 | -0.87 | -1.70 | -1.25 | -1.66 |
| 2021 | -0.20 | 1.00 | 0.21 | 1.00 | 0.21 | 1.88 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 116% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.10% against 1.01%).
- Against the market: long side 0.70% a year (Sharpe 0.59), short side 0.29% (Sharpe 0.41; positive = its names lagged the market); long share 71%. Raw: long 8.58%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.16% | 0.22 | 0.21 |
| mid | 42% | 0.43% | 0.62 | 0.33 |
| high | 42% | 0.42% | 0.49 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.043% | 4.3% | 985 |
| CD@2004-01-02 | CAR | 0.039% | 3.8% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.038% | 3.8% | 2517 |
| W@2014-10-02 | W | 0.037% | 3.6% | 1574 |
| MOS@2004-10-25 | MOS | 0.035% | 3.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.034% | 3.4% | 2517 |
| OSK@2004-01-02 | OSK | 0.034% | 3.4% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.033% | 3.3% | 588 |
| BOLD@2016-07-20 |  | 0.031% | 3.1% | 484 |
| FTI@2004-01-02 | FTI | 0.031% | 3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00198 | 106.0% | 0.2102% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00182 | 112.4% | 0.2042% | 2.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00153 | 108.3% | 0.1659% | 1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00192 | -82.8% | -0.1594% | -1.6% | yes |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00173 | 84.4% | 0.1458% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00119 | 103.9% | -0.1237% | -1.2% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00265 | -46.1% | -0.1222% | -1.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00205 | -59.5% | -0.1221% | -1.2% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00197 | 60.2% | 0.1189% | 1.2% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00212 | 55.3% | 0.1172% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.31 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **90,085**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
