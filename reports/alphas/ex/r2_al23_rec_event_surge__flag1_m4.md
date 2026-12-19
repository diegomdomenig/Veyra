# r2_al23_rec_event_surge__flag1_m4

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 4 months (84 sessions); x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.85 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.87 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 22% / 45% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0109 / 4.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 3.04% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 2.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.85 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.55 | 0.55 |
| residual Sharpe after momentum and reversal | 0.85 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.72 |
| rank IC x 100 | 1.09 | 0.52 |
| IC t-stat | 4.33 | 3.17 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.91 |
| Sharpe, gross, best-net half-life | 0.91 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.73 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.91 | **0.85** | 0.12 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.55 | 0.50 | 0.09 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.06 | 0.01 | 0.01 | -0.04 | 0.13 | -0.04 | 0.07 | -0.00 | -0.08 | -0.09 | -0.04 | -0.10 | 0.01 | 0.03 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.55 | 1.56% | 0.56% | 4.4% |
| 2 | 0.44 | 0.62 | 1.88% | 0.50% | 4.0% |
| 5 | 0.56 | 0.72 | 2.37% | 0.46% | 3.7% |
| 10 | 0.68 | 0.84 | 2.87% | 0.43% | 3.4% |
| 20 | 0.76 | 0.91 | 3.04% | 0.39% | 3.1% |
| 40 | 0.68 | 0.83 | 2.54% | 0.35% | 2.8% |
| 60 | 0.55 | 0.70 | 1.95% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 1.08 | 1.08 | 1.07 | 1.05 | 1.02 | 1.04 | 0.98 | 1.00 | 0.97 | 0.94 | 0.93 | 0.90 | 0.90 | 0.94 | 0.97 | 0.95 | 0.94 | 0.92 | 0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.99 | -0.01 | -0.18 | -0.04 | -0.22 | -0.01 | -0.18 |
| 2013 | 1.27 | 1.09 | 0.87 | 1.78 | 1.48 | 1.09 | 0.87 |
| 2014 | 1.50 | 0.71 | 0.51 | -0.23 | -0.46 | 0.71 | 0.51 |
| 2015 | 0.85 | 2.01 | 1.84 | 1.81 | 1.60 | 2.01 | 1.84 |
| 2016 | 1.65 | 1.00 | 0.81 | 0.82 | 0.61 | 1.00 | 0.81 |
| 2017 | 0.27 | -1.99 | -2.17 | -1.84 | -2.03 | -1.99 | -2.17 |
| 2018 | 1.32 | 2.13 | 1.94 | 1.17 | 0.94 | 2.13 | 1.94 |
| 2019 | 1.02 | 1.25 | 1.14 | 0.46 | 0.32 | 1.25 | 1.14 |
| 2020 | 1.37 | 1.41 | 1.25 | 1.54 | 1.36 | 1.41 | 1.25 |
| 2021 | 0.92 | 1.01 | 0.87 | 0.41 | 0.24 | 1.01 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.91

- Top 1% of name-days: 34% of the gross P&L (22% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.29% against 3.66%).
- Against the market: long side 1.52% a year (Sharpe 0.35), short side 2.11% (Sharpe 0.38; positive = its names lagged the market); long share 42%. Raw: long 8.69%, short -5.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.32% | 0.59 | 0.18 |
| mid | 38% | 1.38% | 0.58 | 0.23 |
| high | 26% | 0.97% | 0.38 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKN@2004-11-24 | AKRX | 0.380% | 10.4% | 1551 |
| VRX@2004-01-02 | BHC | 0.310% | 8.5% | 2307 |
| VRAY@2016-03-31 | VRAY | 0.267% | 7.3% | 273 |
| SPPI@2004-01-02 | SPPI | 0.243% | 6.6% | 1382 |
| ABT@2004-01-02 | ABT | -0.235% | -6.4% | 2307 |
| HTWR@2009-02-25 |  | 0.230% | 6.3% | 820 |
| MYL@2004-01-02 |  | 0.226% | 6.2% | 2034 |
| ENDP@2004-01-02 | ENDP | 0.217% | 5.9% | 1738 |
| SYK@2004-01-02 | SYK | -0.209% | -5.7% | 2307 |
| RDYN@2006-06-28 | CSII | 0.209% | 5.7% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04232 | -60.0% | 2.5391% | 6.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04647 | -54.0% | 2.5094% | 6.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.03507 | 46.8% | -1.6408% | -4.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03106 | -51.5% | 1.5983% | 4.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04429 | -33.3% | 1.4731% | 4.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.03275 | -44.4% | 1.4549% | 4.0% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.03913 | 32.9% | -1.2856% | -3.5% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.04827 | -23.8% | 1.1496% | 3.1% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02906 | -36.7% | 1.0666% | 2.9% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.02974 | 35.3% | -1.0493% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -2% of the gross P&L (25% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.96% against 2.34%).
- Against the market: long side 1.16% a year (Sharpe 0.26), short side 1.15% (Sharpe 0.20; positive = its names lagged the market); long share 50%. Raw: long 8.34%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.97% | 0.41 | 0.18 |
| mid | 18% | 0.41% | 0.17 | 0.22 |
| high | 41% | 0.96% | 0.33 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.455% | 19.4% | 2307 |
| MNK@2013-07-01 | MNK | 0.299% | 12.8% | 1302 |
| MDT@2004-01-02 | MDT | -0.273% | -11.6% | 2307 |
| ABMD@2004-01-02 | ABMD | 0.267% | 11.4% | 2307 |
| ABT@2004-01-02 | ABT | -0.251% | -10.7% | 2307 |
| SPPI@2004-01-02 | SPPI | 0.241% | 10.3% | 1382 |
| VRAY@2016-03-31 | VRAY | 0.226% | 9.7% | 273 |
| BDX@2004-01-02 | BDX | -0.222% | -9.5% | 2307 |
| ICUI@2004-01-02 | ICUI | -0.215% | -9.2% | 2307 |
| BCR@2004-01-02 |  | -0.203% | -8.7% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04162 | -60.0% | 2.4973% | 10.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04600 | -54.0% | 2.4845% | 10.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03649 | -51.5% | 1.8779% | 8.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.03413 | 46.8% | -1.5969% | -6.8% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.04313 | -35.5% | 1.5314% | 6.5% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.04234 | -35.2% | 1.4885% | 6.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.03339 | -44.4% | 1.4833% | 6.3% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.06420 | -22.9% | 1.4694% | 6.3% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.04926 | -28.1% | 1.3867% | 5.9% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.03534 | 35.3% | -1.2472% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.20 | 0.94 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **76,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
