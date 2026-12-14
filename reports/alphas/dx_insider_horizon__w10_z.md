# dx_insider_horizon__w10_z

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=10, z].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **0.00** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | 0.11% / 0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.11 | -0.01 | -0.04 | -0.01 | 0.02 | -0.45 | 0.00 | -0.28 | -0.08 | 0.10 | 0.19 | 0.13 | 0.15 | -0.13 | 0.26 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.77 | -1.83% | 3.37% | 26.7% |
| 2 | -0.50 | 0.44 | -1.18% | 1.97% | 15.6% |
| 5 | -0.27 | 0.51 | -0.55% | 1.35% | 10.7% |
| 10 | -0.10 | 0.51 | -0.19% | 0.92% | 7.3% |
| 20 | 0.00 | 0.48 | 0.01% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.18 | 0.17 | 0.20 | 0.17 | 0.19 | 0.06 | 0.06 | 0.00 | 0.26 | 0.28 | 0.21 | 0.17 | 0.08 | 0.19 | 0.18 | 0.20 | 0.39 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | 1.59 | 1.10 |
| 2013 | 0.73 | 0.42 | -0.26 |
| 2014 | 0.33 | 0.42 | -0.15 |
| 2015 | 0.11 | -0.17 | -0.59 |
| 2016 | -0.21 | 0.64 | 0.18 |
| 2017 | 0.49 | 0.11 | -0.46 |
| 2018 | -0.26 | -1.35 | -1.85 |
| 2019 | 0.12 | 1.73 | 1.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.30 | 0.16 |
