# r2_al23_rec_event_surge__neg_m3

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 3 months; surges only, x = min(-SURGE, 0).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.63 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.78 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 16% / 27% |
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0108 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.67% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.48 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.52 | 0.37 |
| residual Sharpe after momentum and reversal | 0.63 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.34 |
| rank IC x 100 | 1.08 | 0.20 |
| IC t-stat | 4.75 | 1.37 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.23 |
| Sharpe, gross, best-net half-life | 0.73 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.36 |
| best-net half-life | 40 | 20 |
| style R² | 0.05 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.63** | 0.10 | 0.05 | 0.03 |
| unsmoothed (h0) | 0.52 | 0.49 | 0.08 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | 0.06 | 0.01 | -0.00 | -0.03 | 0.15 | -0.06 | 0.14 | 0.00 | -0.10 | -0.11 | -0.05 | -0.12 | 0.06 | 0.05 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.52 | 0.94% | 0.52% | 4.2% |
| 2 | 0.39 | 0.61 | 1.26% | 0.48% | 3.8% |
| 5 | 0.44 | 0.65 | 1.41% | 0.44% | 3.5% |
| 10 | 0.47 | 0.67 | 1.50% | 0.41% | 3.2% |
| 20 | 0.52 | 0.71 | 1.65% | 0.37% | 2.9% |
| 40 | 0.54 | 0.73 | 1.67% | 0.33% | 2.7% |
| 60 | 0.51 | 0.69 | 1.53% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 1.09 | 1.08 | 1.07 | 1.07 | 1.05 | 1.04 | 1.04 | 1.04 | 1.04 | 1.03 | 1.02 | 0.98 | 0.95 | 0.90 | 0.90 | 0.90 | 0.86 | 0.85 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.51 | -1.12 | -1.26 | -1.05 | -1.21 | -1.12 | -1.26 |
| 2013 | 0.94 | 0.50 | 0.27 | 1.24 | 0.94 | 0.50 | 0.27 |
| 2014 | 1.40 | 0.85 | 0.60 | -0.11 | -0.40 | 0.85 | 0.60 |
| 2015 | 0.89 | 1.49 | 1.30 | 1.50 | 1.23 | 1.49 | 1.30 |
| 2016 | 1.20 | 0.78 | 0.59 | -0.24 | -0.47 | 0.78 | 0.59 |
| 2017 | 0.46 | -1.07 | -1.26 | -0.91 | -1.15 | -1.07 | -1.26 |
| 2018 | 1.31 | 1.16 | 0.95 | 0.51 | 0.25 | 1.16 | 0.95 |
| 2019 | 1.01 | 1.28 | 1.13 | 1.69 | 1.49 | 1.28 | 1.13 |
| 2020 | 1.02 | 1.88 | 1.69 | 1.62 | 1.39 | 1.88 | 1.69 |
| 2021 | 1.40 | 0.31 | 0.14 | -0.05 | -0.29 | 0.31 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: 23% of the gross P&L (16% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.30% against 2.23%).
- Against the market: long side 1.52% a year (Sharpe 0.36), short side 0.72% (Sharpe 0.15; positive = its names lagged the market); long share 68%. Raw: long 8.68%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.22% | 0.13 | 0.19 |
| mid | 62% | 1.39% | 0.72 | 0.22 |
| high | 28% | 0.62% | 0.31 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.362% | 16.2% | 1302 |
| AKN@2004-11-24 | AKRX | 0.235% | 10.5% | 1572 |
| MYL@2004-01-02 |  | 0.221% | 9.9% | 2055 |
| ABT@2004-01-02 | ABT | -0.213% | -9.5% | 2328 |
| ABMD@2004-01-02 | ABMD | 0.184% | 8.2% | 2328 |
| HSP@2004-05-03 |  | -0.178% | -8.0% | 754 |
| IVC@2004-01-02 | IVC | -0.178% | -8.0% | 1572 |
| ALGN@2004-01-02 | ALGN | 0.173% | 7.7% | 2095 |
| VRX@2004-01-02 | BHC | 0.173% | 7.7% | 2328 |
| WPI@2004-01-02 |  | -0.166% | -7.4% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02324 | -60.0% | 1.3943% | 6.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02543 | -51.5% | 1.3089% | 5.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00537 | 199.7% | -1.0730% | -4.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02286 | 46.8% | -1.0695% | -4.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02298 | -44.4% | 1.0209% | 4.6% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02802 | 32.9% | -0.9207% | -4.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01612 | -54.0% | 0.8706% | 3.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02398 | -33.3% | 0.7976% | 3.6% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01914 | 40.8% | -0.7811% | -3.5% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.02744 | -23.8% | 0.6534% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -15% of the gross P&L (18% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.66% against 1.69%).
- Against the market: long side 1.51% a year (Sharpe 0.34), short side 0.20% (Sharpe 0.04; positive = its names lagged the market); long share 88%. Raw: long 8.65%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.30% | 0.17 | 0.18 |
| mid | 79% | 1.34% | 0.67 | 0.22 |
| high | 3% | 0.05% | 0.02 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.510% | 30.2% | 1302 |
| AKN@2004-11-24 | AKRX | 0.322% | 19.1% | 1572 |
| HOLX@2004-01-02 | HOLX | -0.259% | -15.3% | 2328 |
| IVC@2004-01-02 | IVC | -0.248% | -14.7% | 1572 |
| MMSI@2004-01-02 | MMSI | -0.248% | -14.6% | 2328 |
| ABMD@2004-01-02 | ABMD | 0.232% | 13.7% | 2328 |
| BDX@2004-01-02 | BDX | -0.230% | -13.6% | 2328 |
| ICUI@2004-01-02 | ICUI | -0.176% | -10.4% | 2328 |
| ABT@2004-01-02 | ABT | -0.172% | -10.2% | 2328 |
| HYH@2014-11-03 | AVNS | -0.164% | -9.7% | 1552 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02450 | -60.0% | 1.4700% | 8.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.02173 | -58.7% | 1.2754% | 7.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02279 | -54.0% | 1.2309% | 7.3% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.03323 | -35.2% | 1.1683% | 6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00530 | 199.7% | -1.0585% | -6.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02024 | -51.5% | 1.0415% | 6.2% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01818 | 52.6% | -0.9564% | -5.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02069 | -44.4% | 0.9193% | 5.4% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01537 | 55.3% | -0.8492% | -5.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01803 | 46.8% | -0.8435% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.08 | 1.20 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **25,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
