# dx_unfilled_gap_drift__h42_rank

Linearly decayed H-session mean of z(overnight gap) x unfilled share x abnormal dollar volume [H=42, rank].

Family D, catalogue idea P5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | -0.36 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.61% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | -0.20% / -0.58% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.19 | 0.11 | 0.03 | 0.04 | -0.00 | 0.70 | 0.09 | 0.23 | 0.14 | -0.23 | -0.23 | -0.25 | -0.20 | 0.13 | 0.58 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | -0.36 | -2.65% | 1.74% | 13.8% |
| 2 | -1.18 | -0.48 | -2.17% | 1.04% | 8.3% |
| 5 | -1.06 | -0.50 | -2.02% | 0.83% | 6.6% |
| 10 | -0.91 | -0.45 | -1.84% | 0.69% | 5.5% |
| 20 | -0.72 | -0.36 | -1.61% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.11 | 0.11 | 0.09 | 0.08 | 0.09 | 0.13 | 0.11 | 0.13 | 0.14 | 0.18 | 0.18 | 0.22 | 0.19 | 0.18 | 0.12 | 0.11 | 0.12 | 0.12 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | -1.86 | -2.25 |
| 2013 | 0.23 | 0.04 | -0.35 |
| 2014 | 0.18 | 0.34 | -0.07 |
| 2015 | 0.95 | 1.20 | 0.88 |
| 2016 | -0.54 | -2.55 | -2.91 |
| 2017 | 0.16 | 0.80 | 0.42 |
| 2018 | 0.12 | 0.14 | -0.21 |
| 2019 | -0.42 | -1.02 | -1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.08 | -0.06 |
