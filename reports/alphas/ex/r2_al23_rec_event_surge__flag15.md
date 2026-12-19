# r2_al23_rec_event_surge__flag15

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1.5, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.91 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.97 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 25% / 24% |
| rank IC (1 session ahead), mean | 0.0118 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0118 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.88 |
| Sharpe, net, traded one session later | 0.88 |
| Sharpe, net of the cost model ($100M) | 0.71 |
| annual return, net of 5 bps | 3.84% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / 2.55% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.87 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.79 | 0.70 |
| residual Sharpe after momentum and reversal | 0.91 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.77 |
| rank IC x 100 | 1.18 | 0.47 |
| IC t-stat | 4.45 | 2.43 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.30 |
| Sharpe, gross, best-net half-life | 1.01 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 | 0.78 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.01 | **0.91** | 0.11 | 0.10 | 0.02 |
| unsmoothed (h0) | 0.79 | 0.70 | 0.10 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | 0.04 | 0.00 | 0.01 | -0.04 | 0.13 | -0.08 | 0.08 | -0.03 | -0.05 | -0.08 | -0.02 | -0.11 | 0.03 | 0.04 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.63 | 0.79 | 3.01% | 0.53% | 4.2% |
| 2 | 0.70 | 0.85 | 3.29% | 0.46% | 3.7% |
| 5 | 0.78 | 0.92 | 3.66% | 0.43% | 3.4% |
| 10 | 0.84 | 0.98 | 3.87% | 0.39% | 3.1% |
| 20 | 0.88 | 1.01 | 3.84% | 0.36% | 2.8% |
| 40 | 0.85 | 0.98 | 3.38% | 0.33% | 2.6% |
| 60 | 0.77 | 0.91 | 2.92% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.18 | 1.14 | 1.16 | 1.16 | 1.17 | 1.15 | 1.15 | 1.13 | 1.14 | 1.18 | 1.17 | 1.15 | 1.13 | 1.19 | 1.20 | 1.19 | 1.22 | 1.18 | 1.13 | 1.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.89 | 0.62 | 0.39 | 1.16 | 0.90 | 0.62 | 0.39 |
| 2014 | 1.56 | 1.56 | 1.37 | 1.57 | 1.35 | 1.56 | 1.37 |
| 2015 | 1.02 | 1.89 | 1.75 | 1.89 | 1.72 | 1.89 | 1.75 |
| 2016 | 0.59 | 1.35 | 1.20 | 0.15 | -0.06 | 1.35 | 1.20 |
| 2017 | 0.40 | -1.67 | -1.84 | -1.16 | -1.33 | -1.67 | -1.84 |
| 2018 | 1.56 | 1.17 | 1.00 | 1.62 | 1.43 | 1.17 | 1.00 |
| 2019 | 1.13 | 1.51 | 1.41 | 0.80 | 0.67 | 1.51 | 1.41 |
| 2020 | 1.27 | 1.60 | 1.46 | 0.94 | 0.79 | 1.60 | 1.46 |
| 2021 | 2.22 | 1.21 | 1.10 | 1.06 | 0.91 | 1.21 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.01

- Top 1% of name-days: 26% of the gross P&L (25% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 4.07% against 4.42%).
- Against the market: long side 1.89% a year (Sharpe 0.42), short side 2.55% (Sharpe 0.42; positive = its names lagged the market); long share 43%. Raw: long 8.78%, short -4.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.71% | 0.82 | 0.16 |
| mid | 33% | 1.47% | 0.52 | 0.23 |
| high | 28% | 1.24% | 0.45 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.419% | 9.5% | 1697 |
| RDYN@2006-06-28 | CSII | 0.392% | 8.9% | 1616 |
| CYBX@2004-01-02 | LIVN | 0.352% | 8.0% | 2266 |
| HTWR@2009-02-25 |  | 0.312% | 7.0% | 820 |
| QDEL@2004-01-02 | QDEL | 0.309% | 7.0% | 2266 |
| ABT@2004-01-02 | ABT | -0.292% | -6.6% | 2266 |
| BAX@2004-01-02 | BAX | 0.243% | 5.5% | 2266 |
| MMSI@2004-01-02 | MMSI | -0.228% | -5.2% | 2266 |
| EW@2004-01-02 | EW | -0.223% | -5.1% | 2266 |
| SYK@2004-01-02 | SYK | -0.222% | -5.0% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04351 | -60.0% | 2.6105% | 5.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.07232 | -33.3% | 2.4053% | 5.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.03968 | -44.4% | 1.7631% | 4.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03179 | -51.5% | 1.6358% | 3.7% |  |
| 2021-02-10 | THS@2005-06-28 | THS | -0.08124 | 19.4% | -1.5747% | -3.6% |  |
| 2019-03-04 | ENDP@2004-01-02 | ENDP | -0.08049 | -17.0% | 1.3677% | 3.1% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.03762 | 35.3% | -1.3276% | -3.0% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | -0.03772 | -35.1% | 1.3245% | 3.0% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.03538 | -36.7% | 1.2983% | 2.9% |  |
| 2021-03-10 | QDEL@2004-01-02 | QDEL | -0.07140 | -16.6% | 1.1849% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 14% of the gross P&L (28% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 3.46% against 3.77%).
- Against the market: long side 1.79% a year (Sharpe 0.38), short side 1.97% (Sharpe 0.31; positive = its names lagged the market); long share 48%. Raw: long 8.68%, short -4.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.35% | 0.57 | 0.16 |
| mid | 46% | 1.75% | 0.57 | 0.23 |
| high | 18% | 0.67% | 0.21 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.533% | 14.2% | 1697 |
| CYBX@2004-01-02 | LIVN | 0.350% | 9.3% | 2266 |
| ABT@2004-01-02 | ABT | -0.334% | -8.9% | 2266 |
| RDYN@2006-06-28 | CSII | 0.326% | 8.7% | 1616 |
| EW@2004-01-02 | EW | -0.309% | -8.2% | 2266 |
| MYL@2004-01-02 |  | 0.249% | 6.6% | 1993 |
| LMNX@2004-01-02 |  | 0.235% | 6.2% | 2139 |
| SYK@2004-01-02 | SYK | -0.225% | -6.0% | 2266 |
| BAX@2004-01-02 | BAX | 0.225% | 6.0% | 2266 |
| IART@2004-01-02 | IART | -0.224% | -6.0% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04660 | -60.0% | 2.7957% | 7.4% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.05126 | -35.2% | 1.8021% | 4.8% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.06687 | -23.8% | 1.5925% | 4.2% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04537 | -33.3% | 1.5091% | 4.0% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.04240 | 35.3% | -1.4962% | -4.0% |  |
| 2019-03-04 | ENDP@2004-01-02 | ENDP | -0.08626 | -17.0% | 1.4658% | 3.9% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.03889 | -36.7% | 1.4271% | 3.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.03202 | -44.4% | 1.4228% | 3.8% |  |
| 2019-07-24 | IART@2004-01-02 | IART | -0.09098 | 14.0% | -1.2692% | -3.4% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.04190 | -30.2% | 1.2646% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.07 | 1.25 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **76,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
