# dx_llm_rf_specific__h126_z

New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs the LLM reads as specific to the firm and already happened), held h sessions [h=126, z].

Family D, catalogue idea TX11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.66% / -1.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.08 | 0.05 | -0.00 | -0.15 | -0.09 | -0.03 | -0.04 | 0.07 | 0.12 | -0.01 | 0.10 | 0.02 | -0.06 | 0.06 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.42 | -1.69% | 0.73% | 5.8% |
| 2 | -0.85 | -0.38 | -1.44% | 0.56% | 4.4% |
| 5 | -0.75 | -0.32 | -1.27% | 0.49% | 3.9% |
| 10 | -0.66 | -0.25 | -1.09% | 0.43% | 3.4% |
| 20 | -0.63 | -0.23 | -0.99% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.16 | 0.17 | 0.15 | 0.17 | 0.20 | 0.20 | 0.21 | 0.20 | 0.18 | 0.21 | 0.20 | 0.20 | 0.21 | 0.25 | 0.25 | 0.23 | 0.24 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | -0.24 | -0.73 |
| 2013 | 0.12 | -0.61 | -1.01 |
| 2014 | 0.40 | 0.65 | 0.24 |
| 2015 | 0.67 | 0.38 | -0.00 |
| 2016 | -0.06 | -0.38 | -0.73 |
| 2017 | -0.40 | -0.58 | -0.99 |
| 2018 | 0.64 | -0.01 | -0.37 |
| 2019 | -0.30 | -1.13 | -1.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.21 | 0.12 |
