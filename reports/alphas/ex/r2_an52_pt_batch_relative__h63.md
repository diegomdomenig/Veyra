# r2_an52_pt_batch_relative__h63

As main, DECAY over 63 sessions.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.32 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.48 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 30% / -38% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 1.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.30 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.19 |
| residual Sharpe after momentum and reversal | 0.32 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.36 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.44 | 0.87 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.59 |
| Sharpe, gross, best-net half-life | 0.41 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.20 |
| best-net half-life | 40 | 60 |
| style R² | 0.16 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.41 | **0.32** | 0.32 | -0.03 | 0.15 |
| unsmoothed (h0) | 0.27 | 0.23 | 0.27 | -0.09 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.05 | 0.03 | -0.02 | -0.05 | 0.36 | 0.03 | 0.17 | 0.09 | -0.20 | -0.17 | -0.16 | -0.11 | 0.14 | 0.16 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.27 | 0.17% | 0.79% | 6.3% |
| 2 | 0.04 | 0.22 | 0.16% | 0.62% | 4.9% |
| 5 | 0.06 | 0.23 | 0.26% | 0.53% | 4.2% |
| 10 | -0.03 | 0.13 | -0.11% | 0.47% | 3.7% |
| 20 | 0.04 | 0.19 | 0.17% | 0.40% | 3.2% |
| 40 | 0.27 | 0.41 | 1.00% | 0.37% | 2.9% |
| 60 | 0.25 | 0.40 | 1.00% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.15 | 0.13 | 0.11 | 0.10 | 0.12 | 0.10 | 0.11 | 0.11 | 0.10 | 0.07 | 0.08 | 0.08 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.01 | -0.19 | -0.61 | -0.92 | 0.01 | -0.19 |
| 2013 | 0.02 | 0.44 | 0.17 | -0.36 | -0.68 | 0.44 | 0.17 |
| 2014 | 0.28 | 0.72 | 0.61 | 0.72 | 0.60 | 0.72 | 0.61 |
| 2015 | 0.02 | 0.99 | 0.89 | 1.20 | 1.12 | 0.99 | 0.89 |
| 2016 | -0.08 | 0.34 | 0.22 | -0.39 | -0.53 | 0.34 | 0.22 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.15 | 0.07 | -0.10 | 0.36 | 0.04 | 0.07 | -0.10 |
| 2019 | -0.04 | -0.02 | -0.19 | 0.26 | -0.08 | -0.02 | -0.19 |
| 2020 | 0.25 | 0.27 | 0.07 | 0.77 | 0.40 | 0.27 | 0.07 |
| 2021 | 0.16 | 0.86 | 0.63 | -0.15 | -0.56 | 0.86 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.41

- Top 1% of name-days: 15% of the gross P&L (30% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.77% against 1.56%).
- Against the market: long side 0.47% a year (Sharpe 0.09), short side 1.06% (Sharpe 0.19; positive = its names lagged the market); long share 31%. Raw: long 7.28%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.73% | 0.35 | 0.06 |
| mid | 11% | 0.18% | 0.07 | 0.17 |
| high | 42% | 0.65% | 0.24 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.492% | -31.6% | 181 |
| SYRG@2011-07-27 | SYRG | 0.425% | 27.3% | 181 |
| LUV@2004-01-02 | LUV | -0.322% | -20.7% | 1143 |
| KOG@2006-06-21 |  | 0.251% | 16.1% | 49 |
| VVUS@2004-01-02 | VVUS | -0.229% | -14.7% | 622 |
| CXO@2007-08-03 |  | -0.211% | -13.6% | 1335 |
| CRM@2004-06-23 | CRM | -0.178% | -11.4% | 1586 |
| LEAP@2005-06-29 |  | -0.175% | -11.3% | 363 |
| TWTR@2013-11-07 | TWTR | 0.169% | 10.8% | 928 |
| ADXS@2013-10-17 | ADXS | 0.167% | 10.7% | 100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.14745 | -18.5% | -2.7310% | -17.6% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.17085 | 14.8% | 2.5220% | 16.2% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12546 | -19.4% | -2.4325% | -15.6% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.15799 | 14.7% | 2.3228% | 14.9% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.17271 | -11.6% | -2.0002% | -12.9% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.16612 | 11.8% | 1.9609% | 12.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02242 | 77.5% | -1.7382% | -11.2% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.06796 | -23.4% | 1.5909% | 10.2% |  |
| 2016-06-27 | NOW@2012-06-29 | NOW | 0.16110 | -9.5% | -1.5256% | -9.8% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.06329 | -24.1% | 1.5229% | 9.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 36% of the gross P&L (23% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.41% against 1.11%).
- Against the market: long side 0.08% a year (Sharpe 0.02), short side 1.01% (Sharpe 0.17; positive = its names lagged the market); long share 8%. Raw: long 6.32%, short -5.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.45% | 0.19 | 0.05 |
| mid | -16% | -0.18% | -0.06 | 0.15 |
| high | 76% | 0.84% | 0.30 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYRG@2011-07-27 | SYRG | 0.618% | 55.6% | 93 |
| NOG@2008-03-26 | NOG | -0.592% | -53.3% | 101 |
| LEAP@2005-06-29 | LEAP | -0.388% | -34.9% | 134 |
| REGN@2004-01-02 | REGN | 0.333% | 30.0% | 768 |
| VVUS@2004-01-02 | VVUS | -0.322% | -29.0% | 237 |
| NE@2004-01-02 | NE | 0.318% | 28.6% | 147 |
| TWTR@2013-11-07 | TWTR | 0.279% | 25.1% | 491 |
| CRZO@2004-01-02 | CRZO | 0.245% | 22.1% | 126 |
| PVA@2004-01-02 | PVA | -0.241% | -21.7% | 167 |
| SAGE@2014-07-18 | SAGE | 0.234% | 21.0% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02570 | 112.4% | -2.8888% | -26.0% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.15307 | -18.5% | -2.8352% | -25.5% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.18319 | 14.7% | 2.6933% | 24.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03404 | 77.5% | -2.6391% | -23.8% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.16956 | 14.8% | 2.5028% | 22.5% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12538 | -19.4% | -2.4308% | -21.9% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.19658 | 11.8% | 2.3205% | 20.9% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.11469 | 19.2% | -2.1967% | -19.8% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.17164 | -11.6% | -1.9877% | -17.9% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | -0.12998 | 14.4% | -1.8696% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.21 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **92,899**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
