# dx_debt_maturity_wall

Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with TTM operating income / interest expense under c; 0 for the others with a maturity table [c=3, rank].

Family D, catalogue idea FN12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0065 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -1.29% / 1.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | 0.02 | -0.03 | 0.06 | 0.04 | 0.05 | -0.01 | 0.07 | -0.00 | -0.03 | -0.05 | -0.04 | -0.09 | 0.09 | 0.02 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.18 | -1.28% | 0.49% | 3.9% |
| 2 | -0.28 | -0.05 | -0.76% | 0.38% | 3.0% |
| 5 | -0.29 | -0.07 | -0.80% | 0.36% | 2.8% |
| 10 | -0.29 | -0.08 | -0.80% | 0.34% | 2.7% |
| 20 | -0.25 | -0.04 | -0.68% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.29 | -0.30 | -0.26 | -0.31 | -0.32 | -0.31 | -0.33 | -0.32 | -0.34 | -0.34 | -0.31 | -0.34 | -0.34 | -0.34 | -0.34 | -0.33 | -0.37 | -0.38 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.54 | -2.12 | -2.36 |
| 2013 | -0.43 | 0.64 | 0.35 |
| 2014 | 0.41 | -1.57 | -1.82 |
| 2015 | -0.96 | -1.12 | -1.30 |
| 2016 | 0.43 | 0.54 | 0.35 |
| 2017 | -0.48 | 3.13 | 2.93 |
| 2018 | 0.53 | -0.25 | -0.48 |
| 2019 | -1.49 | 0.34 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.35 | -0.30 |
