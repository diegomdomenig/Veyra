# r2_pm6_id_mom_term__large

Main, only the more liquid half of the universe.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 1.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.06 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.01 |
| residual Sharpe after momentum and reversal | 0.36 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.09 |
| rank IC x 100 | 0.49 | 0.52 |
| IC t-stat | 4.37 | 3.31 |
| P&L t-stat, gross, unsmoothed | 1.63 | 0.02 |
| Sharpe, gross, best-net half-life | 0.46 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.76 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.36** | 0.80 | -0.01 | 0.83 |
| unsmoothed (h0) | 0.49 | 0.36 | 0.80 | -0.01 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.11 | 0.06 | -0.09 | -0.07 | 0.82 | -0.02 | 0.45 | 0.15 | -0.36 | -0.36 | -0.26 | -0.26 | 0.28 | 0.76 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.49 | 0.40% | 1.28% | 10.2% |
| 2 | 0.27 | 0.49 | 1.05% | 0.63% | 5.0% |
| 5 | 0.30 | 0.49 | 1.19% | 0.47% | 3.7% |
| 10 | 0.31 | 0.47 | 1.20% | 0.39% | 3.1% |
| 20 | 0.30 | 0.46 | 1.16% | 0.33% | 2.6% |
| 40 | 0.30 | 0.45 | 1.12% | 0.30% | 2.4% |
| 60 | 0.31 | 0.46 | 1.15% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.48 | 0.50 | 0.51 | 0.51 | 0.50 | 0.50 | 0.51 | 0.49 | 0.47 | 0.47 | 0.47 | 0.44 | 0.46 | 0.45 | 0.44 | 0.45 | 0.46 | 0.44 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 0.99 | 0.52 | 0.99 | 0.52 | 1.11 | 0.93 |
| 2013 | 0.47 | 1.37 | 0.76 | 1.37 | 0.76 | 1.30 | 1.08 |
| 2014 | 0.36 | 0.85 | 0.21 | 0.85 | 0.21 | 0.53 | 0.28 |
| 2015 | 1.12 | 1.47 | 1.09 | 1.47 | 1.09 | 1.51 | 1.37 |
| 2016 | -0.08 | -0.32 | -0.83 | -0.32 | -0.83 | -0.43 | -0.59 |
| 2017 | 0.20 | 0.99 | 0.45 | 0.99 | 0.45 | 0.89 | 0.68 |
| 2018 | 0.80 | 0.98 | 0.57 | 0.98 | 0.57 | 0.43 | 0.27 |
| 2019 | 0.30 | 0.01 | -0.36 | 0.01 | -0.36 | -0.30 | -0.43 |
| 2020 | 0.71 | 0.14 | -0.09 | 0.14 | -0.09 | 0.82 | 0.71 |
| 2021 | 0.39 | -0.25 | -0.62 | -0.25 | -0.62 | -0.36 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -53% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.89% against 1.94%).
- Against the market: long side 0.83% a year (Sharpe 0.27), short side 1.07% (Sharpe 0.48; positive = its names lagged the market); long share 43%. Raw: long 8.70%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 52% | 1.00% | 0.62 | 0.34 |
| high | 48% | 0.93% | 0.33 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.080% | -4.1% | 524 |
| ENPH@2012-03-30 | ENPH | 0.068% | 3.5% | 653 |
| AMC@2013-12-18 | AMC | -0.058% | -3.0% | 559 |
| LL@2007-11-09 | LL | 0.056% | 2.9% | 1027 |
| CVNA@2017-04-28 | CVNA | 0.056% | 2.9% | 889 |
| SIVB@2004-01-02 | SIVB | 0.052% | 2.7% | 2311 |
| VRX@2004-01-02 | BHC | -0.050% | -2.6% | 2517 |
| ARIA@2004-01-02 |  | 0.050% | 2.6% | 1119 |
| NVAX@2004-01-02 | NVAX | -0.049% | -2.5% | 906 |
| APA@2004-01-02 | APA | -0.048% | -2.5% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00404 | 69.2% | 0.2797% | 1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00282 | 97.6% | -0.2751% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00160 | 140.1% | 0.2244% | 1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00236 | 85.8% | -0.2028% | -1.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00404 | 46.8% | -0.1890% | -1.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00204 | -86.4% | 0.1763% | 0.9% | yes |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.00359 | -49.1% | 0.1763% | 0.9% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.00471 | 37.3% | -0.1759% | -0.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00304 | -57.8% | 0.1755% | 0.9% |  |
| 2018-02-22 | MIC@2004-12-16 | MIC | -0.00423 | -41.2% | 0.1744% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.55 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **4,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
