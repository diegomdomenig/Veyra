# r2_al23_rec_event_surge__flag1_m7

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 7 months (147 sessions); x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 21% / 28% |
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0098 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 2.16% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 1.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.65 |
| residual Sharpe after momentum and reversal | 0.70 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.52 |
| rank IC x 100 | 0.98 | 0.23 |
| IC t-stat | 4.26 | 1.53 |
| P&L t-stat, gross, unsmoothed | 2.45 | 2.03 |
| Sharpe, gross, best-net half-life | 0.77 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.52 |
| best-net half-life | 2 | 0 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.70** | 0.10 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.77 | 0.70 | 0.10 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.05 | 0.01 | -0.00 | -0.04 | 0.11 | -0.05 | 0.06 | 0.02 | -0.04 | -0.08 | -0.04 | -0.08 | 0.00 | 0.03 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.77 | 2.13% | 0.44% | 3.5% |
| 2 | 0.60 | 0.77 | 2.16% | 0.40% | 3.1% |
| 5 | 0.57 | 0.73 | 2.09% | 0.37% | 2.9% |
| 10 | 0.53 | 0.69 | 1.96% | 0.35% | 2.8% |
| 20 | 0.46 | 0.61 | 1.66% | 0.33% | 2.6% |
| 40 | 0.31 | 0.46 | 1.08% | 0.31% | 2.4% |
| 60 | 0.20 | 0.35 | 0.69% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.99 | 1.01 | 1.03 | 1.01 | 0.98 | 0.97 | 0.93 | 0.94 | 0.94 | 0.91 | 0.89 | 0.88 | 0.88 | 0.88 | 0.90 | 0.88 | 0.85 | 0.88 | 0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.47 | 0.57 | 0.32 | 0.57 | 0.32 | 0.54 | 0.30 |
| 2014 | 1.85 | 1.91 | 1.63 | 1.91 | 1.63 | 1.98 | 1.72 |
| 2015 | 1.10 | 1.48 | 1.29 | 1.48 | 1.29 | 1.41 | 1.22 |
| 2016 | 1.07 | 1.51 | 1.31 | 1.51 | 1.31 | 1.29 | 1.10 |
| 2017 | -0.17 | -1.78 | -1.99 | -1.78 | -1.99 | -1.95 | -2.15 |
| 2018 | 1.43 | 0.75 | 0.51 | 0.75 | 0.51 | 0.77 | 0.56 |
| 2019 | 0.26 | 1.28 | 1.13 | 1.28 | 1.13 | 1.55 | 1.41 |
| 2020 | 1.22 | 1.22 | 1.03 | 1.22 | 1.03 | 1.07 | 0.90 |
| 2021 | 1.51 | 0.46 | 0.29 | 0.46 | 0.29 | 0.53 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 19% of the gross P&L (21% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.48% against 2.80%).
- Against the market: long side 1.51% a year (Sharpe 0.35), short side 1.30% (Sharpe 0.24; positive = its names lagged the market); long share 54%. Raw: long 8.19%, short -5.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.98% | 0.50 | 0.18 |
| mid | 23% | 0.66% | 0.29 | 0.23 |
| high | 41% | 1.16% | 0.49 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.456% | 16.3% | 1676 |
| RDYN@2006-06-28 | CSII | 0.392% | 14.0% | 1616 |
| VRX@2004-01-02 | BHC | 0.243% | 8.7% | 2245 |
| ABT@2004-01-02 | ABT | -0.218% | -7.8% | 2245 |
| TNDM@2013-11-14 | TNDM | -0.211% | -7.6% | 903 |
| NABI@2004-01-02 | VXRT | -0.198% | -7.1% | 316 |
| WPI@2004-01-02 |  | -0.177% | -6.3% | 1844 |
| HTWR@2009-02-25 |  | 0.168% | 6.0% | 820 |
| COO@2004-01-02 | COO | 0.167% | 6.0% | 2245 |
| LCI@2004-01-02 | LCI | 0.164% | 5.9% | 1639 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03209 | -60.0% | 1.9254% | 6.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03001 | -54.0% | 1.6208% | 5.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02755 | -51.5% | 1.4176% | 5.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.02387 | -57.8% | 1.3791% | 4.9% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.02398 | 49.8% | -1.1950% | -4.3% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02275 | 46.8% | -1.0643% | -3.8% |  |
| 2021-01-25 | NABI@2004-01-02 | VXRT | -0.02590 | 40.8% | -1.0556% | -3.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02113 | -44.4% | 0.9387% | 3.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02790 | -33.3% | 0.9279% | 3.3% |  |
| 2021-01-29 | NABI@2004-01-02 | VXRT | -0.02599 | 34.3% | -0.8914% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.25 | 0.83 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **26,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
