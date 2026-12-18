# r2_al23_rec_event_surge__dev

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; device recall events only, class-weighted, trailing 6 months.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.47 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.41 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 20% / 84% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.51 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.36 | 0.41 |
| residual Sharpe after momentum and reversal | 0.47 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.42 |
| rank IC x 100 | 0.23 | 0.12 |
| IC t-stat | 1.17 | 0.48 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.32 |
| Sharpe, gross, best-net half-life | 0.47 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.38 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.47 | **0.47** | -0.08 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.36 | 0.39 | -0.09 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | 0.01 | -0.02 | 0.01 | 0.01 | -0.10 | -0.04 | -0.04 | -0.08 | 0.03 | -0.01 | -0.02 | -0.01 | -0.10 | 0.03 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.36 | 0.53% | 0.48% | 3.8% |
| 2 | 0.23 | 0.43 | 0.78% | 0.44% | 3.5% |
| 5 | 0.26 | 0.45 | 0.88% | 0.41% | 3.2% |
| 10 | 0.29 | 0.47 | 0.97% | 0.38% | 3.0% |
| 20 | 0.28 | 0.45 | 0.94% | 0.35% | 2.8% |
| 40 | 0.15 | 0.32 | 0.49% | 0.32% | 2.6% |
| 60 | 0.08 | 0.25 | 0.25% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.22 | 0.23 | 0.21 | 0.18 | 0.22 | 0.23 | 0.25 | 0.25 | 0.26 | 0.28 | 0.24 | 0.29 | 0.26 | 0.32 | 0.29 | 0.31 | 0.31 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.32 | -0.60 | -0.84 | -0.40 | -0.70 | -0.60 | -0.84 |
| 2014 | 0.29 | 1.14 | 0.93 | 0.78 | 0.53 | 1.14 | 0.93 |
| 2015 | 0.10 | 1.69 | 1.48 | 1.28 | 1.05 | 1.69 | 1.48 |
| 2016 | 0.53 | -0.14 | -0.32 | -0.22 | -0.42 | -0.14 | -0.32 |
| 2017 | 0.14 | 0.14 | -0.04 | -0.25 | -0.46 | 0.14 | -0.04 |
| 2018 | 0.10 | -0.78 | -1.01 | -1.26 | -1.53 | -0.78 | -1.01 |
| 2019 | -0.34 | 1.21 | 1.04 | 1.00 | 0.80 | 1.21 | 1.04 |
| 2020 | 0.91 | 0.53 | 0.38 | 0.94 | 0.75 | 0.53 | 0.38 |
| 2021 | -0.03 | 0.91 | 0.74 | 1.14 | 0.94 | 0.91 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.47

- Top 1% of name-days: 72% of the gross P&L (20% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.35% against 1.58%).
- Against the market: long side 2.12% a year (Sharpe 0.46), short side -0.60% (Sharpe -0.12; positive = its names lagged the market); long share 140%. Raw: long 9.04%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.39% | 0.18 | 0.21 |
| mid | 35% | 0.56% | 0.30 | 0.21 |
| high | 40% | 0.63% | 0.28 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.564% | 35.8% | 1616 |
| BAX@2004-01-02 | BAX | 0.270% | 17.1% | 2266 |
| BSX@2004-01-02 | BSX | 0.257% | 16.3% | 2266 |
| HTWR@2009-02-25 |  | 0.246% | 15.6% | 820 |
| STJ@2004-01-02 |  | -0.244% | -15.5% | 1028 |
| COO@2004-01-02 | COO | 0.222% | 14.1% | 2266 |
| CYBX@2004-01-02 | LIVN | 0.220% | 14.0% | 2266 |
| IART@2004-01-02 | IART | 0.211% | 13.4% | 2266 |
| SPNC@2004-01-02 |  | -0.210% | -13.3% | 842 |
| GB@2004-01-02 | ITGR | -0.210% | -13.3% | 2202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02730 | -60.0% | 1.6382% | 10.4% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02786 | -54.0% | 1.5048% | 9.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02492 | -51.5% | 1.2824% | 8.1% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01816 | 55.3% | -1.0036% | -6.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02254 | -44.4% | 1.0014% | 6.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02996 | -33.3% | 0.9965% | 6.3% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02557 | -36.7% | 0.9386% | 6.0% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02717 | 32.9% | -0.8925% | -5.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02177 | -35.5% | 0.7730% | 4.9% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | 0.02245 | 33.7% | 0.7575% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 41% of the gross P&L (20% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.09% against 1.23%).
- Against the market: long side 1.93% a year (Sharpe 0.42), short side -0.76% (Sharpe -0.15; positive = its names lagged the market); long share 165%. Raw: long 8.85%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.53% | 0.25 | 0.20 |
| mid | 25% | 0.30% | 0.15 | 0.21 |
| high | 32% | 0.40% | 0.18 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.536% | 43.5% | 1616 |
| IART@2004-01-02 | IART | 0.302% | 24.5% | 2266 |
| COO@2004-01-02 | COO | 0.264% | 21.4% | 2266 |
| STJ@2004-01-02 |  | -0.252% | -20.4% | 1028 |
| IVC@2004-01-02 | IVC | 0.223% | 18.1% | 1510 |
| BSX@2004-01-02 | BSX | 0.215% | 17.5% | 2266 |
| SPNC@2004-01-02 |  | -0.211% | -17.1% | 842 |
| BAX@2004-01-02 | BAX | 0.208% | 16.9% | 2266 |
| ISRG@2004-01-02 | ISRG | 0.205% | 16.6% | 2266 |
| CYBX@2004-01-02 | LIVN | 0.191% | 15.5% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02662 | -60.0% | 1.5973% | 13.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02710 | -54.0% | 1.4634% | 11.9% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.02302 | 52.6% | -1.2113% | -9.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02294 | -51.5% | 1.1807% | 9.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02214 | -44.4% | 0.9835% | 8.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02861 | -33.3% | 0.9514% | 7.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01700 | 55.3% | -0.9393% | -7.6% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | 0.02488 | -35.1% | -0.8737% | -7.1% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02257 | -36.7% | 0.8284% | 6.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02292 | -35.5% | 0.8136% | 6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.40 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **25,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
