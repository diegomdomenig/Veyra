# dx_llm_rf_specific__h63_rank

New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs the LLM reads as specific to the firm and already happened), held h sessions [h=63, rank].

Family D, catalogue idea TX11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year | 0.65% / -0.96% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.02 | 0.00 | -0.01 | -0.06 | 0.05 | -0.05 | 0.03 | 0.04 | 0.05 | -0.05 | -0.03 | -0.03 | 0.02 | 0.02 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.24 | -1.82% | 1.05% | 8.3% |
| 2 | -0.62 | -0.15 | -1.32% | 0.75% | 5.9% |
| 5 | -0.58 | -0.16 | -1.21% | 0.63% | 5.0% |
| 10 | -0.58 | -0.17 | -1.13% | 0.54% | 4.3% |
| 20 | -0.65 | -0.24 | -1.11% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.27 | 0.23 | 0.26 | 0.24 | 0.23 | 0.28 | 0.32 | 0.36 | 0.34 | 0.34 | 0.31 | 0.30 | 0.31 | 0.34 | 0.36 | 0.37 | 0.37 | 0.41 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | 0.64 | 0.16 |
| 2013 | 0.19 | -1.39 | -1.82 |
| 2014 | 0.43 | 0.07 | -0.37 |
| 2015 | 0.79 | -0.70 | -1.06 |
| 2016 | -0.03 | -0.29 | -0.64 |
| 2017 | -0.55 | -0.79 | -1.18 |
| 2018 | 0.98 | 0.94 | 0.55 |
| 2019 | 0.36 | 0.14 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.21 | 0.16 |
