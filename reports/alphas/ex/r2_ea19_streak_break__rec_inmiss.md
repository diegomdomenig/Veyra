# r2_ea19_streak_break__rec_inmiss

EA19 record reading among misses only: a miss scores -B (B = (beats - misses) / n over the previous 8 releases, at least 4), ranked among the names with a live miss: does a habitual beater's miss drift more than another miss? Held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.10 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -297% / 16% / -360% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | 0.13 |
| residual Sharpe after momentum and reversal | -0.04 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | 0.06 |
| rank IC x 100 | -0.03 | -0.08 |
| IC t-stat | -0.66 | -1.32 |
| P&L t-stat, gross, unsmoothed | -0.08 | 0.38 |
| Sharpe, gross, best-net half-life | -0.10 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.03 | **-0.04** | 0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.03 | -0.04 | 0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.25 | -0.07 | -0.03 | 0.13 | 0.14 | -0.05 | 0.03 | -0.03 | -0.07 | -0.01 | -0.22 | -0.03 | 0.10 | 0.11 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.03 | -2.29% | 1.99% | 15.8% |
| 2 | -0.61 | -0.11 | -1.71% | 1.18% | 9.4% |
| 5 | -0.52 | -0.11 | -1.24% | 0.77% | 6.1% |
| 10 | -0.44 | -0.09 | -0.98% | 0.56% | 4.4% |
| 20 | -0.41 | -0.10 | -0.86% | 0.43% | 3.4% |
| 40 | -0.45 | -0.16 | -0.88% | 0.35% | 2.8% |
| 60 | -0.51 | -0.23 | -0.96% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.03 | -0.04 | -0.04 | -0.02 | -0.03 | -0.04 | -0.06 | -0.09 | -0.08 | -0.06 | -0.07 | -0.09 | -0.10 | -0.13 | -0.11 | -0.10 | -0.10 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.36 | -1.07 | -1.56 | -1.07 | -1.56 | -1.28 | -1.60 |
| 2014 | -0.02 | -0.27 | -1.26 | -0.27 | -1.26 | -2.45 | -2.88 |
| 2015 | 0.01 | -1.68 | -2.50 | -1.68 | -2.50 | -2.04 | -2.41 |
| 2016 | 0.16 | 0.59 | -0.17 | 0.59 | -0.17 | 0.64 | 0.28 |
| 2017 | 0.02 | -0.36 | -1.14 | -0.36 | -1.14 | 0.63 | 0.29 |
| 2018 | 0.11 | 0.53 | -0.29 | 0.53 | -0.29 | 0.17 | -0.19 |
| 2019 | -0.08 | 0.53 | -0.26 | 0.53 | -0.26 | 0.87 | 0.52 |
| 2020 | -0.05 | 1.30 | 0.69 | 1.30 | 0.69 | 2.58 | 2.31 |
| 2021 | -0.27 | -0.52 | -1.06 | -0.52 | -1.06 | -1.85 | -2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.03

- Top 1% of name-days: -297% of the gross P&L (16% of the absolute contributions); top 10 names: -360%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.32% against -0.09%).
- Against the market: long side 0.13% a year (Sharpe 0.04), short side -0.21% (Sharpe -0.08; positive = its names lagged the market); long share -173%. Raw: long 6.08%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -127% | 0.11% | 0.05 | 0.31 |
| mid | -393% | 0.33% | 0.15 | 0.30 |
| high | 620% | -0.53% | -0.30 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PAGS@2018-01-24 | PAGS | 0.218% | -256.3% | 252 |
| JCP@2004-01-02 | JCP | -0.200% | 235.0% | 141 |
| AVYA@2018-01-17 | AVYA | 0.198% | -233.0% | 210 |
| ZGNX@2010-11-23 | ZGNX | -0.184% | 215.9% | 455 |
| TSRO@2012-06-28 | TSRO | 0.154% | -180.9% | 714 |
| FTI@2004-01-02 | FTI | -0.145% | 170.9% | 795 |
| NAV@2004-01-02 | NAV | -0.138% | 162.1% | 672 |
| MW@2004-01-02 | TLRD | 0.136% | -159.7% | 203 |
| FCEL@2004-01-02 | FCEL | 0.135% | -159.2% | 123 |
| IMMU@2004-01-02 | IMMU | 0.132% | -155.0% | 450 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | PAGS@2018-01-24 | PAGS | -0.15637 | -12.3% | 1.9221% | -226.2% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | 0.09102 | 19.9% | 1.8102% | -213.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01718 | 96.0% | 1.6486% | -194.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00916 | 172.2% | -1.5782% | 185.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.04776 | 27.8% | 1.3269% | -156.1% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.02187 | 50.7% | -1.1083% | 130.4% |  |
| 2017-10-13 | LCI@2004-01-02 | LCI | -0.08499 | 11.2% | -0.9556% | 112.5% |  |
| 2021-10-15 | STNE@2018-10-25 | STNE | 0.08520 | 11.2% | 0.9521% | -112.0% |  |
| 2021-07-20 | PAGS@2018-01-24 | PAGS | 0.10945 | 8.5% | 0.9319% | -109.7% |  |
| 2019-10-10 | GLNG@2004-01-02 | GLNG | 0.09784 | 8.7% | 0.8550% | -100.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.05 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **50,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
