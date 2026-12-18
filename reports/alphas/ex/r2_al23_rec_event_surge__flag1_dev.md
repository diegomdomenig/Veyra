# r2_al23_rec_event_surge__flag1_dev

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; device recall events only, class-weighted, trailing 6 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.98 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 25% / 41% |
| rank IC (1 session ahead), mean | 0.0116 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 5.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0116 / 5.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.86 |
| Sharpe, net, traded one session later | 0.85 |
| Sharpe, net of the cost model ($100M) | 0.64 |
| annual return, net of 5 bps | 3.59% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.61% / 1.58% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.92 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.97 | 0.88 |
| residual Sharpe after momentum and reversal | 1.02 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.78 |
| rank IC x 100 | 1.16 | 0.34 |
| IC t-stat | 5.27 | 1.38 |
| P&L t-stat, gross, unsmoothed | 3.05 | 2.76 |
| Sharpe, gross, best-net half-life | 1.02 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 0.81 |
| best-net half-life | 5 | 2 |
| style R² | 0.03 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.02 | **1.02** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.97 | 0.98 | 0.03 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | 0.01 | 0.03 | -0.02 | -0.07 | 0.07 | 0.02 | 0.03 | -0.05 | -0.00 | -0.06 | 0.01 | -0.05 | -0.04 | 0.03 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.80 | 0.97 | 3.29% | 0.49% | 3.9% |
| 2 | 0.86 | 1.02 | 3.55% | 0.43% | 3.4% |
| 5 | 0.86 | 1.02 | 3.59% | 0.40% | 3.2% |
| 10 | 0.80 | 0.94 | 3.33% | 0.38% | 3.0% |
| 20 | 0.68 | 0.82 | 2.73% | 0.35% | 2.8% |
| 40 | 0.45 | 0.60 | 1.70% | 0.32% | 2.5% |
| 60 | 0.32 | 0.47 | 1.14% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.16 | 1.14 | 1.15 | 1.16 | 1.17 | 1.16 | 1.15 | 1.15 | 1.15 | 1.17 | 1.14 | 1.15 | 1.12 | 1.14 | 1.09 | 1.11 | 1.13 | 1.11 | 1.10 | 1.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.88 | 1.07 | 0.84 | 1.07 | 0.83 | 0.91 | 0.68 |
| 2014 | 1.15 | 2.31 | 2.09 | 2.14 | 1.89 | 2.34 | 2.12 |
| 2015 | 0.75 | 0.75 | 0.59 | 0.74 | 0.57 | 0.69 | 0.53 |
| 2016 | 1.16 | 1.17 | 1.02 | 0.82 | 0.66 | 1.24 | 1.10 |
| 2017 | 1.29 | 0.02 | -0.14 | 0.06 | -0.11 | 0.01 | -0.15 |
| 2018 | 1.05 | 0.56 | 0.36 | 0.42 | 0.20 | 0.67 | 0.48 |
| 2019 | 1.10 | 1.07 | 0.92 | 0.85 | 0.69 | 1.22 | 1.09 |
| 2020 | 1.68 | 1.80 | 1.63 | 2.04 | 1.86 | 1.54 | 1.39 |
| 2021 | 1.35 | 1.37 | 1.22 | 1.53 | 1.37 | 1.33 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.02

- Top 1% of name-days: 10% of the gross P&L (25% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.82% against 4.21%).
- Against the market: long side 2.50% a year (Sharpe 0.56), short side 1.68% (Sharpe 0.30; positive = its names lagged the market); long share 60%. Raw: long 9.40%, short -5.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.03% | 0.40 | 0.22 |
| mid | 31% | 1.32% | 0.54 | 0.22 |
| high | 44% | 1.86% | 0.65 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.636% | 15.1% | 1616 |
| MNK@2013-07-01 | MNK | 0.562% | 13.4% | 1302 |
| ABT@2004-01-02 | ABT | -0.353% | -8.4% | 2266 |
| VRX@2004-01-02 | BHC | 0.318% | 7.6% | 2266 |
| HTWR@2009-02-25 |  | 0.301% | 7.2% | 820 |
| COO@2004-01-02 | COO | 0.278% | 6.6% | 2266 |
| EW@2004-01-02 | EW | -0.221% | -5.3% | 2266 |
| HAE@2004-01-02 | HAE | 0.219% | 5.2% | 2266 |
| SPNC@2004-01-02 |  | -0.204% | -4.8% | 842 |
| VRAY@2016-03-31 | VRAY | 0.201% | 4.8% | 273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.05091 | -51.5% | 2.6202% | 6.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04006 | -54.0% | 2.1635% | 5.1% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03368 | -60.0% | 2.0206% | 4.8% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05229 | -35.5% | 1.8565% | 4.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.03283 | -44.4% | 1.4587% | 3.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.03972 | -36.7% | 1.4577% | 3.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03926 | -33.3% | 1.3057% | 3.1% |  |
| 2017-07-17 | QDEL@2004-01-02 | QDEL | -0.04789 | 25.3% | -1.2140% | -2.9% |  |
| 2016-02-29 | VRX@2004-01-02 | VRX | -0.06138 | -18.4% | 1.1302% | 2.7% |  |
| 2018-01-30 | MNK@2013-07-01 | MNK | -0.11853 | -9.5% | 1.1269% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: -1% of the gross P&L (25% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.63% against 4.01%).
- Against the market: long side 2.43% a year (Sharpe 0.55), short side 1.55% (Sharpe 0.27; positive = its names lagged the market); long share 61%. Raw: long 9.33%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.00% | 0.39 | 0.22 |
| mid | 31% | 1.23% | 0.50 | 0.22 |
| high | 44% | 1.78% | 0.62 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.639% | 15.9% | 1616 |
| MNK@2013-07-01 | MNK | 0.535% | 13.3% | 1302 |
| ABT@2004-01-02 | ABT | -0.377% | -9.4% | 2266 |
| VRX@2004-01-02 | BHC | 0.294% | 7.3% | 2266 |
| COO@2004-01-02 | COO | 0.270% | 6.7% | 2266 |
| HTWR@2009-02-25 |  | 0.252% | 6.3% | 820 |
| HAE@2004-01-02 | HAE | 0.242% | 6.0% | 2266 |
| SPNC@2004-01-02 |  | -0.219% | -5.5% | 842 |
| EW@2004-01-02 | EW | -0.212% | -5.3% | 2266 |
| BSX@2004-01-02 | BSX | -0.207% | -5.2% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.05020 | -51.5% | 2.5834% | 6.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03750 | -54.0% | 2.0253% | 5.1% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03372 | -60.0% | 2.0232% | 5.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05603 | -35.5% | 1.9894% | 5.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.03289 | -44.4% | 1.4612% | 3.6% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.03952 | -36.7% | 1.4505% | 3.6% |  |
| 2017-07-17 | QDEL@2004-01-02 | QDEL | -0.04780 | 25.3% | -1.2117% | -3.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03523 | -33.3% | 1.1718% | 2.9% |  |
| 2016-02-29 | VRX@2004-01-02 | VRX | -0.06144 | -18.4% | 1.1312% | 2.8% |  |
| 2018-01-30 | MNK@2013-07-01 | MNK | -0.11863 | -9.5% | 1.1279% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.91 | 1.27 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **26,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
