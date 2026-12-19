# r2_al23_rec_event_surge__m3

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 3 months (63 sessions).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.56 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.55 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 19% / 38% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0052 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.44 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.38 | 0.25 |
| residual Sharpe after momentum and reversal | 0.56 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.35 |
| rank IC x 100 | 0.47 | 0.29 |
| IC t-stat | 2.49 | 1.50 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.83 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.58 | **0.56** | -0.04 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.40 | -0.05 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.03 | -0.05 | 0.03 | 0.01 | -0.06 | -0.06 | 0.01 | -0.05 | -0.00 | -0.03 | -0.04 | -0.05 | -0.03 | 0.02 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.38 | 0.40% | 0.60% | 4.8% |
| 2 | 0.24 | 0.49 | 0.78% | 0.57% | 4.5% |
| 5 | 0.30 | 0.53 | 0.97% | 0.53% | 4.2% |
| 10 | 0.33 | 0.55 | 1.07% | 0.48% | 3.8% |
| 20 | 0.38 | 0.58 | 1.21% | 0.42% | 3.3% |
| 40 | 0.36 | 0.55 | 1.12% | 0.37% | 2.9% |
| 60 | 0.31 | 0.49 | 0.94% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.52 | 0.51 | 0.47 | 0.43 | 0.41 | 0.41 | 0.44 | 0.44 | 0.45 | 0.46 | 0.48 | 0.38 | 0.38 | 0.37 | 0.33 | 0.31 | 0.31 | 0.28 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.48 | -0.12 | -0.31 | -0.15 | -0.36 | -0.12 | -0.31 |
| 2013 | 0.58 | 1.40 | 1.12 | 1.22 | 0.84 | 1.40 | 1.12 |
| 2014 | 0.47 | 0.34 | 0.10 | -0.02 | -0.31 | 0.34 | 0.10 |
| 2015 | 1.04 | 2.19 | 1.97 | 1.64 | 1.33 | 2.19 | 1.97 |
| 2016 | 1.01 | -0.05 | -0.25 | -0.42 | -0.67 | -0.05 | -0.25 |
| 2017 | -0.30 | -0.63 | -0.85 | -0.65 | -0.94 | -0.63 | -0.85 |
| 2018 | 0.95 | 0.37 | 0.15 | 0.04 | -0.22 | 0.37 | 0.15 |
| 2019 | -0.52 | 0.97 | 0.80 | 1.22 | 1.00 | 0.97 | 0.80 |
| 2020 | 0.89 | 1.02 | 0.84 | 1.12 | 0.90 | 1.02 | 0.84 |
| 2021 | -0.14 | 0.01 | -0.19 | -0.54 | -0.81 | 0.01 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.58

- Top 1% of name-days: 80% of the gross P&L (19% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.70% against 1.86%).
- Against the market: long side 1.13% a year (Sharpe 0.26), short side 0.73% (Sharpe 0.15; positive = its names lagged the market); long share 61%. Raw: long 8.29%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.94% | 0.53 | 0.18 |
| mid | 32% | 0.60% | 0.34 | 0.20 |
| high | 17% | 0.32% | 0.14 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.455% | 24.4% | 1302 |
| MYL@2004-01-02 |  | 0.400% | 21.5% | 2055 |
| VRX@2004-01-02 | BHC | 0.319% | 17.2% | 2328 |
| BAX@2004-01-02 | BAX | 0.250% | 13.4% | 2328 |
| HOLX@2004-01-02 | HOLX | -0.190% | -10.2% | 2328 |
| ABBVw@2012-12-10 | ABBV | -0.172% | -9.2% | 2035 |
| STE@2004-01-02 | STE | -0.172% | -9.2% | 2328 |
| ZMH@2004-01-02 | ZBH | -0.170% | -9.1% | 2328 |
| IVC@2004-01-02 | IVC | -0.169% | -9.1% | 1572 |
| ISRG@2004-01-02 | ISRG | 0.154% | 8.3% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02625 | -60.0% | 1.5748% | 8.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02370 | -51.5% | 1.2196% | 6.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02088 | -54.0% | 1.1274% | 6.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02525 | -44.4% | 1.1220% | 6.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02116 | 46.8% | -0.9900% | -5.3% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02473 | 32.9% | -0.8125% | -4.4% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01756 | 44.0% | -0.7723% | -4.2% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01330 | 55.3% | -0.7350% | -4.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02142 | -33.3% | 0.7124% | 3.8% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01998 | -35.5% | 0.7093% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 80% of the gross P&L (19% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.08% against 1.24%).
- Against the market: long side 1.20% a year (Sharpe 0.26), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 8.37%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.89% | 0.52 | 0.18 |
| mid | 38% | 0.47% | 0.26 | 0.19 |
| high | -10% | -0.13% | -0.05 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.472% | 38.1% | 1302 |
| HOLX@2004-01-02 | HOLX | -0.242% | -19.6% | 2328 |
| BAX@2004-01-02 | BAX | 0.206% | 16.6% | 2328 |
| BDX@2004-01-02 | BDX | -0.200% | -16.1% | 2328 |
| VOLC@2006-06-15 |  | -0.167% | -13.5% | 605 |
| CNMD@2004-01-02 | CNMD | -0.165% | -13.4% | 2328 |
| MMSI@2004-01-02 | MMSI | -0.163% | -13.2% | 2328 |
| GE@2004-01-02 | GE | 0.161% | 13.0% | 2328 |
| NUVA@2004-05-13 | NUVA | 0.156% | 12.6% | 2328 |
| KR@2004-01-02 | KR | -0.146% | -11.8% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02291 | -54.0% | 1.2375% | 10.0% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02036 | -60.0% | 1.2214% | 9.9% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01987 | -58.7% | 1.1667% | 9.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01940 | -51.5% | 0.9985% | 8.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02097 | -44.4% | 0.9317% | 7.5% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.02354 | -38.4% | -0.9040% | -7.3% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01621 | 52.6% | -0.8527% | -6.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01718 | 46.8% | -0.8040% | -6.5% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01396 | 55.3% | -0.7716% | -6.2% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.02074 | -35.2% | 0.7291% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.69 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **77,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
