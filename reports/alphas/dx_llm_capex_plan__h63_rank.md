# dx_llm_capex_plan__h63_rank

Stated capital-spending plans (MD&A, LLM read -2..2): short planned increases, held h sessions or until the next filing states a plan [h=63, rank].

Family D, catalogue idea TX9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0089 / -3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.23% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | 0.03 | -0.01 | -0.01 | -0.03 | -0.18 | -0.01 | -0.21 | 0.00 | 0.12 | 0.16 | -0.08 | 0.13 | -0.14 | 0.11 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.10 | -0.82% | 0.71% | 5.6% |
| 2 | -0.52 | -0.00 | -0.76% | 0.51% | 4.0% |
| 5 | -0.47 | -0.01 | -0.68% | 0.43% | 3.4% |
| 10 | -0.41 | 0.02 | -0.59% | 0.37% | 3.0% |
| 20 | -0.37 | 0.03 | -0.55% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.11 | 0.12 | 0.08 | 0.09 | 0.06 | 0.03 | 0.04 | 0.01 | 0.01 | 0.02 | 0.03 | 0.02 | 0.04 | 0.05 | 0.03 | 0.02 | 0.04 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | -0.00 | -0.37 |
| 2013 | 0.31 | 0.37 | -0.09 |
| 2014 | 0.33 | 1.00 | 0.54 |
| 2015 | -0.06 | -1.58 | -1.98 |
| 2016 | -0.11 | 1.31 | 0.97 |
| 2017 | -0.14 | -0.83 | -1.28 |
| 2018 | 0.26 | -0.33 | -0.79 |
| 2019 | 0.05 | 0.11 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.11 | -0.05 |
