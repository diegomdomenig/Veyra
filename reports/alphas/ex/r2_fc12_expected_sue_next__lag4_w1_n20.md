# r2_fc12_expected_sue_next__lag4_w1_n20

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names (count rule 20 names), w = 1.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 25% / 2% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0074 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -4.88 |
| annual return, net of 5 bps | 1.37% |
| daily turnover | 51.3% |
| cost-model cost a year | 65.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 7.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.81 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.35 |
| residual Sharpe after momentum and reversal | 0.80 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.80 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.44 | 1.98 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.14 |
| Sharpe, gross, best-net half-life | 0.81 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.32 |
| best-net half-life | 0 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.80** | 0.08 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.81 | 0.80 | 0.08 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | 0.01 | 0.02 | -0.01 | -0.01 | 0.04 | -0.00 | 0.01 | 0.03 | 0.01 | -0.02 | -0.03 | -0.02 | -0.03 | 0.01 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.81 | 1.37% | 6.46% | 51.3% |
| 2 | 0.07 | 0.60 | 0.44% | 2.97% | 23.6% |
| 5 | -0.24 | 0.45 | -0.80% | 2.08% | 16.5% |
| 10 | -0.29 | 0.36 | -0.86% | 1.71% | 13.5% |
| 20 | -0.65 | -0.19 | -1.29% | 0.66% | 5.2% |
| 40 | -0.79 | -0.38 | -1.39% | 0.47% | 3.7% |
| 60 | -0.80 | -0.41 | -1.37% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.10 | 0.11 | 0.05 | -0.01 | -0.00 | -0.03 | 0.01 | -0.09 | -0.04 | 0.02 | 0.05 | 0.10 | 0.07 | -0.01 | -0.08 | -0.09 | -0.10 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.09 | -0.67 | 0.09 | -0.67 | 0.09 | -0.67 |
| 2013 | 0.10 | 0.06 | -0.66 | 0.06 | -0.66 | 0.06 | -0.66 |
| 2014 | 0.09 | -0.15 | -1.00 | -0.15 | -1.00 | -0.15 | -1.00 |
| 2015 | 0.12 | 2.07 | 1.36 | 2.07 | 1.36 | 2.07 | 1.36 |
| 2016 | 0.24 | 2.00 | 1.38 | 2.00 | 1.38 | 2.00 | 1.38 |
| 2017 | 0.48 | 1.05 | 0.36 | 1.05 | 0.36 | 1.05 | 0.36 |
| 2018 | -0.32 | 1.15 | 0.33 | 1.15 | 0.33 | 1.15 | 0.33 |
| 2019 | 0.26 | 1.26 | 0.77 | 1.26 | 0.77 | 1.26 | 0.77 |
| 2020 | -0.12 | 0.79 | 0.16 | 0.79 | 0.16 | 0.79 | 0.16 |
| 2021 | 0.05 | -0.95 | -1.68 | -0.95 | -1.68 | -0.95 | -1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 41% of the gross P&L (25% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 7.96% against 7.94%).
- Against the market: long side 0.48% a year (Sharpe 0.07), short side 7.45% (Sharpe 0.95; positive = its names lagged the market); long share 6%. Raw: long 6.13%, short 1.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 2.40% | 0.42 | 0.13 |
| mid | 37% | 2.96% | 0.50 | 0.14 |
| high | 33% | 2.59% | 0.48 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTAP@2004-01-02 | NTAP | 0.652% | 8.2% | 59 |
| SCVL@2004-01-02 | SCVL | -0.643% | -8.1% | 12 |
| GCO@2004-01-02 | GCO | 0.535% | 6.7% | 44 |
| CIEN@2004-01-02 | CIEN | 0.521% | 6.6% | 27 |
| CRM@2004-06-23 | CRM | 0.496% | 6.2% | 67 |
| AVII@2004-01-02 | SRPT | -0.495% | -6.2% | 74 |
| ASPS@2009-08-10 | ASPS | -0.486% | -6.1% | 103 |
| GIII@2004-01-02 | GIII | -0.439% | -5.5% | 11 |
| SWB@2004-01-02 | AOBC | 0.411% | 5.2% | 5 |
| ACTY@2004-02-05 | ALTO | -0.411% | -5.2% | 33 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-01 | GCO@2004-01-02 | GCO | -0.16753 | -32.8% | 5.5007% | 6.9% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.17569 | 26.8% | 4.7057% | 5.9% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.14799 | 29.8% | 4.4164% | 5.6% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | -0.13325 | -30.6% | 4.0791% | 5.1% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.09735 | -40.8% | 3.9714% | 5.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.05190 | -64.0% | -3.3219% | -4.2% |  |
| 2019-08-29 | SCVL@2004-01-02 | SCVL | -0.17195 | 18.9% | -3.2452% | -4.1% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.08626 | 35.2% | 3.0327% | 3.8% |  |
| 2016-08-17 | CREE@2004-01-02 | CREE | 0.20029 | -14.9% | -2.9882% | -3.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.06861 | 43.1% | -2.9547% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.01 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **63,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
