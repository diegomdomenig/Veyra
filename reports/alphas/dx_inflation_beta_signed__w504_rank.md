# dx_inflation_beta_signed__w504_rank

504-session beta of the SIC2-relative return on a breakeven proxy (TIP minus IEF ETF return) x the sign of minus the 63-session SPY-TLT correlation [w=504, rank].

Family D, catalogue idea R9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -1.90 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.69 |
| Sharpe, gross, best half-life | -0.59 |
| **Sharpe, net of 5 bps/side** | **-0.88** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -1.99% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | -0.27% / -1.06% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 85% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.22 | -0.17 | 0.04 | -0.07 | -0.09 | -0.36 | -0.05 | -0.28 | 0.06 | 0.14 | 0.29 | 0.25 | 0.31 | -0.16 | 0.31 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | -0.69 | -2.74% | 0.93% | 7.4% |
| 2 | -0.94 | -0.57 | -2.10% | 0.59% | 4.7% |
| 5 | -0.89 | -0.55 | -2.00% | 0.51% | 4.0% |
| 10 | -0.92 | -0.59 | -2.05% | 0.49% | 3.9% |
| 20 | -0.88 | -0.59 | -1.99% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.28 | -0.28 | -0.30 | -0.28 | -0.32 | -0.33 | -0.34 | -0.34 | -0.35 | -0.35 | -0.35 | -0.31 | -0.31 | -0.36 | -0.31 | -0.29 | -0.33 | -0.30 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 1.00 | 0.70 |
| 2013 | 0.05 | 0.23 | -0.48 |
| 2014 | 0.03 | 0.34 | 0.03 |
| 2015 | -1.18 | -1.50 | -1.69 |
| 2016 | -0.15 | 0.52 | 0.20 |
| 2017 | -0.17 | -0.64 | -0.95 |
| 2018 | -0.62 | -1.68 | -1.93 |
| 2019 | -0.69 | -1.99 | -2.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.46 | -0.33 |
