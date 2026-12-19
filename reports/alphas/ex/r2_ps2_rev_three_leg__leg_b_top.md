# r2_ps2_rev_three_leg__leg_b_top

Minus the open -> VWAP leg (3 days, close panel, d = t-1) within the more liquid half.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.53 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.95 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 15% / -2% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 22.8% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 1.55% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.60 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.70 | 0.40 |
| residual Sharpe after momentum and reversal | 0.53 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.62 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 0.72 | 0.75 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.31 |
| Sharpe, gross, best-net half-life | 0.83 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.08 |
| best-net half-life | 10 | 20 |
| style R² | 0.51 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.93 | **0.53** | -0.04 | 0.76 | 0.65 |
| unsmoothed (h0) | 0.70 | 0.15 | 0.02 | 0.64 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.34 | 0.02 | -0.08 | 0.08 | 0.22 | -0.14 | -0.64 | -0.02 | -0.23 | 0.10 | 0.21 | 0.15 | 0.13 | 0.00 | 0.51 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.70 | -8.22% | 10.21% | 81.0% |
| 2 | -0.83 | 0.91 | -2.84% | 5.72% | 45.4% |
| 5 | -0.26 | 0.93 | -0.93% | 3.93% | 31.2% |
| 10 | -0.05 | 0.83 | -0.17% | 2.87% | 22.8% |
| 20 | -0.06 | 0.59 | -0.20% | 2.06% | 16.3% |
| 40 | -0.18 | 0.29 | -0.66% | 1.48% | 11.7% |
| 60 | -0.27 | 0.12 | -1.01% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.12 | 0.09 | 0.15 | 0.13 | 0.03 | -0.01 | -0.04 | 0.05 | 0.09 | -0.01 | -0.07 | -0.00 | 0.03 | 0.09 | 0.00 | -0.02 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.49 | -0.42 | 2.46 | -3.44 | 1.55 | 0.30 |
| 2013 | 0.03 | 2.62 | 0.26 | 1.22 | -5.82 | 2.12 | 0.46 |
| 2014 | -0.09 | -0.07 | -1.66 | -0.55 | -5.56 | -0.55 | -1.64 |
| 2015 | 0.15 | 0.30 | -1.29 | 0.96 | -3.54 | -0.19 | -1.34 |
| 2016 | -0.25 | 0.61 | -1.05 | 0.14 | -4.18 | 0.96 | -0.26 |
| 2017 | 0.30 | 2.52 | 0.18 | 2.20 | -3.72 | 2.09 | 0.33 |
| 2018 | 0.11 | 0.46 | -1.35 | 0.94 | -3.58 | 0.12 | -1.21 |
| 2019 | -0.22 | 0.99 | -0.62 | -0.78 | -5.19 | 1.51 | 0.30 |
| 2020 | 0.20 | 1.07 | 0.50 | 1.45 | -0.13 | 0.84 | 0.41 |
| 2021 | -0.03 | 1.28 | 0.45 | 0.18 | -2.08 | 1.47 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.93

- Top 1% of name-days: 56% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.28% against 3.26%).
- Against the market: long side 1.55% a year (Sharpe 0.62), short side 1.71% (Sharpe 0.70; positive = its names lagged the market); long share 48%. Raw: long 9.42%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.35 | 0.00 |
| mid | 43% | 1.41% | 1.03 | 0.34 |
| high | 56% | 1.83% | 0.71 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.063% | 1.9% | 39 |
| PCG@2004-01-02 | PCG | 0.055% | 1.7% | 2517 |
| VIA.B@2004-01-02 | VIAC | -0.043% | -1.3% | 2517 |
| DXC@2017-04-03 | DXC | -0.043% | -1.3% | 945 |
| X@2004-01-02 | X | -0.043% | -1.3% | 2517 |
| RH@2012-11-02 | RH | -0.041% | -1.3% | 2054 |
| SCTY@2012-12-13 |  | -0.040% | -1.2% | 755 |
| MOH@2004-01-02 | MOH | 0.039% | 1.2% | 2475 |
| NBL@2004-01-02 |  | 0.039% | 1.2% | 2224 |
| UNFI@2004-01-02 | UNFI | -0.039% | -1.2% | 2341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00426 | 140.1% | 0.5970% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00226 | 199.7% | -0.4507% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3333% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00195 | 134.8% | -0.2624% | -0.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00328 | 77.5% | 0.2547% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00247 | 95.2% | -0.2350% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00178 | 103.9% | 0.1853% | 0.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00252 | 73.1% | 0.1839% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00167 | 108.0% | -0.1801% | -0.6% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.00542 | 32.6% | 0.1768% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.24% against 2.24%).
- Against the market: long side 1.12% a year (Sharpe 0.47), short side 1.12% (Sharpe 0.48; positive = its names lagged the market); long share 50%. Raw: long 9.00%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 42% | 0.94% | 0.70 | 0.34 |
| high | 58% | 1.30% | 0.57 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.094% | -4.2% | 2249 |
| PBCT@2007-05-14 | PBCT | 0.055% | 2.5% | 2517 |
| VRX@2004-01-02 | BHC | 0.055% | 2.4% | 2517 |
| NBR@2004-01-02 | NBR | 0.052% | 2.3% | 1746 |
| PCG@2004-01-02 | PCG | 0.052% | 2.3% | 2517 |
| SIG@2004-11-16 | SIG | 0.043% | 1.9% | 2376 |
| CLVS@2011-11-16 | CLVS | 0.042% | 1.9% | 1619 |
| CLF@2004-01-02 | CLF | -0.042% | -1.9% | 2219 |
| FB@2012-05-18 | FB | 0.042% | 1.9% | 2161 |
| ACAD@2004-05-27 | ACAD | 0.041% | 1.8% | 2006 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00194 | 295.4% | 0.5740% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00170 | 199.7% | -0.3403% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00232 | 140.1% | 0.3246% | 1.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00284 | 87.0% | -0.2469% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00182 | 134.8% | -0.2452% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00231 | 98.0% | -0.2263% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00222 | 92.7% | -0.2058% | -0.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00219 | -86.4% | -0.1889% | -0.8% | yes |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00317 | -57.8% | 0.1829% | 0.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00284 | 62.1% | -0.1762% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.05 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **76,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
