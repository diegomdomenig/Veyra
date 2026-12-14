# dx_inflation_beta_signed

252-session beta of the SIC2-relative return on a breakeven proxy (TIP minus IEF ETF return) x the sign of minus the 63-session SPY-TLT correlation [w=252, rank].

Family D, catalogue idea R9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.46 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.85 |
| Sharpe, gross, best half-life | -0.77 |
| **Sharpe, net of 5 bps/side** | **-1.06** |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -2.48% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | -0.54% / -1.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | -0.21 | 0.07 | -0.10 | -0.11 | -0.44 | -0.06 | -0.29 | 0.10 | 0.14 | 0.27 | 0.29 | 0.29 | -0.18 | 0.36 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | -0.85 | -3.36% | 1.11% | 8.8% |
| 2 | -1.21 | -0.81 | -2.82% | 0.68% | 5.4% |
| 5 | -1.13 | -0.78 | -2.63% | 0.56% | 4.5% |
| 10 | -1.14 | -0.81 | -2.67% | 0.52% | 4.1% |
| 20 | -1.06 | -0.77 | -2.48% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.36 | -0.37 | -0.41 | -0.34 | -0.36 | -0.38 | -0.40 | -0.37 | -0.36 | -0.35 | -0.35 | -0.33 | -0.33 | -0.37 | -0.33 | -0.34 | -0.36 | -0.32 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | -1.22 | -1.48 |
| 2013 | 0.36 | 1.28 | 0.48 |
| 2014 | -0.37 | -0.99 | -1.35 |
| 2015 | -1.17 | -0.84 | -1.02 |
| 2016 | 0.06 | 0.51 | 0.18 |
| 2017 | -0.60 | -1.19 | -1.44 |
| 2018 | -0.69 | -1.47 | -1.77 |
| 2019 | -0.32 | -1.95 | -2.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.53 | -0.52 |
