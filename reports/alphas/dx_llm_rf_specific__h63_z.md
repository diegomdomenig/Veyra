# dx_llm_rf_specific__h63_z

New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs the LLM reads as specific to the firm and already happened), held h sessions [h=63, z].

Family D, catalogue idea TX11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 0.75% / -1.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.01 | 0.01 | -0.01 | -0.07 | 0.05 | -0.05 | 0.02 | 0.05 | 0.05 | -0.06 | -0.02 | -0.02 | 0.01 | 0.02 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.28 | -1.93% | 1.06% | 8.4% |
| 2 | -0.64 | -0.19 | -1.42% | 0.75% | 6.0% |
| 5 | -0.60 | -0.18 | -1.28% | 0.63% | 5.0% |
| 10 | -0.57 | -0.17 | -1.15% | 0.55% | 4.3% |
| 20 | -0.59 | -0.20 | -1.07% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.27 | 0.22 | 0.27 | 0.24 | 0.23 | 0.28 | 0.32 | 0.36 | 0.33 | 0.33 | 0.29 | 0.29 | 0.29 | 0.32 | 0.35 | 0.36 | 0.37 | 0.41 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.44 | 0.51 | 0.06 |
| 2013 | 0.12 | -1.93 | -2.35 |
| 2014 | 0.37 | 0.22 | -0.21 |
| 2015 | 0.82 | -0.55 | -0.90 |
| 2016 | 0.02 | -0.24 | -0.58 |
| 2017 | -0.53 | -0.72 | -1.11 |
| 2018 | 1.03 | 1.04 | 0.66 |
| 2019 | 0.40 | 0.19 | -0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.19 | 0.19 |
