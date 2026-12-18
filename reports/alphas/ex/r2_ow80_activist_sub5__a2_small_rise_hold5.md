# r2_ow80_activist_sub5__a2_small_rise_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, shares up >= 20% or NEW, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 145% / 53% / 66% |
| rank IC (1 session ahead), mean | -0.0101 |
| IC information ratio, annualised | -1.78 |
| IC t-stat (Newey-West, 10 lags) | -2.60 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0260 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -2.30 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 7.7% |
| cost-model cost a year | 13.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.61 |
| residual Sharpe after momentum and reversal | 0.49 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.63 |
| rank IC x 100 | -1.01 | 0.04 |
| IC t-stat | -2.60 | 0.09 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.80 |
| Sharpe, gross, best-net half-life | 0.50 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.00 | 0.00 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.49** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.49 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.01 | -0.02 | 0.01 | -0.01 | 0.00 | -0.00 | 0.01 | 0.03 | -0.01 | -0.03 | -0.00 | -0.03 | 0.00 | 0.00 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.50 | 0.85% | 0.98% | 7.7% |
| 2 | 0.18 | 0.40 | 0.73% | 0.82% | 6.5% |
| 5 | 0.07 | 0.28 | 0.29% | 0.82% | 6.5% |
| 10 | -0.42 | -0.16 | -1.48% | 0.80% | 6.4% |
| 20 | -0.28 | -0.03 | -1.11% | 0.79% | 6.3% |
| 40 | -0.62 | -0.40 | -1.68% | 0.35% | 2.7% |
| 60 | -0.69 | -0.47 | -1.87% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.01 | -1.18 | -1.09 | -1.13 | -0.20 | -0.38 | -0.34 | 0.02 | -0.04 | -0.14 | 0.37 | -0.02 | 0.25 | -0.41 | -0.05 | -0.77 | 0.17 | -0.37 | 0.14 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | 0.02 | -0.47 | 0.02 | -0.47 | 0.02 | -0.47 |
| 2013 | -0.19 | 0.34 | -0.21 | 0.34 | -0.21 | 0.34 | -0.21 |
| 2014 | -0.76 | -1.58 | -1.92 | -1.58 | -1.92 | -1.58 | -1.92 |
| 2015 | 0.64 | 1.96 | 1.50 | 1.96 | 1.50 | 1.96 | 1.50 |
| 2016 | -3.67 | 1.86 | 1.20 | 1.86 | 1.20 | 1.86 | 1.20 |
| 2017 | -0.18 | 1.11 | 1.01 | 1.11 | 1.01 | 1.11 | 1.01 |
| 2018 | -1.45 | 1.16 | 0.57 | 1.16 | 0.57 | 1.16 | 0.57 |
| 2019 | -0.62 | 1.48 | 1.06 | 1.48 | 1.06 | 1.48 | 1.06 |
| 2020 | -2.06 | -0.05 | -0.36 | -0.05 | -0.36 | -0.05 | -0.36 |
| 2021 | 0.20 | 1.02 | 0.58 | 1.02 | 0.58 | 1.02 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 145% of the gross P&L (53% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.60% against 1.86%).
- Against the market: long side 2.23% a year (Sharpe 0.58), short side -0.36% (Sharpe -0.40; positive = its names lagged the market); long share 120%. Raw: long 3.32%, short -1.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.36% | 0.22 | 0.06 |
| mid | 94% | 1.75% | 0.50 | 0.05 |
| high | -13% | -0.24% | -0.51 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 1.061% | 57.0% | 334 |
| SSP@2004-01-02 | SSP | 0.205% | 11.0% | 265 |
| DBRN@2004-01-02 | ASNA | -0.186% | -10.0% | 171 |
| CYBX@2004-01-02 | LIVN | 0.185% | 9.9% | 334 |
| LXU@2004-01-02 | LXU | -0.174% | -9.3% | 224 |
| LAUR@2017-02-01 | LAUR | -0.156% | -8.4% | 92 |
| RUBI@2014-04-02 | MGNI | 0.156% | 8.4% | 129 |
| GTT@2013-06-17 | GTT | 0.147% | 7.9% | 105 |
| OEH@2004-01-02 | BEL | -0.146% | -7.8% | 257 |
| ZBRA@2004-01-02 | ZBRA | 0.130% | 7.0% | 334 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.22568 | 42.6% | 9.6242% | 51.7% |  |
| 2014-11-17 | DBRN@2004-01-02 | ASNA | 0.35230 | -8.1% | -2.8522% | -15.3% |  |
| 2020-06-17 | HI@2008-04-01 | HI | 0.38919 | -4.6% | -1.7780% | -9.6% |  |
| 2014-05-14 | LXU@2004-01-02 | LXU | 0.31814 | -4.6% | -1.4774% | -7.9% |  |
| 2018-11-15 | GTT@2013-06-17 | GTT | 0.16900 | 8.3% | 1.3997% | 7.5% |  |
| 2020-06-16 | HI@2008-04-01 | HI | 0.40954 | 3.2% | 1.3181% | 7.1% |  |
| 2017-02-24 | ZBRA@2004-01-02 | ZBRA | 0.36628 | 3.4% | 1.2386% | 6.7% |  |
| 2016-11-14 | SSP@2004-01-02 | SSP | 0.34709 | 3.2% | 1.1087% | 6.0% |  |
| 2012-11-19 | LRN@2007-12-13 | LRN | 0.04970 | -18.8% | -0.9333% | -5.0% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.03435 | 27.0% | 0.9275% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -1.08 | -1.51 |

## Trials

Trials in this window, every evaluation counted: **72,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
