# dx_llm_rf_specific

New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs the LLM reads as specific to the firm and already happened), held h sessions [h=126, rank].

Family D, catalogue idea TX11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.29 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.60% / -1.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.06 | 0.04 | 0.01 | -0.12 | -0.06 | -0.04 | -0.00 | 0.06 | 0.11 | -0.01 | 0.04 | 0.01 | -0.04 | 0.04 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.46 | -1.70% | 0.72% | 5.7% |
| 2 | -0.94 | -0.43 | -1.48% | 0.55% | 4.4% |
| 5 | -0.85 | -0.38 | -1.33% | 0.48% | 3.8% |
| 10 | -0.77 | -0.34 | -1.19% | 0.43% | 3.4% |
| 20 | -0.82 | -0.38 | -1.18% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.17 | 0.17 | 0.14 | 0.15 | 0.18 | 0.19 | 0.20 | 0.20 | 0.18 | 0.20 | 0.19 | 0.20 | 0.20 | 0.23 | 0.24 | 0.21 | 0.23 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 0.14 | -0.42 |
| 2013 | 0.17 | -0.13 | -0.57 |
| 2014 | 0.41 | 0.24 | -0.20 |
| 2015 | 0.54 | 0.09 | -0.33 |
| 2016 | -0.09 | -0.59 | -0.97 |
| 2017 | -0.39 | -1.01 | -1.44 |
| 2018 | 0.67 | -0.27 | -0.68 |
| 2019 | -0.36 | -1.17 | -1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.23 | 0.07 |
