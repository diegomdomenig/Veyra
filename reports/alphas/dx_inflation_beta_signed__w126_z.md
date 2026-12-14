# dx_inflation_beta_signed__w126_z

126-session beta of the SIC2-relative return on a breakeven proxy (TIP minus IEF ETF return) x the sign of minus the 63-session SPY-TLT correlation [w=126, z].

Family D, catalogue idea R9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.10 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, best half-life | -0.53 |
| **Sharpe, net of 5 bps/side** | **-0.84** |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -2.56% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | -0.76% / -0.86% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.33 | -0.17 | 0.04 | -0.10 | -0.07 | -0.37 | -0.08 | -0.26 | 0.05 | 0.09 | 0.23 | 0.24 | 0.25 | -0.15 | 0.33 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.63 | -3.74% | 1.50% | 11.9% |
| 2 | -0.91 | -0.55 | -2.82% | 0.87% | 6.9% |
| 5 | -0.84 | -0.53 | -2.56% | 0.70% | 5.5% |
| 10 | -0.92 | -0.63 | -2.77% | 0.62% | 4.9% |
| 20 | -0.94 | -0.69 | -2.81% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.29 | -0.32 | -0.31 | -0.28 | -0.32 | -0.30 | -0.33 | -0.30 | -0.31 | -0.33 | -0.34 | -0.33 | -0.31 | -0.37 | -0.37 | -0.38 | -0.40 | -0.35 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.48 | -0.82 | -1.09 |
| 2013 | 0.38 | 1.36 | 0.46 |
| 2014 | -0.23 | -0.54 | -0.92 |
| 2015 | -0.74 | -0.63 | -0.83 |
| 2016 | 0.01 | -0.05 | -0.37 |
| 2017 | -0.63 | -1.12 | -1.42 |
| 2018 | -0.45 | -0.96 | -1.34 |
| 2019 | -0.25 | -1.03 | -1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.39 | -0.22 |
