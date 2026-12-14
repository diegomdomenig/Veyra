# dx_inflation_beta_signed__w126_rank

126-session beta of the SIC2-relative return on a breakeven proxy (TIP minus IEF ETF return) x the sign of minus the 63-session SPY-TLT correlation [w=126, rank].

Family D, catalogue idea R9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.09 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.79 |
| Sharpe, gross, best half-life | -0.65 |
| **Sharpe, net of 5 bps/side** | **-1.04** |
| Sharpe, net, traded one session later | -1.06 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -2.46% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | -0.45% / -1.10% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.29 | -0.21 | 0.06 | -0.07 | -0.08 | -0.33 | -0.06 | -0.21 | 0.03 | 0.09 | 0.20 | 0.27 | 0.21 | -0.14 | 0.29 | -1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | -0.79 | -3.59% | 1.45% | 11.5% |
| 2 | -1.13 | -0.68 | -2.70% | 0.83% | 6.6% |
| 5 | -1.04 | -0.65 | -2.46% | 0.67% | 5.3% |
| 10 | -1.10 | -0.75 | -2.59% | 0.59% | 4.7% |
| 20 | -1.14 | -0.83 | -2.67% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.29 | -0.31 | -0.32 | -0.27 | -0.30 | -0.29 | -0.32 | -0.31 | -0.31 | -0.31 | -0.33 | -0.30 | -0.28 | -0.36 | -0.35 | -0.37 | -0.38 | -0.33 | -0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | -0.67 | -0.98 |
| 2013 | 0.29 | 1.04 | -0.00 |
| 2014 | -0.27 | -0.73 | -1.21 |
| 2015 | -1.05 | -0.72 | -1.01 |
| 2016 | -0.06 | -0.53 | -0.95 |
| 2017 | -0.44 | -0.81 | -1.18 |
| 2018 | -0.47 | -1.14 | -1.58 |
| 2019 | -0.24 | -1.22 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.44 | -0.32 |
