# r2_al23_rec_event_surge__flag1_m8

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 8 months (168 sessions); x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 20% / 18% |
| rank IC (1 session ahead), mean | 0.0099 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0099 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 0.82% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.61 |
| residual Sharpe after momentum and reversal | 0.60 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.48 |
| rank IC x 100 | 0.99 | 0.35 |
| IC t-stat | 4.47 | 2.43 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.03 |
| Sharpe, gross, best-net half-life | 0.66 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.48 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.60** | 0.10 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.66 | 0.60 | 0.10 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.06 | 0.00 | 0.01 | -0.05 | 0.11 | -0.04 | 0.07 | 0.02 | -0.04 | -0.09 | -0.04 | -0.08 | 0.01 | 0.03 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.66 | 1.65% | 0.42% | 3.3% |
| 2 | 0.45 | 0.62 | 1.57% | 0.38% | 3.0% |
| 5 | 0.40 | 0.57 | 1.42% | 0.35% | 2.8% |
| 10 | 0.37 | 0.53 | 1.29% | 0.33% | 2.6% |
| 20 | 0.32 | 0.48 | 1.11% | 0.31% | 2.5% |
| 40 | 0.22 | 0.37 | 0.73% | 0.30% | 2.4% |
| 60 | 0.14 | 0.29 | 0.46% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.99 | 0.99 | 0.97 | 0.93 | 0.87 | 0.87 | 0.87 | 0.83 | 0.84 | 0.85 | 0.82 | 0.83 | 0.80 | 0.81 | 0.84 | 0.81 | 0.81 | 0.81 | 0.80 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.46 | 0.12 | -0.14 | 0.12 | -0.14 | 0.12 | -0.14 |
| 2014 | 1.78 | 1.34 | 1.09 | 1.34 | 1.09 | 1.34 | 1.09 |
| 2015 | 0.87 | 0.74 | 0.54 | 0.74 | 0.54 | 0.74 | 0.54 |
| 2016 | 1.04 | 1.37 | 1.17 | 1.37 | 1.17 | 1.37 | 1.17 |
| 2017 | -0.16 | -1.74 | -1.94 | -1.74 | -1.94 | -1.74 | -1.94 |
| 2018 | 1.41 | 0.99 | 0.77 | 0.99 | 0.77 | 0.99 | 0.77 |
| 2019 | 0.85 | 1.10 | 0.95 | 1.10 | 0.95 | 1.10 | 0.95 |
| 2020 | 1.17 | 1.34 | 1.14 | 1.34 | 1.14 | 1.34 | 1.14 |
| 2021 | 1.43 | 0.69 | 0.51 | 0.69 | 0.51 | 0.69 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 23% of the gross P&L (20% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.05% against 2.29%).
- Against the market: long side 1.50% a year (Sharpe 0.35), short side 0.82% (Sharpe 0.15; positive = its names lagged the market); long share 65%. Raw: long 8.17%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.99% | 0.49 | 0.18 |
| mid | 19% | 0.44% | 0.20 | 0.23 |
| high | 38% | 0.86% | 0.39 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.371% | 16.2% | 1616 |
| ENDP@2004-01-02 | ENDP | 0.354% | 15.5% | 1657 |
| WPI@2004-01-02 |  | -0.224% | -9.8% | 1825 |
| BAX@2004-01-02 | BAX | 0.209% | 9.1% | 2226 |
| HTWR@2009-02-25 |  | 0.185% | 8.1% | 820 |
| ABT@2004-01-02 | ABT | -0.180% | -7.8% | 2226 |
| CYBX@2004-01-02 | LIVN | 0.174% | 7.6% | 2226 |
| TNDM@2013-11-14 | TNDM | -0.172% | -7.5% | 903 |
| SUPN@2012-05-01 | SUPN | -0.162% | -7.1% | 1638 |
| HYH@2014-11-03 | AVNS | -0.155% | -6.8% | 1552 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02874 | -60.0% | 1.7242% | 7.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02860 | -54.0% | 1.5445% | 6.8% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.03553 | 40.8% | -1.4497% | -6.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02432 | -51.5% | 1.2517% | 5.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.01958 | -57.8% | 1.1314% | 4.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02281 | 46.8% | -1.0674% | -4.7% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.01967 | 49.8% | -0.9804% | -4.3% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02670 | -33.3% | 0.8881% | 3.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01978 | -44.4% | 0.8788% | 3.8% |  |
| 2021-01-25 | NABI@2004-01-02 | VXRT | -0.02031 | 40.8% | -0.8276% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.30 | 0.82 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **26,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
