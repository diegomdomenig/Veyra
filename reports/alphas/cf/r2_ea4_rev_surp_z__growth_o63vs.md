# r2_ea4_rev_surp_z__growth_o63vs

EA4 __own63_vs on fast growers only (year-on-year revenue growth at least 15%).

Family EA, catalogue idea EA4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 9% / -35% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 2.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.56 |
| residual Sharpe after momentum and reversal | 0.39 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.56 |
| rank IC x 100 | 0.35 | 0.44 |
| IC t-stat | 2.36 | 2.74 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.76 |
| Sharpe, gross, best-net half-life | 0.43 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.11 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.39** | 0.07 | 0.00 | 0.04 |
| unsmoothed (h0) | 0.43 | 0.39 | 0.07 | 0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.04 | -0.07 | 0.11 | -0.02 | -0.17 | 0.18 | 0.05 | 0.08 | 0.12 | -0.06 | -0.12 | 0.02 | -0.09 | 0.04 | 0.11 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.43 | -0.38% | 0.93% | 7.4% |
| 2 | -0.37 | 0.16 | -0.65% | 0.68% | 5.4% |
| 5 | -0.46 | 0.02 | -0.81% | 0.59% | 4.7% |
| 10 | -0.55 | -0.10 | -0.96% | 0.53% | 4.2% |
| 20 | -0.57 | -0.15 | -0.99% | 0.48% | 3.8% |
| 40 | -0.47 | -0.08 | -0.81% | 0.43% | 3.4% |
| 60 | -0.42 | -0.05 | -0.73% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.30 | 0.27 | 0.27 | 0.29 | 0.31 | 0.27 | 0.27 | 0.27 | 0.26 | 0.27 | 0.26 | 0.21 | 0.24 | 0.20 | 0.22 | 0.23 | 0.21 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.53 | 0.68 | 0.03 | 0.68 | 0.03 | 0.68 | 0.03 |
| 2023 | 0.17 | 0.20 | -0.43 | 0.20 | -0.43 | 0.20 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: 45% of the gross P&L (9% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.79% against 0.80%).
- Against the market: long side -0.14% a year (Sharpe -0.07), short side 0.92% (Sharpe 0.53; positive = its names lagged the market); long share -19%. Raw: long 0.76%, short 0.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 0.99% | 0.96 | 0.30 |
| mid | 10% | 0.08% | 0.07 | 0.35 |
| high | -34% | -0.27% | -0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TNK@2007-12-13 | TNK | 0.182% | 22.6% | 411 |
| VST@2017-05-10 | VST | -0.175% | -21.8% | 286 |
| U@2020-09-18 | U | -0.168% | -20.9% | 356 |
| SBNY@2004-03-23 |  | 0.164% | 20.4% | 313 |
| RBC@2004-01-02 | RRX | -0.151% | -18.8% | 165 |
| PRTA@2012-12-21 | PRTA | 0.138% | 17.2% | 353 |
| NEOG@2004-01-02 | NEOG | -0.134% | -16.7% | 229 |
| APLS@2017-11-09 | APLS | -0.131% | -16.3% | 287 |
| RMBS@2004-01-02 | RMBS | -0.130% | -16.1% | 326 |
| MAXN@2020-08-27 | MAXN | 0.127% | 15.8% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00142 | 135.8% | 0.1924% | 12.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00305 | 53.7% | -0.1638% | -10.3% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00344 | -45.6% | -0.1567% | -9.8% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | -0.00298 | -47.9% | 0.1425% | 8.9% |  |
| 2023-12-13 | ACAD@2004-05-27 | ACAD | 0.00377 | 34.5% | 0.1301% | 8.1% |  |
| 2023-07-17 | APLS@2017-11-09 | APLS | 0.00336 | -37.9% | -0.1275% | -8.0% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | -0.00300 | -40.2% | 0.1206% | 7.5% |  |
| 2023-06-29 | GBX@2004-01-02 | GBX | 0.00371 | 31.8% | 0.1181% | 7.4% |  |
| 2023-10-02 | ARMK@2013-12-12 | ARMK | 0.00413 | -27.9% | -0.1153% | -7.2% |  |
| 2023-04-27 | AZPN@2004-01-02 | AZPN | -0.00456 | -24.5% | 0.1119% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.29 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **2,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
