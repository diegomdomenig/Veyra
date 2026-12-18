# r2_al23_rec_event_surge__flag05

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 0.5, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 19% / 48% |
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.29 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0098 / 4.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 1.90% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.63 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.72 | 0.62 |
| residual Sharpe after momentum and reversal | 0.68 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.52 |
| rank IC x 100 | 0.98 | 0.29 |
| IC t-stat | 4.29 | 2.12 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.04 |
| Sharpe, gross, best-net half-life | 0.75 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.50 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.75 | **0.68** | 0.08 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.66 | 0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | 0.05 | 0.02 | -0.02 | -0.03 | 0.11 | -0.04 | 0.09 | -0.03 | -0.07 | -0.11 | -0.05 | -0.11 | 0.02 | 0.04 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.72 | 1.75% | 0.44% | 3.5% |
| 2 | 0.56 | 0.74 | 1.86% | 0.39% | 3.1% |
| 5 | 0.57 | 0.75 | 1.90% | 0.37% | 2.9% |
| 10 | 0.56 | 0.74 | 1.87% | 0.35% | 2.8% |
| 20 | 0.50 | 0.67 | 1.63% | 0.32% | 2.6% |
| 40 | 0.35 | 0.52 | 1.13% | 0.30% | 2.4% |
| 60 | 0.23 | 0.40 | 0.73% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.96 | 0.95 | 0.95 | 0.92 | 0.92 | 0.92 | 0.90 | 0.89 | 0.90 | 0.90 | 0.90 | 0.86 | 0.86 | 0.82 | 0.84 | 0.81 | 0.80 | 0.80 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.46 | 0.07 | -0.19 | 0.33 | 0.05 | 0.07 | -0.19 |
| 2014 | 1.68 | 1.04 | 0.78 | 1.05 | 0.76 | 1.04 | 0.78 |
| 2015 | 0.89 | 2.05 | 1.87 | 1.84 | 1.64 | 2.05 | 1.87 |
| 2016 | 1.00 | 0.88 | 0.67 | -0.00 | -0.22 | 0.88 | 0.67 |
| 2017 | 0.17 | -1.53 | -1.72 | -1.24 | -1.43 | -1.53 | -1.72 |
| 2018 | 1.25 | 1.07 | 0.85 | 0.97 | 0.73 | 1.07 | 0.85 |
| 2019 | 0.52 | 1.73 | 1.59 | 1.64 | 1.47 | 1.73 | 1.59 |
| 2020 | 1.18 | 1.27 | 1.09 | 1.80 | 1.60 | 1.27 | 1.09 |
| 2021 | 1.64 | 0.17 | 0.00 | 0.12 | -0.07 | 0.17 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.75

- Top 1% of name-days: 13% of the gross P&L (19% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.37% against 2.49%).
- Against the market: long side 1.38% a year (Sharpe 0.32), short side 1.11% (Sharpe 0.22; positive = its names lagged the market); long share 56%. Raw: long 8.28%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.87% | 0.48 | 0.19 |
| mid | 38% | 0.95% | 0.47 | 0.23 |
| high | 27% | 0.67% | 0.32 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.585% | 23.4% | 1302 |
| RDYN@2006-06-28 | CSII | 0.338% | 13.6% | 1616 |
| WPI@2004-01-02 |  | -0.249% | -10.0% | 1865 |
| AKN@2004-11-24 | AKRX | 0.216% | 8.7% | 1510 |
| HTWR@2009-02-25 |  | 0.198% | 7.9% | 820 |
| ABT@2004-01-02 | ABT | -0.195% | -7.8% | 2266 |
| SPNC@2004-01-02 |  | -0.187% | -7.5% | 842 |
| ENDP@2004-01-02 | ENDP | 0.185% | 7.4% | 1697 |
| LCI@2004-01-02 | LCI | 0.183% | 7.3% | 1639 |
| MYL@2004-01-02 |  | 0.129% | 5.2% | 1993 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02521 | -60.0% | 1.5127% | 6.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02455 | -54.0% | 1.3256% | 5.3% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02450 | 46.8% | -1.1464% | -4.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02128 | -51.5% | 1.0950% | 4.4% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.02349 | 38.3% | -0.9007% | -3.6% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01573 | 55.3% | -0.8696% | -3.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02327 | -33.3% | 0.7740% | 3.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02161 | -35.5% | 0.7671% | 3.1% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02125 | 36.0% | -0.7656% | -3.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01685 | -44.4% | 0.7485% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 7% of the gross P&L (19% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.34% against 2.42%).
- Against the market: long side 1.30% a year (Sharpe 0.30), short side 1.11% (Sharpe 0.22; positive = its names lagged the market); long share 54%. Raw: long 8.20%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.87% | 0.48 | 0.19 |
| mid | 35% | 0.84% | 0.41 | 0.22 |
| high | 29% | 0.71% | 0.33 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.562% | 23.3% | 1302 |
| RDYN@2006-06-28 | CSII | 0.330% | 13.7% | 1616 |
| ABT@2004-01-02 | ABT | -0.219% | -9.0% | 2266 |
| WPI@2004-01-02 |  | -0.212% | -8.8% | 1865 |
| SPNC@2004-01-02 |  | -0.195% | -8.1% | 842 |
| HYH@2014-11-03 | AVNS | -0.192% | -8.0% | 1552 |
| ENDP@2004-01-02 | ENDP | 0.175% | 7.3% | 1697 |
| HTWR@2009-02-25 |  | 0.163% | 6.8% | 820 |
| DHR@2004-01-02 | DHR | -0.154% | -6.4% | 2266 |
| LCI@2004-01-02 | LCI | 0.151% | 6.3% | 1639 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02494 | -60.0% | 1.4964% | 6.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02248 | -54.0% | 1.2138% | 5.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02502 | 46.8% | -1.1706% | -4.9% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.02145 | 52.6% | -1.1287% | -4.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01999 | -51.5% | 1.0288% | 4.3% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.02291 | 38.3% | -0.8785% | -3.6% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01504 | 55.3% | -0.8314% | -3.4% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02274 | -35.5% | 0.8074% | 3.3% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02149 | 36.0% | -0.7742% | -3.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01692 | -44.4% | 0.7518% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.09 | 0.99 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **26,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
