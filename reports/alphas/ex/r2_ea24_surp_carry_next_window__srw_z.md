# r2_ea24_surp_carry_next_window__srw_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; SRW in W(3), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -629% / 19% / -66% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.11 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.18 | -0.15 |
| residual Sharpe after momentum and reversal | -0.19 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.10 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 1.22 | 1.93 |
| P&L t-stat, gross, unsmoothed | -0.52 | -0.47 |
| Sharpe, gross, best-net half-life | 0.08 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.35 |
| best-net half-life | 60 | 40 |
| style R² | 0.34 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **-0.19** | 0.25 | 0.03 | 0.27 |
| unsmoothed (h0) | -0.18 | -0.28 | 0.21 | 0.25 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.03 | 0.03 | -0.03 | 0.03 | 0.46 | -0.07 | 0.28 | 0.09 | -0.26 | -0.26 | -0.01 | -0.16 | 0.33 | 0.34 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.18 | -7.59% | 5.58% | 44.3% |
| 2 | -0.84 | -0.42 | -5.98% | 2.83% | 22.5% |
| 5 | -0.56 | -0.11 | -2.28% | 1.64% | 13.0% |
| 10 | -0.46 | -0.01 | -1.24% | 1.00% | 7.9% |
| 20 | -0.27 | 0.07 | -0.63% | 0.59% | 4.7% |
| 40 | -0.23 | 0.07 | -0.50% | 0.45% | 3.5% |
| 60 | -0.20 | 0.08 | -0.44% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | -0.01 | 0.02 | -0.00 | 0.04 | 0.04 | 0.03 | 0.14 | 0.10 | 0.07 | 0.12 | 0.13 | 0.14 | 0.08 | 0.09 | 0.11 | 0.08 | 0.16 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.22 | -1.07 | -1.20 | -1.15 | -1.50 | -1.07 | -1.20 |
| 2014 | 0.17 | -0.56 | -0.98 | 0.22 | -0.62 | -0.56 | -0.98 |
| 2015 | 0.45 | 1.57 | 1.26 | 0.65 | -0.08 | 1.57 | 1.26 |
| 2016 | -0.02 | -2.70 | -3.00 | -1.22 | -1.84 | -2.70 | -3.00 |
| 2017 | 0.13 | 1.13 | 0.79 | -1.19 | -1.86 | 1.13 | 0.79 |
| 2018 | -0.15 | 0.43 | 0.08 | -0.24 | -0.81 | 0.43 | 0.08 |
| 2019 | -0.02 | 0.17 | -0.25 | 1.31 | 0.90 | 0.17 | -0.25 |
| 2020 | 0.01 | 0.18 | -0.04 | -1.00 | -1.64 | 0.18 | -0.04 |
| 2021 | 0.10 | 1.71 | 1.39 | -0.67 | -1.40 | 1.71 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -629% of the gross P&L (19% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against 0.17%).
- Against the market: long side 0.79% a year (Sharpe 0.62), short side -0.62% (Sharpe -0.37; positive = its names lagged the market); long share 465%. Raw: long 6.52%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 246% | 0.41% | 0.39 | 0.26 |
| mid | -222% | -0.37% | -0.30 | 0.26 |
| high | 76% | 0.13% | 0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APOL@2004-01-02 |  | -0.230% | -137.4% | 850 |
| NVAX@2004-01-02 | NVAX | 0.100% | 59.6% | 917 |
| FNSR@2004-01-02 |  | 0.094% | 56.4% | 1467 |
| MXL@2010-03-24 | MXL | 0.081% | 48.4% | 1552 |
| DMN@2004-01-02 | PYX | -0.078% | -46.4% | 332 |
| GOOG@2004-08-19 | GOOG | -0.071% | -42.5% | 500 |
| INTC@2004-01-02 | INTC | -0.067% | -39.8% | 2069 |
| BAC@2004-01-02 | BAC | -0.066% | -39.5% | 2069 |
| SPAR@2004-01-02 | SHYF | 0.063% | 37.6% | 425 |
| BIIB@2004-01-02 | BIIB | 0.062% | 37.2% | 2065 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-23 | APOL@2004-01-02 | APOL | -0.05485 | 28.0% | -1.5350% | -91.7% |  |
| 2014-01-10 | FRAN@2011-07-22 | FRAN | 0.03400 | 24.4% | 0.8313% | 49.7% |  |
| 2014-01-21 | IRWD@2010-02-03 | IRWD | -0.04744 | 16.5% | -0.7832% | -46.8% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.02353 | -27.7% | -0.6526% | -39.0% |  |
| 2014-01-08 | APOL@2004-01-02 | APOL | -0.03155 | 14.2% | -0.4480% | -26.8% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.01607 | 27.9% | 0.4480% | 26.8% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01319 | 30.7% | -0.4046% | -24.2% |  |
| 2013-10-18 | GOOG@2004-08-19 | GOOG | -0.02893 | 13.8% | -0.3991% | -23.8% |  |
| 2013-11-22 | INTC@2004-01-02 | INTC | -0.06651 | -5.4% | 0.3585% | 21.4% |  |
| 2013-11-22 | BIIB@2004-01-02 | BIIB | 0.02723 | 13.1% | 0.3580% | 21.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 95% of the gross P&L (34% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -3.12% against -1.87%).
- Against the market: long side 0.14% a year (Sharpe 0.02), short side -2.08% (Sharpe -0.24; positive = its names lagged the market); long share -7%. Raw: long 5.84%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | -1.04% | -0.14 | 0.18 |
| mid | -30% | 0.56% | 0.08 | 0.17 |
| high | 74% | -1.39% | -0.27 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | 1.066% | -57.1% | 112 |
| GES@2004-01-02 | GES | 1.034% | -55.3% | 106 |
| MW@2004-01-02 | TLRD | -0.807% | 43.2% | 65 |
| LE@2014-04-07 | LE | 0.796% | -42.6% | 74 |
| JWN@2004-01-02 | JWN | -0.661% | 35.4% | 132 |
| FINL@2004-01-02 | FINL | 0.625% | -33.4% | 10 |
| GME@2004-01-02 | GME | 0.615% | -32.9% | 105 |
| CIEN@2004-01-02 | CIEN | -0.559% | 29.9% | 86 |
| WGO@2004-01-02 | WGO | -0.543% | 29.1% | 72 |
| SIG@2004-11-16 | SIG | -0.525% | 28.1% | 126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.22014 | -44.5% | 9.7959% | -52.5% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.11640 | -57.2% | 6.6540% | -35.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.04944 | 124.5% | 6.1543% | -33.0% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.16248 | 31.1% | 5.0515% | -27.1% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.14363 | -33.4% | -4.7992% | 25.7% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.11011 | -32.8% | -3.6152% | 19.4% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.10423 | -33.8% | 3.5217% | -18.9% |  |
| 2021-12-09 | CIEN@2004-01-02 | CIEN | -0.22292 | 15.6% | -3.4871% | 18.7% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.08464 | 36.4% | -3.0845% | 16.5% |  |
| 2019-03-14 | MW@2004-01-02 | TLRD | 0.12193 | -25.1% | -3.0664% | 16.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.11 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **61,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
