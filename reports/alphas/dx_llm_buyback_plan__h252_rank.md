# dx_llm_buyback_plan__h252_rank

Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short suspensions, held h sessions or until the next filing states a plan [h=252, rank].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -1.43 |
| IC t-stat (Newey-West, 10 lags) | -4.14 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.83% / -0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.13 | 0.08 | -0.01 | -0.09 | -0.01 | 0.03 | 0.03 | -0.00 | 0.01 | 0.00 | 0.18 | 0.02 | -0.03 | 0.06 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.08 | -0.60% | 0.47% | 3.8% |
| 2 | -0.38 | 0.05 | -0.56% | 0.39% | 3.1% |
| 5 | -0.37 | 0.04 | -0.55% | 0.36% | 2.8% |
| 10 | -0.35 | 0.04 | -0.52% | 0.34% | 2.7% |
| 20 | -0.29 | 0.08 | -0.44% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.55 | -0.52 | -0.53 | -0.54 | -0.52 | -0.53 | -0.56 | -0.56 | -0.54 | -0.59 | -0.58 | -0.59 | -0.59 | -0.57 | -0.56 | -0.60 | -0.57 | -0.58 | -0.61 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.49 | 0.56 | 0.21 |
| 2013 | -0.93 | -1.27 | -1.70 |
| 2014 | -0.61 | 0.25 | -0.22 |
| 2015 | -1.32 | 0.31 | -0.07 |
| 2016 | 0.26 | -0.72 | -1.07 |
| 2017 | -0.53 | 0.73 | 0.34 |
| 2018 | -0.48 | -0.38 | -0.79 |
| 2019 | 0.00 | 0.85 | 0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.51 | -0.41 |
