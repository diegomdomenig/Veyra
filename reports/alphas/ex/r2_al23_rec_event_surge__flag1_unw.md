# r2_al23_rec_event_surge__flag1_unw

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; unweighted events in the trailing 6 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.98 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.95 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 21% / 24% |
| rank IC (1 session ahead), mean | 0.0105 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0105 / 4.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.63 |
| annual return, net of 5 bps | 3.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / 1.93% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.87 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 0.86 |
| residual Sharpe after momentum and reversal | 0.98 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.73 |
| rank IC x 100 | 1.05 | 0.40 |
| IC t-stat | 4.50 | 2.40 |
| P&L t-stat, gross, unsmoothed | 3.18 | 2.79 |
| Sharpe, gross, best-net half-life | 1.00 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.75 |
| best-net half-life | 10 | 5 |
| style R² | 0.02 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.00 | **0.98** | 0.05 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.96 | 0.95 | 0.04 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.06 | -0.01 | -0.02 | -0.04 | 0.08 | -0.01 | 0.06 | -0.03 | -0.03 | -0.07 | -0.07 | -0.06 | -0.01 | 0.02 | 0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.77 | 0.96 | 2.85% | 0.48% | 3.8% |
| 2 | 0.79 | 0.96 | 2.89% | 0.43% | 3.4% |
| 5 | 0.83 | 0.99 | 3.04% | 0.40% | 3.2% |
| 10 | 0.84 | 1.00 | 3.06% | 0.37% | 2.9% |
| 20 | 0.77 | 0.93 | 2.72% | 0.34% | 2.7% |
| 40 | 0.57 | 0.73 | 1.92% | 0.32% | 2.5% |
| 60 | 0.41 | 0.58 | 1.34% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.05 | 1.04 | 1.04 | 1.05 | 1.04 | 1.02 | 1.00 | 0.99 | 0.98 | 1.01 | 0.97 | 0.95 | 0.92 | 0.93 | 0.93 | 0.94 | 0.94 | 0.95 | 0.94 | 0.95 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.76 | 0.51 | 0.27 | 1.04 | 0.76 | 0.51 | 0.27 |
| 2014 | 1.44 | 2.04 | 1.81 | 1.35 | 1.09 | 2.04 | 1.81 |
| 2015 | 1.09 | 1.48 | 1.32 | 1.56 | 1.37 | 1.48 | 1.32 |
| 2016 | 1.26 | 1.31 | 1.12 | 0.14 | -0.09 | 1.31 | 1.12 |
| 2017 | 0.34 | -1.14 | -1.33 | -0.80 | -1.01 | -1.14 | -1.33 |
| 2018 | 1.45 | 0.57 | 0.36 | 1.21 | 0.98 | 0.57 | 0.36 |
| 2019 | 0.45 | 1.24 | 1.11 | 0.80 | 0.64 | 1.24 | 1.11 |
| 2020 | 1.49 | 1.58 | 1.43 | 2.07 | 1.88 | 1.58 | 1.43 |
| 2021 | 1.19 | 1.58 | 1.43 | 1.67 | 1.49 | 1.58 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.00

- Top 1% of name-days: 35% of the gross P&L (21% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.28% against 3.65%).
- Against the market: long side 1.74% a year (Sharpe 0.41), short side 1.93% (Sharpe 0.36; positive = its names lagged the market); long share 47%. Raw: long 8.64%, short -4.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.67% | 0.75 | 0.19 |
| mid | 31% | 1.11% | 0.52 | 0.22 |
| high | 24% | 0.87% | 0.37 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.266% | 7.3% | 1616 |
| WPI@2004-01-02 |  | -0.255% | -7.0% | 1865 |
| VRAY@2016-03-31 | VRAY | 0.251% | 6.9% | 273 |
| MNK@2013-07-01 | MNK | 0.226% | 6.2% | 1302 |
| HTWR@2009-02-25 |  | 0.212% | 5.8% | 820 |
| IPXL@2004-01-02 |  | 0.197% | 5.4% | 1363 |
| ABT@2004-01-02 | ABT | -0.196% | -5.4% | 2266 |
| LCI@2004-01-02 | LCI | 0.183% | 5.0% | 1639 |
| SPPI@2004-01-02 | SPPI | 0.172% | 4.7% | 1341 |
| BDX@2004-01-02 | BDX | -0.171% | -4.7% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04485 | -54.0% | 2.4222% | 6.6% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03563 | -60.0% | 2.1376% | 5.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02459 | 46.8% | -1.1505% | -3.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02579 | -44.4% | 1.1457% | 3.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.02605 | 44.0% | -1.1455% | -3.1% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.03190 | 32.9% | -1.0479% | -2.9% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01765 | -58.7% | 1.0364% | 2.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01772 | -51.5% | 0.9118% | 2.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02356 | -36.7% | 0.8648% | 2.4% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.02600 | -30.2% | 0.7847% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 36% of the gross P&L (22% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.22% against 3.55%).
- Against the market: long side 1.43% a year (Sharpe 0.33), short side 2.14% (Sharpe 0.40; positive = its names lagged the market); long share 40%. Raw: long 8.33%, short -4.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.50% | 0.68 | 0.19 |
| mid | 39% | 1.40% | 0.63 | 0.22 |
| high | 18% | 0.65% | 0.27 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.283% | 8.0% | 1616 |
| MNK@2013-07-01 | MNK | 0.232% | 6.5% | 1302 |
| ABT@2004-01-02 | ABT | -0.214% | -6.0% | 2266 |
| WPI@2004-01-02 |  | -0.204% | -5.7% | 1865 |
| LCI@2004-01-02 | LCI | 0.182% | 5.1% | 1639 |
| SPPI@2004-01-02 | SPPI | 0.180% | 5.1% | 1341 |
| HAE@2004-01-02 | HAE | 0.178% | 5.0% | 2266 |
| AKN@2004-11-24 | AKRX | 0.174% | 4.9% | 1510 |
| ABBVw@2012-12-10 | ABBV | -0.161% | -4.5% | 2035 |
| SPNC@2004-01-02 |  | -0.161% | -4.5% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03602 | -60.0% | 2.1612% | 6.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03562 | -54.0% | 1.9235% | 5.4% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.02218 | -58.7% | 1.3018% | 3.7% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.03397 | -35.2% | 1.1941% | 3.4% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02484 | 46.8% | -1.1624% | -3.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02534 | -44.4% | 1.1257% | 3.2% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.02238 | 44.0% | -0.9840% | -2.8% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02842 | 32.9% | -0.9338% | -2.6% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.03669 | -22.9% | 0.8398% | 2.4% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02279 | -36.7% | 0.8364% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.30 | 1.02 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **26,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
