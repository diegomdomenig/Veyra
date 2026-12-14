# dx_llm_buyback_plan__h126_z

Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short suspensions, held h sessions or until the next filing states a plan [h=126, z].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -1.27 |
| IC t-stat (Newey-West, 10 lags) | -3.74 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.88% / -0.65% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.14 | 0.07 | -0.01 | -0.07 | 0.01 | 0.03 | 0.04 | 0.02 | 0.02 | 0.01 | 0.16 | 0.02 | -0.01 | 0.06 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.24 | -0.40% | 0.55% | 4.3% |
| 2 | -0.24 | 0.18 | -0.38% | 0.43% | 3.5% |
| 5 | -0.23 | 0.16 | -0.38% | 0.40% | 3.2% |
| 10 | -0.22 | 0.16 | -0.36% | 0.37% | 2.9% |
| 20 | -0.20 | 0.16 | -0.33% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.54 | -0.53 | -0.55 | -0.54 | -0.51 | -0.50 | -0.53 | -0.54 | -0.53 | -0.56 | -0.55 | -0.56 | -0.56 | -0.54 | -0.53 | -0.58 | -0.56 | -0.56 | -0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.46 | 0.78 | 0.44 |
| 2013 | -0.82 | -0.98 | -1.41 |
| 2014 | -0.70 | 0.45 | -0.00 |
| 2015 | -1.20 | 0.14 | -0.21 |
| 2016 | 0.27 | -0.35 | -0.68 |
| 2017 | -0.47 | 1.32 | 0.95 |
| 2018 | -0.55 | -0.90 | -1.29 |
| 2019 | 0.04 | 0.44 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.63 | -0.52 | -0.32 |
