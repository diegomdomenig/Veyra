# r2_al23_rec_event_surge__neg_z

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0); the value itself z-scored (the size of the surge sets the weight).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.93 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 20% / 25% |
| rank IC (1 session ahead), mean | 0.0102 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.79 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.59 |
| annual return, net of 5 bps | 2.79% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 1.81% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.79 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.94 | 0.79 |
| residual Sharpe after momentum and reversal | 0.88 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.67 |
| rank IC x 100 | 1.02 | 0.30 |
| IC t-stat | 4.80 | 2.17 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.64 |
| Sharpe, gross, best-net half-life | 0.96 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 | 0.67 |
| best-net half-life | 5 | 2 |
| style R² | 0.04 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.96 | **0.88** | 0.10 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.94 | 0.87 | 0.10 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.06 | 0.03 | -0.02 | -0.04 | 0.12 | -0.05 | 0.09 | -0.02 | -0.07 | -0.10 | -0.05 | -0.11 | 0.03 | 0.04 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.75 | 0.94 | 2.68% | 0.44% | 3.5% |
| 2 | 0.78 | 0.95 | 2.74% | 0.39% | 3.1% |
| 5 | 0.79 | 0.96 | 2.79% | 0.37% | 2.9% |
| 10 | 0.79 | 0.95 | 2.78% | 0.34% | 2.7% |
| 20 | 0.75 | 0.91 | 2.62% | 0.32% | 2.6% |
| 40 | 0.64 | 0.80 | 2.18% | 0.31% | 2.4% |
| 60 | 0.55 | 0.70 | 1.81% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.02 | 1.00 | 1.01 | 1.01 | 0.98 | 0.96 | 0.97 | 0.95 | 0.94 | 0.96 | 0.94 | 0.93 | 0.87 | 0.87 | 0.84 | 0.85 | 0.85 | 0.83 | 0.84 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.03 | 0.96 | 0.74 | 1.09 | 0.85 | 0.96 | 0.74 |
| 2014 | 1.47 | 1.43 | 1.20 | 1.26 | 1.01 | 1.43 | 1.20 |
| 2015 | 0.93 | 1.83 | 1.65 | 1.86 | 1.67 | 1.83 | 1.65 |
| 2016 | 0.77 | 1.11 | 0.91 | 0.36 | 0.14 | 1.11 | 0.91 |
| 2017 | 0.32 | -1.64 | -1.82 | -1.30 | -1.49 | -1.64 | -1.82 |
| 2018 | 1.15 | 1.52 | 1.31 | 1.66 | 1.42 | 1.52 | 1.31 |
| 2019 | 0.65 | 1.61 | 1.48 | 1.41 | 1.26 | 1.61 | 1.48 |
| 2020 | 1.24 | 1.78 | 1.60 | 2.10 | 1.90 | 1.78 | 1.60 |
| 2021 | 1.59 | 0.55 | 0.40 | 0.65 | 0.47 | 0.55 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.96

- Top 1% of name-days: 32% of the gross P&L (20% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.17% against 3.38%).
- Against the market: long side 1.57% a year (Sharpe 0.36), short side 1.81% (Sharpe 0.34; positive = its names lagged the market); long share 46%. Raw: long 8.47%, short -5.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.89% | 0.49 | 0.17 |
| mid | 44% | 1.48% | 0.67 | 0.23 |
| high | 30% | 1.02% | 0.45 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.344% | 10.2% | 1616 |
| MNK@2013-07-01 | MNK | 0.330% | 9.7% | 1302 |
| HTWR@2009-02-25 |  | 0.298% | 8.8% | 820 |
| AKN@2004-11-24 | AKRX | 0.245% | 7.2% | 1510 |
| ENDP@2004-01-02 | ENDP | 0.231% | 6.8% | 1697 |
| ABT@2004-01-02 | ABT | -0.210% | -6.2% | 2266 |
| JNJ@2004-01-02 | JNJ | -0.195% | -5.8% | 2266 |
| SYK@2004-01-02 | SYK | -0.194% | -5.7% | 2266 |
| LCI@2004-01-02 | LCI | 0.189% | 5.6% | 1639 |
| HSP@2004-05-03 |  | -0.181% | -5.4% | 692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03384 | -60.0% | 2.0303% | 6.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03504 | -33.3% | 1.1654% | 3.4% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02921 | -36.7% | 1.0720% | 3.2% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.02975 | 35.3% | -1.0500% | -3.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01960 | -51.5% | 1.0088% | 3.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01854 | -54.0% | 1.0010% | 3.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02249 | -44.4% | 0.9992% | 3.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02088 | 46.8% | -0.9771% | -2.9% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.03068 | -30.2% | 0.9260% | 2.7% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.02284 | 37.3% | -0.8518% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 27% of the gross P&L (20% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.16% against 3.34%).
- Against the market: long side 1.49% a year (Sharpe 0.34), short side 1.86% (Sharpe 0.35; positive = its names lagged the market); long share 44%. Raw: long 8.38%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.82% | 0.45 | 0.17 |
| mid | 46% | 1.53% | 0.68 | 0.23 |
| high | 30% | 0.99% | 0.43 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.327% | 9.8% | 1616 |
| MNK@2013-07-01 | MNK | 0.310% | 9.3% | 1302 |
| AKN@2004-11-24 | AKRX | 0.267% | 8.0% | 1510 |
| HTWR@2009-02-25 |  | 0.244% | 7.3% | 820 |
| ABT@2004-01-02 | ABT | -0.233% | -7.0% | 2266 |
| ENDP@2004-01-02 | ENDP | 0.230% | 6.9% | 1697 |
| JNJ@2004-01-02 | JNJ | -0.200% | -6.0% | 2266 |
| HSP@2004-05-03 |  | -0.178% | -5.3% | 692 |
| SYK@2004-01-02 | SYK | -0.173% | -5.2% | 2266 |
| MYL@2004-01-02 |  | 0.173% | 5.2% | 1993 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03350 | -60.0% | 2.0100% | 6.0% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.03504 | -35.2% | 1.2320% | 3.7% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02840 | -36.7% | 1.0424% | 3.1% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.02893 | 35.3% | -1.0208% | -3.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02254 | -44.4% | 1.0015% | 3.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03008 | -33.3% | 1.0006% | 3.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02038 | 46.8% | -0.9539% | -2.9% |  |
| 2015-09-02 | HTWR@2009-02-25 | HTWR | -0.04296 | -20.8% | 0.8923% | 2.7% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.02929 | -30.2% | 0.8841% | 2.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01687 | -51.5% | 0.8683% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.05 | 1.02 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **78,073**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
