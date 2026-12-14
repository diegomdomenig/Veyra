# dx_legal_shock_drift__h80_z

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=80, z].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year | -0.24% / 1.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.02 | 0.05 | -0.03 | -0.13 | 0.19 | 0.08 | 0.03 | 0.02 | -0.00 | -0.11 | -0.04 | -0.11 | 0.06 | 0.09 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.21 | -0.15% | 0.80% | 6.3% |
| 2 | -0.06 | 0.15 | -0.25% | 0.59% | 4.7% |
| 5 | -0.15 | 0.04 | -0.61% | 0.52% | 4.2% |
| 10 | -0.20 | -0.01 | -0.78% | 0.48% | 3.8% |
| 20 | -0.22 | -0.04 | -0.84% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.37 | -0.34 | -0.31 | -0.32 | -0.30 | -0.27 | -0.30 | -0.28 | -0.27 | -0.28 | -0.28 | -0.26 | -0.25 | -0.28 | -0.29 | -0.28 | -0.29 | -0.30 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.57 | -1.62 | -1.88 |
| 2013 | -0.97 | 0.17 | -0.08 |
| 2014 | 0.00 | 0.48 | 0.25 |
| 2015 | -1.40 | 0.80 | 0.57 |
| 2016 | 0.16 | 0.44 | 0.18 |
| 2017 | -0.42 | -0.09 | -0.37 |
| 2018 | 0.56 | 0.69 | 0.42 |
| 2019 | 0.27 | 0.82 | 0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.63 | -0.63 | -0.24 |
