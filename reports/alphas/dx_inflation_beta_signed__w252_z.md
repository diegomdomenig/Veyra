# dx_inflation_beta_signed__w252_z

252-session beta of the SIC2-relative return on a breakeven proxy (TIP minus IEF ETF return) x the sign of minus the 63-session SPY-TLT correlation [w=252, z].

Family D, catalogue idea R9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.56 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, best half-life | -0.59 |
| **Sharpe, net of 5 bps/side** | **-0.86** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -2.71% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year | -0.86% / -1.00% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.28 | -0.17 | 0.05 | -0.11 | -0.10 | -0.43 | -0.09 | -0.33 | 0.11 | 0.12 | 0.28 | 0.25 | 0.31 | -0.18 | 0.38 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.62 | -3.38% | 1.14% | 9.1% |
| 2 | -0.90 | -0.60 | -2.85% | 0.71% | 5.6% |
| 5 | -0.86 | -0.59 | -2.71% | 0.59% | 4.7% |
| 10 | -0.93 | -0.68 | -2.94% | 0.54% | 4.3% |
| 20 | -0.87 | -0.64 | -2.71% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.36 | -0.38 | -0.40 | -0.35 | -0.40 | -0.41 | -0.43 | -0.41 | -0.39 | -0.41 | -0.41 | -0.40 | -0.39 | -0.41 | -0.38 | -0.39 | -0.41 | -0.38 | -0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.46 | -1.25 | -1.52 |
| 2013 | 0.47 | 1.49 | 0.69 |
| 2014 | -0.34 | -0.82 | -1.15 |
| 2015 | -0.88 | -0.43 | -0.60 |
| 2016 | 0.11 | 0.70 | 0.43 |
| 2017 | -0.84 | -1.69 | -1.91 |
| 2018 | -0.72 | -1.41 | -1.72 |
| 2019 | -0.34 | -1.60 | -1.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.56 | -0.38 |
