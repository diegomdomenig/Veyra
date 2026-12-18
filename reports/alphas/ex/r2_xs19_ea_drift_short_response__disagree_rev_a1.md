# r2_xs19_ea_drift_short_response__disagree_rev_a1

As __disagree_rev with AS = trade date a only, entry at a+1.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 18% / 19% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.73% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.53% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.66 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.59 |
| residual Sharpe after momentum and reversal | 0.63 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.68 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 3.01 | 3.37 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.82 |
| Sharpe, gross, best-net half-life | 0.77 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.63** | 0.44 | 0.04 | 0.43 |
| unsmoothed (h0) | 0.46 | 0.25 | 0.42 | 0.09 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.27 | 0.05 | -0.07 | 0.13 | 0.60 | -0.07 | 0.53 | 0.01 | -0.43 | -0.41 | -0.32 | -0.34 | 0.54 | 0.68 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.46 | -1.50% | 3.14% | 24.9% |
| 2 | 0.04 | 0.59 | 0.14% | 1.93% | 15.3% |
| 5 | 0.16 | 0.58 | 0.59% | 1.25% | 9.9% |
| 10 | 0.34 | 0.67 | 1.11% | 0.81% | 6.5% |
| 20 | 0.45 | 0.70 | 1.40% | 0.56% | 4.5% |
| 40 | 0.53 | 0.74 | 1.62% | 0.42% | 3.3% |
| 60 | 0.56 | 0.77 | 1.73% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.20 | 0.21 | 0.24 | 0.27 | 0.26 | 0.22 | 0.20 | 0.20 | 0.19 | 0.18 | 0.17 | 0.15 | 0.14 | 0.10 | 0.12 | 0.11 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.06 | 0.76 | 0.27 | -0.75 | 1.06 | 0.76 |
| 2013 | -0.05 | -0.81 | -1.18 | -1.00 | -2.24 | -0.81 | -1.18 |
| 2014 | -0.04 | 1.40 | 1.09 | 0.19 | -1.00 | 1.40 | 1.09 |
| 2015 | 0.30 | 1.51 | 1.27 | 0.60 | -0.27 | 1.51 | 1.27 |
| 2016 | 0.03 | -1.42 | -1.64 | -1.74 | -2.56 | -1.42 | -1.64 |
| 2017 | 0.60 | 2.61 | 2.37 | 2.86 | 1.86 | 2.61 | 2.37 |
| 2018 | 0.19 | 1.80 | 1.57 | 0.70 | -0.35 | 1.80 | 1.57 |
| 2019 | 0.10 | 0.17 | -0.07 | -0.57 | -1.48 | 0.17 | -0.07 |
| 2020 | 0.26 | 1.66 | 1.53 | 1.98 | 1.46 | 1.66 | 1.53 |
| 2021 | 0.32 | -0.14 | -0.29 | 0.23 | -0.38 | -0.14 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 23% of the gross P&L (18% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.56% against 2.35%).
- Against the market: long side 2.53% a year (Sharpe 0.91), short side -0.19% (Sharpe -0.15; positive = its names lagged the market); long share 108%. Raw: long 10.40%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.30% | 0.25 | 0.28 |
| mid | 65% | 1.54% | 0.94 | 0.34 |
| high | 22% | 0.52% | 0.32 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.251% | -10.7% | 2258 |
| HUBS@2014-10-09 | HUBS | 0.093% | 4.0% | 1548 |
| PANW@2012-07-20 | PANW | 0.088% | 3.7% | 1978 |
| FTNT@2009-11-18 | FTNT | 0.087% | 3.7% | 2373 |
| YELP@2012-03-02 | YELP | 0.078% | 3.3% | 2182 |
| RNG@2013-09-27 | RNG | 0.077% | 3.3% | 1550 |
| W@2014-10-02 | W | 0.073% | 3.1% | 1545 |
| EXPI@2018-05-21 | EXPI | 0.068% | 2.9% | 287 |
| FIVN@2014-04-04 | FIVN | 0.065% | 2.8% | 1173 |
| DXCM@2005-04-14 | DXCM | 0.065% | 2.8% | 2431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00556 | 134.8% | -0.7497% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00561 | 92.7% | -0.5202% | -2.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00549 | 85.3% | 0.4680% | 2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00475 | 98.0% | 0.4651% | 2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00409 | 103.9% | -0.4252% | -1.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00548 | 67.9% | -0.3720% | -1.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00538 | -60.0% | 0.3227% | 1.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00459 | -69.4% | -0.3181% | -1.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00540 | 57.4% | -0.3097% | -1.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00566 | 51.1% | -0.2891% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 41% of the gross P&L (22% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.98% against 1.90%).
- Against the market: long side 1.74% a year (Sharpe 0.45), short side 0.16% (Sharpe 0.05; positive = its names lagged the market); long share 92%. Raw: long 9.62%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.71% | 0.34 | 0.27 |
| mid | 76% | 1.45% | 0.56 | 0.32 |
| high | -14% | -0.26% | -0.10 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.473% | -25.0% | 328 |
| BBBY@2004-01-02 | BBBY | -0.224% | -11.8% | 295 |
| PRGS@2004-01-02 | PRGS | -0.214% | -11.3% | 630 |
| JBL@2004-01-02 | JBL | 0.171% | 9.0% | 667 |
| MU@2004-01-02 | MU | 0.170% | 9.0% | 630 |
| ADBE@2004-01-02 | ADBE | 0.168% | 8.9% | 789 |
| DOMO@2018-06-29 | DOMO | 0.162% | 8.6% | 210 |
| CMTL@2004-01-02 | CMTL | -0.160% | -8.4% | 480 |
| AA@2016-11-01 | AA | 0.160% | 8.4% | 238 |
| RAD@2004-01-02 | RAD | -0.151% | -8.0% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | -0.02371 | 57.4% | -1.3606% | -7.2% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.04241 | 31.5% | 1.3338% | 7.0% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02540 | 51.1% | -1.2977% | -6.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01225 | 98.0% | 1.2004% | 6.3% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.07573 | -13.8% | 1.0435% | 5.5% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03630 | 24.8% | -0.9007% | -4.8% |  |
| 2018-10-12 | SGH@2017-05-24 | SGH | 0.10376 | 8.2% | 0.8472% | 4.5% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.03844 | 21.6% | -0.8294% | -4.4% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01818 | 43.4% | -0.7898% | -4.2% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.02742 | 27.1% | -0.7432% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.27 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **35,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
