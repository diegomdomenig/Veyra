# r2_al23_rec_event_surge__univ

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; the whole universe as the eligible set (0 for names without a recall).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 46% / 108% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.44 |
| residual Sharpe after momentum and reversal | 0.49 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.37 |
| rank IC x 100 | 0.00 | 0.09 |
| IC t-stat | 0.01 | 0.62 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.42 |
| Sharpe, gross, best-net half-life | 0.45 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.26 |
| best-net half-life | 0 | 20 |
| style R² | 0.03 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.49** | -0.07 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.45 | 0.49 | -0.07 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | -0.04 | 0.04 | -0.02 | -0.05 | -0.11 | 0.00 | -0.04 | -0.02 | 0.06 | 0.05 | 0.03 | 0.04 | -0.10 | 0.03 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.45 | 0.50% | 0.47% | 3.7% |
| 2 | 0.15 | 0.40 | 0.40% | 0.43% | 3.4% |
| 5 | 0.14 | 0.38 | 0.37% | 0.40% | 3.1% |
| 10 | 0.17 | 0.40 | 0.45% | 0.37% | 2.9% |
| 20 | 0.17 | 0.39 | 0.45% | 0.33% | 2.6% |
| 40 | 0.08 | 0.28 | 0.19% | 0.30% | 2.4% |
| 60 | -0.01 | 0.19 | -0.03% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.00 | 0.02 | 0.04 | 0.04 | -0.01 | 0.02 | 0.02 | 0.03 | 0.09 | 0.08 | 0.03 | 0.00 | 0.07 | 0.08 | 0.10 | 0.05 | 0.05 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.76 | 0.20 | -0.18 | 0.20 | -0.18 | 0.20 | -0.18 |
| 2014 | 0.25 | 0.45 | 0.12 | 0.45 | 0.12 | 0.45 | 0.12 |
| 2015 | -0.40 | 1.50 | 1.22 | 1.50 | 1.22 | 1.50 | 1.22 |
| 2016 | -0.58 | -0.36 | -0.60 | -0.36 | -0.60 | -0.36 | -0.60 |
| 2017 | -0.39 | -0.76 | -1.04 | -0.76 | -1.04 | -0.76 | -1.04 |
| 2018 | 0.32 | -0.21 | -0.51 | -0.21 | -0.51 | -0.21 | -0.51 |
| 2019 | -1.00 | 1.88 | 1.65 | 1.88 | 1.65 | 1.88 | 1.65 |
| 2020 | 0.81 | 1.13 | 0.88 | 1.13 | 0.88 | 1.13 | 0.88 |
| 2021 | 0.24 | 0.05 | -0.22 | 0.05 | -0.22 | 0.05 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 21% of the gross P&L (46% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.03% against 1.19%).
- Against the market: long side 0.52% a year (Sharpe 0.15), short side 0.67% (Sharpe 0.16; positive = its names lagged the market); long share 43%. Raw: long 7.42%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.76% | 0.54 | 0.19 |
| mid | 45% | 0.53% | 0.34 | 0.22 |
| high | -8% | -0.09% | -0.05 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.328% | 27.4% | 1302 |
| RDYN@2006-06-28 | CSII | 0.320% | 26.8% | 1616 |
| MYL@2004-01-02 |  | 0.200% | 16.8% | 1993 |
| IART@2004-01-02 | IART | 0.174% | 14.6% | 2266 |
| STJ@2004-01-02 |  | -0.166% | -13.9% | 1028 |
| VRX@2004-01-02 | BHC | 0.156% | 13.1% | 2266 |
| LCI@2004-01-02 | LCI | 0.141% | 11.8% | 1639 |
| ISRG@2004-01-02 | ISRG | 0.135% | 11.3% | 2266 |
| IVC@2004-01-02 | IVC | 0.128% | 10.7% | 1510 |
| SPNC@2004-01-02 |  | -0.125% | -10.5% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01608 | -60.0% | 0.9645% | 8.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01632 | -54.0% | 0.8813% | 7.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01366 | 52.6% | -0.7187% | -6.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01373 | -51.5% | 0.7064% | 5.9% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01191 | -58.7% | 0.6993% | 5.9% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01044 | 55.3% | -0.5769% | -4.8% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01698 | -33.8% | -0.5733% | -4.8% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01483 | -38.4% | -0.5697% | -4.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01282 | -44.4% | 0.5695% | 4.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01187 | 46.8% | -0.5553% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.04 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **78,213**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
