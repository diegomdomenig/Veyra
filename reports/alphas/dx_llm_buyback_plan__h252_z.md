# dx_llm_buyback_plan__h252_z

Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short suspensions, held h sessions or until the next filing states a plan [h=252, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -1.31 |
| IC t-stat (Newey-West, 10 lags) | -3.87 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.81% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.12 | 0.07 | -0.00 | -0.08 | 0.02 | 0.04 | 0.05 | -0.00 | 0.00 | -0.00 | 0.15 | 0.01 | -0.01 | 0.06 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.16 | -0.49% | 0.49% | 3.9% |
| 2 | -0.30 | 0.12 | -0.46% | 0.40% | 3.2% |
| 5 | -0.29 | 0.10 | -0.46% | 0.37% | 2.9% |
| 10 | -0.27 | 0.10 | -0.43% | 0.35% | 2.7% |
| 20 | -0.23 | 0.13 | -0.36% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.51 | -0.49 | -0.51 | -0.50 | -0.49 | -0.50 | -0.53 | -0.52 | -0.51 | -0.56 | -0.55 | -0.56 | -0.56 | -0.55 | -0.54 | -0.59 | -0.56 | -0.56 | -0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.60 | 0.76 | 0.42 |
| 2013 | -0.88 | -1.11 | -1.52 |
| 2014 | -0.51 | 0.48 | 0.04 |
| 2015 | -1.12 | 0.18 | -0.18 |
| 2016 | 0.38 | -0.84 | -1.17 |
| 2017 | -0.55 | 0.84 | 0.48 |
| 2018 | -0.51 | -0.20 | -0.59 |
| 2019 | 0.02 | 0.69 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.55 | -0.48 | -0.37 |
