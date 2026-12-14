# dx_llm_rf_specific__h252_z

New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs the LLM reads as specific to the firm and already happened), held h sessions [h=252, z].

Family D, catalogue idea TX11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.41 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.61 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, best half-life | -0.58 |
| **Sharpe, net of 5 bps/side** | **-1.00** |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.10% / -0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.14 | 0.07 | -0.03 | -0.24 | -0.22 | -0.00 | -0.15 | 0.15 | 0.17 | 0.04 | 0.30 | 0.08 | -0.15 | 0.19 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.56 | -1.38% | 0.38% | 3.0% |
| 2 | -1.00 | -0.58 | -1.34% | 0.31% | 2.5% |
| 5 | -1.03 | -0.63 | -1.38% | 0.29% | 2.3% |
| 10 | -1.06 | -0.67 | -1.42% | 0.27% | 2.2% |
| 20 | -1.09 | -0.71 | -1.46% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.11 | -0.09 | -0.11 | -0.10 | -0.11 | -0.11 | -0.11 | -0.12 | -0.13 | -0.11 | -0.12 | -0.11 | -0.11 | -0.11 | -0.11 | -0.13 | -0.11 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 0.29 | -0.26 |
| 2013 | 0.05 | -1.85 | -2.25 |
| 2014 | -0.17 | 0.30 | -0.08 |
| 2015 | -0.21 | -1.14 | -1.53 |
| 2016 | -0.02 | 0.79 | 0.43 |
| 2017 | -0.37 | -0.94 | -1.37 |
| 2018 | -0.10 | -0.44 | -0.84 |
| 2019 | -0.26 | -2.07 | -2.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.07 | -0.21 |
