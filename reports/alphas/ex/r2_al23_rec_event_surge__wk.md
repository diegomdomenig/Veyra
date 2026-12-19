# r2_al23_rec_event_surge__wk

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; recomputed weekly.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.65 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.61 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 17% / 101% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.36% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.58 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.39 | 0.27 |
| residual Sharpe after momentum and reversal | 0.65 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.49 |
| rank IC x 100 | 0.03 | -0.05 |
| IC t-stat | 0.17 | -0.35 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.85 |
| Sharpe, gross, best-net half-life | 0.64 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.64 | **0.65** | -0.04 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.39 | 0.42 | -0.05 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | 0.03 | -0.01 | 0.01 | -0.02 | -0.07 | -0.03 | -0.01 | -0.04 | 0.01 | -0.03 | -0.07 | -0.04 | -0.06 | 0.03 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.39 | 0.36% | 0.58% | 4.6% |
| 2 | 0.26 | 0.49 | 0.77% | 0.48% | 3.8% |
| 5 | 0.37 | 0.58 | 1.11% | 0.42% | 3.3% |
| 10 | 0.44 | 0.64 | 1.33% | 0.38% | 3.0% |
| 20 | 0.45 | 0.64 | 1.36% | 0.35% | 2.7% |
| 40 | 0.32 | 0.50 | 0.94% | 0.32% | 2.5% |
| 60 | 0.18 | 0.36 | 0.52% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.08 | 0.11 | 0.14 | 0.11 | 0.12 | 0.09 | 0.12 | 0.17 | 0.18 | 0.21 | 0.19 | 0.16 | 0.16 | 0.15 | 0.15 | 0.16 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -5.08 | -1.74 | -1.98 | -1.74 | -1.98 | -1.74 | -1.98 |
| 2013 | -0.04 | -0.36 | -0.61 | -0.59 | -1.00 | -0.36 | -0.61 |
| 2014 | 0.66 | 0.98 | 0.72 | 0.28 | -0.05 | 0.98 | 0.72 |
| 2015 | 0.36 | 2.49 | 2.29 | 2.30 | 1.99 | 2.49 | 2.29 |
| 2016 | -0.12 | 0.42 | 0.23 | -0.09 | -0.34 | 0.42 | 0.23 |
| 2017 | -1.09 | -0.95 | -1.14 | -1.13 | -1.39 | -0.95 | -1.14 |
| 2018 | 0.22 | -0.19 | -0.40 | -0.86 | -1.16 | -0.19 | -0.40 |
| 2019 | -0.88 | 1.89 | 1.72 | 1.71 | 1.46 | 1.89 | 1.72 |
| 2020 | 0.40 | 1.29 | 1.11 | 1.29 | 1.03 | 1.29 | 1.11 |
| 2021 | 0.86 | 0.24 | 0.05 | 0.46 | 0.21 | 0.24 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.64

- Top 1% of name-days: 84% of the gross P&L (17% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.77% against 1.93%).
- Against the market: long side 1.22% a year (Sharpe 0.27), short side 0.71% (Sharpe 0.15; positive = its names lagged the market); long share 63%. Raw: long 8.27%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.89% | 0.53 | 0.18 |
| mid | 33% | 0.63% | 0.37 | 0.21 |
| high | 21% | 0.41% | 0.20 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.428% | 22.2% | 1616 |
| MNK@2013-07-01 | MNK | 0.333% | 17.3% | 1299 |
| VRX@2004-01-02 | BHC | 0.306% | 15.9% | 2271 |
| CYBX@2004-01-02 | LIVN | 0.191% | 9.9% | 2271 |
| MYL@2004-01-02 |  | 0.186% | 9.6% | 1998 |
| ISRG@2004-01-02 | ISRG | 0.183% | 9.5% | 2271 |
| BAX@2004-01-02 | BAX | 0.176% | 9.1% | 2271 |
| ABBVw@2012-12-10 | ABBV | -0.163% | -8.5% | 2035 |
| IART@2004-01-02 | IART | 0.157% | 8.1% | 2271 |
| LCI@2004-01-02 | LCI | 0.153% | 8.0% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01870 | -60.0% | 1.1221% | 5.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01810 | -51.5% | 0.9313% | 4.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01705 | -54.0% | 0.9206% | 4.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01761 | -44.4% | 0.7825% | 4.1% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01962 | -38.4% | -0.7535% | -3.9% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01862 | 38.3% | -0.7140% | -3.7% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02037 | -33.3% | 0.6776% | 3.5% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01415 | 46.8% | -0.6623% | -3.4% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.01940 | 32.9% | -0.6374% | -3.3% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01838 | -33.8% | -0.6203% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 100% of the gross P&L (17% of the absolute contributions); top 10 names: 140%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.99% against 1.17%).
- Against the market: long side 0.77% a year (Sharpe 0.17), short side 0.39% (Sharpe 0.08; positive = its names lagged the market); long share 66%. Raw: long 7.82%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.69% | 0.42 | 0.18 |
| mid | 43% | 0.50% | 0.29 | 0.20 |
| high | -3% | -0.03% | -0.02 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.392% | 33.6% | 1616 |
| MNK@2013-07-01 | MNK | 0.333% | 28.5% | 1299 |
| VRX@2004-01-02 | BHC | 0.261% | 22.4% | 2271 |
| MYL@2004-01-02 |  | 0.229% | 19.6% | 1998 |
| COO@2004-01-02 | COO | 0.205% | 17.6% | 2271 |
| CYBX@2004-01-02 | LIVN | 0.187% | 16.1% | 2271 |
| AKN@2004-11-24 | AKRX | 0.172% | 14.8% | 1515 |
| STJ@2004-01-02 |  | -0.166% | -14.2% | 1033 |
| LCI@2004-01-02 | LCI | 0.158% | 13.5% | 1638 |
| ABBVw@2012-12-10 | ABBV | -0.140% | -12.0% | 2035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01684 | -60.0% | 1.0107% | 8.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01720 | -54.0% | 0.9287% | 8.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01742 | -51.5% | 0.8964% | 7.7% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01677 | 52.6% | -0.8824% | -7.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01380 | -58.7% | 0.8102% | 7.0% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01988 | -38.4% | -0.7634% | -6.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01614 | -44.4% | 0.7172% | 6.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01629 | 38.3% | -0.6246% | -5.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.01841 | -33.3% | 0.6122% | 5.3% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.01668 | -36.7% | 0.6120% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.01 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **78,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
