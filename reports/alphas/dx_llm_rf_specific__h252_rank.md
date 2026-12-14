# dx_llm_rf_specific__h252_rank

New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs the LLM reads as specific to the firm and already happened), held h sessions [h=252, rank].

Family D, catalogue idea TX11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.02 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, best half-life | -0.72 |
| **Sharpe, net of 5 bps/side** | **-1.16** |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.14% / -0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.14 | 0.06 | -0.03 | -0.22 | -0.23 | -0.01 | -0.14 | 0.13 | 0.17 | 0.05 | 0.27 | 0.09 | -0.15 | 0.17 | -1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.70 | -1.50% | 0.38% | 3.0% |
| 2 | -1.16 | -0.72 | -1.45% | 0.31% | 2.4% |
| 5 | -1.19 | -0.76 | -1.48% | 0.28% | 2.2% |
| 10 | -1.22 | -0.81 | -1.52% | 0.27% | 2.2% |
| 20 | -1.26 | -0.84 | -1.55% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.16 | -0.16 | -0.15 | -0.16 | -0.16 | -0.16 | -0.17 | -0.16 | -0.17 | -0.18 | -0.16 | -0.17 | -0.16 | -0.16 | -0.16 | -0.17 | -0.19 | -0.17 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 0.34 | -0.26 |
| 2013 | -0.02 | -1.59 | -2.03 |
| 2014 | -0.29 | -0.14 | -0.55 |
| 2015 | -0.40 | -1.75 | -2.17 |
| 2016 | -0.04 | 0.66 | 0.28 |
| 2017 | -0.36 | -0.77 | -1.22 |
| 2018 | -0.13 | -0.64 | -1.06 |
| 2019 | -0.26 | -2.19 | -2.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.13 | -0.25 |
