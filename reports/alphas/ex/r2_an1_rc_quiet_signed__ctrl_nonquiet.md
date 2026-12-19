# r2_an1_rc_quiet_signed__ctrl_nonquiet

Contrast: every rating change that is not QUIET (NEWS, ERN or MOVE).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 20% / 22% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.19 |
| residual Sharpe after momentum and reversal | 0.75 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.62 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.88 | 1.69 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.61 |
| Sharpe, gross, best-net half-life | 0.85 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.75** | 0.17 | 0.00 | 0.15 |
| unsmoothed (h0) | 0.41 | 0.47 | 0.12 | -0.14 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.03 | 0.06 | 0.12 | -0.02 | -0.11 | 0.38 | -0.04 | 0.12 | 0.01 | -0.18 | -0.10 | -0.16 | -0.12 | 0.09 | 0.22 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.41 | -1.99% | 3.39% | 26.9% |
| 2 | -0.41 | 0.26 | -1.44% | 2.09% | 16.6% |
| 5 | -0.32 | 0.25 | -0.98% | 1.49% | 11.8% |
| 10 | -0.11 | 0.39 | -0.29% | 1.06% | 8.4% |
| 20 | 0.16 | 0.60 | 0.35% | 0.74% | 5.8% |
| 40 | 0.40 | 0.79 | 0.80% | 0.53% | 4.2% |
| 60 | 0.48 | 0.85 | 0.94% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.05 | 0.05 | 0.07 | 0.09 | 0.08 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 | 0.05 | 0.08 | 0.08 | 0.11 | 0.10 | 0.12 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.26 | 0.87 | 1.20 | 0.20 | 1.26 | 0.87 |
| 2013 | 0.27 | 1.26 | 0.78 | 1.93 | 0.75 | 1.26 | 0.78 |
| 2014 | 0.00 | 2.08 | 1.64 | 0.68 | -0.50 | 2.08 | 1.64 |
| 2015 | 0.16 | 1.58 | 1.12 | 1.56 | 0.59 | 1.58 | 1.12 |
| 2016 | -0.00 | -0.62 | -1.01 | -0.25 | -1.20 | -0.62 | -1.01 |
| 2017 | -0.04 | 0.56 | 0.16 | -0.33 | -1.49 | 0.56 | 0.16 |
| 2018 | -0.07 | 1.07 | 0.65 | -1.08 | -2.04 | 1.07 | 0.65 |
| 2019 | -0.09 | 0.64 | 0.30 | -0.32 | -1.16 | 0.64 | 0.30 |
| 2020 | -0.07 | -0.59 | -0.89 | 0.41 | -0.24 | -0.59 | -0.89 |
| 2021 | 0.14 | 2.04 | 1.77 | 0.67 | 0.00 | 2.04 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: 24% of the gross P&L (20% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.69% against 1.65%).
- Against the market: long side 1.41% a year (Sharpe 0.90), short side 0.20% (Sharpe 0.12; positive = its names lagged the market); long share 88%. Raw: long 9.28%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.21% | 0.25 | 0.18 |
| mid | 61% | 1.01% | 0.96 | 0.31 |
| high | 26% | 0.43% | 0.31 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.130% | 7.8% | 2162 |
| NVAX@2004-01-02 | NVAX | 0.114% | 6.9% | 463 |
| IPOC@2020-06-12 | CLOV | -0.079% | -4.8% | 128 |
| AMD@2004-01-02 | AMD | 0.077% | 4.7% | 1458 |
| TLRY@2018-07-19 | TLRY | 0.076% | 4.6% | 447 |
| PACB@2010-10-27 | PACB | -0.075% | -4.6% | 564 |
| ZM@2019-04-18 | ZM | -0.068% | -4.1% | 442 |
| SPWRA@2008-09-30 | SPWR | 0.064% | 3.9% | 2331 |
| FSLR@2006-11-17 | FSLR | 0.062% | 3.8% | 2517 |
| XEC@2004-01-02 |  | 0.062% | 3.8% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.02951 | 19.7% | -0.5828% | -3.5% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.01593 | 29.6% | 0.4715% | 2.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00541 | 85.8% | -0.4643% | -2.8% |  |
| 2021-06-08 | DPHC@2019-04-17 | RIDE | -0.02538 | -16.3% | 0.4129% | 2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00397 | 103.9% | 0.4125% | 2.5% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.01778 | -21.3% | -0.3796% | -2.3% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | -0.01850 | -18.8% | 0.3486% | 2.1% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01379 | 25.0% | 0.3448% | 2.1% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00823 | 36.7% | 0.3024% | 1.8% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.01434 | -20.0% | 0.2867% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 105% of the gross P&L (14% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.87% against 1.65%).
- Against the market: long side 1.48% a year (Sharpe 0.46), short side 0.16% (Sharpe 0.05; positive = its names lagged the market); long share 90%. Raw: long 9.36%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.22% | 0.12 | 0.14 |
| mid | 17% | 0.28% | 0.12 | 0.28 |
| high | 70% | 1.15% | 0.38 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.353% | 21.4% | 854 |
| TLRY@2018-07-19 | TLRY | 0.228% | 13.8% | 140 |
| NVAX@2004-01-02 | NVAX | 0.199% | 12.0% | 95 |
| RIG@2004-01-02 | RIG | 0.166% | 10.0% | 619 |
| PLAY@2014-10-10 | PLAY | -0.164% | -9.9% | 147 |
| PCG@2004-01-02 | PCG | -0.164% | -9.9% | 484 |
| GME@2004-01-02 | GME | -0.159% | -9.6% | 274 |
| VRX@2004-01-02 | BHC | 0.136% | 8.3% | 493 |
| FOLD@2007-05-31 | FOLD | 0.136% | 8.2% | 76 |
| PLUG@2004-01-02 | PLUG | 0.130% | 7.9% | 157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-07 | NVAX@2004-01-02 | NVAX | 0.06630 | 31.6% | 2.0966% | 12.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02308 | 74.6% | -1.7219% | -10.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01424 | 87.0% | -1.2389% | -7.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.01117 | 83.4% | -0.9317% | -5.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01740 | -51.5% | 0.8952% | 5.4% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01628 | 52.7% | -0.8579% | -5.2% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.02507 | 33.2% | 0.8314% | 5.0% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01540 | -53.5% | 0.8243% | 5.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02018 | -40.7% | 0.8207% | 5.0% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | -0.02939 | -26.8% | 0.7874% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.07 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **87,789**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
