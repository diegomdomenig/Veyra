# r2_fc12_expected_sue_next__lags_h2

The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15, kept 2 sessions after the window ends.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.69 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.79 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 38% / 26% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 18.4% |
| cost-model cost a year | 8.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.99% / 0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.59 | 0.47 |
| residual Sharpe after momentum and reversal | 0.69 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.66 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 3.24 | 2.56 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.36 |
| Sharpe, gross, best-net half-life | 0.76 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.02 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.69** | 0.13 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.59 | 0.57 | 0.13 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.04 | 0.01 | -0.02 | -0.01 | 0.13 | -0.04 | -0.02 | 0.08 | -0.03 | -0.03 | 0.03 | 0.02 | 0.06 | 0.04 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.59 | -1.31% | 3.88% | 30.8% |
| 2 | 0.10 | 0.76 | 0.39% | 2.32% | 18.4% |
| 5 | -0.01 | 0.71 | -0.02% | 1.38% | 11.0% |
| 10 | -0.13 | 0.59 | -0.20% | 0.88% | 7.0% |
| 20 | -0.23 | 0.38 | -0.32% | 0.59% | 4.7% |
| 40 | -0.46 | 0.08 | -0.63% | 0.48% | 3.8% |
| 60 | -0.51 | -0.01 | -0.71% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.17 | 0.14 | 0.12 | 0.15 | 0.12 | 0.09 | 0.06 | 0.08 | 0.11 | 0.11 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.64 | 0.86 | 0.95 | 0.12 | 1.64 | 0.86 |
| 2013 | 0.09 | -0.21 | -1.04 | -0.61 | -1.68 | -0.21 | -1.04 |
| 2014 | 0.07 | -0.00 | -0.74 | -0.58 | -1.52 | -0.00 | -0.74 |
| 2015 | 0.22 | 1.23 | 0.58 | 0.42 | -0.41 | 1.23 | 0.58 |
| 2016 | 0.20 | 2.04 | 1.39 | 1.75 | 0.86 | 2.04 | 1.39 |
| 2017 | 0.36 | 1.24 | 0.43 | 1.59 | 0.58 | 1.24 | 0.43 |
| 2018 | -0.00 | 2.00 | 1.35 | 1.56 | 0.69 | 2.00 | 1.35 |
| 2019 | 0.05 | 1.22 | 0.61 | 1.13 | 0.29 | 1.22 | 0.61 |
| 2020 | 0.19 | -1.65 | -2.18 | -1.35 | -2.05 | -1.65 | -2.18 |
| 2021 | 0.18 | 0.92 | 0.29 | 1.52 | 0.62 | 0.92 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: 76% of the gross P&L (38% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 3.02% against 2.95%).
- Against the market: long side 1.99% a year (Sharpe 0.55), short side 0.94% (Sharpe 0.27; positive = its names lagged the market); long share 68%. Raw: long 9.77%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 2.24% | 0.91 | 0.29 |
| mid | 36% | 1.06% | 0.43 | 0.30 |
| high | -12% | -0.35% | -0.16 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.279% | 9.4% | 1864 |
| AEOS@2004-01-02 | AEO | -0.249% | -8.4% | 2007 |
| CAG@2004-01-02 | CAG | 0.216% | 7.3% | 2213 |
| RH@2012-11-02 | RH | -0.197% | -6.7% | 1660 |
| FNSR@2004-01-02 | FNSR | 0.178% | 6.0% | 1449 |
| SPLK@2012-04-19 | SPLK | 0.173% | 5.9% | 1713 |
| SGH@2017-05-24 | SGH | 0.171% | 5.8% | 759 |
| CONN@2004-01-02 | CONN | 0.169% | 5.7% | 1550 |
| THO@2004-01-02 | THO | 0.161% | 5.5% | 2202 |
| CIEN@2004-01-02 | CIEN | -0.145% | -4.9% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.03388 | 85.2% | 2.8859% | 9.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.01628 | 124.5% | -2.0264% | -6.9% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.05087 | -29.9% | -1.5223% | -5.2% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.02776 | 52.7% | -1.4626% | -5.0% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | -0.04009 | 33.5% | -1.3419% | -4.6% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.03119 | -33.8% | 1.0540% | 3.6% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.03052 | -34.4% | 1.0484% | 3.6% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.02431 | -41.1% | 0.9991% | 3.4% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.02943 | -32.5% | 0.9552% | 3.2% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.02382 | -39.9% | -0.9505% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 57% of the gross P&L (28% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.95% against 2.80%).
- Against the market: long side 1.52% a year (Sharpe 0.35), short side 1.26% (Sharpe 0.29; positive = its names lagged the market); long share 55%. Raw: long 9.21%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 2.65% | 0.85 | 0.28 |
| mid | 26% | 0.72% | 0.24 | 0.29 |
| high | -20% | -0.57% | -0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.379% | 13.5% | 613 |
| AEOS@2004-01-02 | AEO | -0.320% | -11.4% | 676 |
| ANF@2004-01-02 | ANF | -0.254% | -9.1% | 699 |
| SPLK@2012-04-19 | SPLK | 0.250% | 8.9% | 561 |
| MW@2004-01-02 | TLRD | -0.247% | -8.8% | 506 |
| CIEN@2004-01-02 | CIEN | -0.241% | -8.6% | 666 |
| LE@2014-04-07 | LE | 0.241% | 8.6% | 407 |
| DSW@2005-06-29 | DBI | -0.240% | -8.6% | 459 |
| THO@2004-01-02 | THO | 0.226% | 8.0% | 666 |
| CONN@2004-01-02 | CONN | 0.217% | 7.8% | 478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.03924 | 85.2% | 3.3426% | 11.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.02284 | 124.5% | -2.8429% | -10.1% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05467 | -34.4% | 1.8780% | 6.7% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.04559 | -39.9% | -1.8189% | -6.5% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.05568 | -31.4% | -1.7499% | -6.2% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.05656 | -29.9% | -1.6927% | -6.0% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.06265 | 26.4% | 1.6566% | 5.9% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.04112 | -33.8% | 1.3894% | 5.0% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.01969 | 69.1% | -1.3608% | -4.9% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.03958 | -33.0% | -1.3071% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.18 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **62,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
