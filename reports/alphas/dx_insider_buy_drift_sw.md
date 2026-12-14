# dx_insider_buy_drift_sw

IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=40, rank].

Family D, catalogue idea IN1x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.50 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0114 / 2.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | -0.34% / 0.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.08 | -0.06 | -0.02 | 0.07 | -0.31 | -0.06 | -0.09 | 0.00 | 0.10 | 0.17 | 0.06 | 0.20 | -0.06 | 0.14 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.33 | -0.60% | 1.24% | 9.9% |
| 2 | -0.15 | 0.28 | -0.38% | 0.87% | 6.9% |
| 5 | -0.10 | 0.27 | -0.26% | 0.70% | 5.6% |
| 10 | -0.07 | 0.27 | -0.16% | 0.58% | 4.6% |
| 20 | -0.06 | 0.24 | -0.15% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.62 | 0.62 | 0.60 | 0.55 | 0.57 | 0.62 | 0.63 | 0.66 | 0.67 | 0.73 | 0.67 | 0.77 | 0.77 | 0.78 | 0.77 | 0.75 | 0.79 | 0.76 | 0.80 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.40 | -1.68 | -2.00 |
| 2013 | 0.68 | 2.03 | 1.70 |
| 2014 | 0.89 | 0.14 | -0.20 |
| 2015 | 0.59 | -0.84 | -1.12 |
| 2016 | -0.06 | 1.39 | 1.10 |
| 2017 | 0.69 | 0.50 | 0.21 |
| 2018 | 0.32 | -0.67 | -0.98 |
| 2019 | 0.61 | 1.16 | 0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.59 | 0.60 |
