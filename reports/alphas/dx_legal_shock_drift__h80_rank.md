# dx_legal_shock_drift__h80_rank

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=80, rank].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.11 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year | -0.37% / 0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | -0.02 | 0.04 | -0.04 | -0.14 | 0.20 | 0.06 | 0.03 | 0.04 | -0.01 | -0.11 | -0.04 | -0.11 | 0.04 | 0.09 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.10 | -0.69% | 0.83% | 6.6% |
| 2 | -0.16 | 0.05 | -0.63% | 0.59% | 4.7% |
| 5 | -0.21 | -0.02 | -0.82% | 0.51% | 4.1% |
| 10 | -0.21 | -0.02 | -0.81% | 0.46% | 3.7% |
| 20 | -0.21 | -0.03 | -0.80% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.35 | -0.34 | -0.32 | -0.31 | -0.30 | -0.26 | -0.27 | -0.27 | -0.27 | -0.30 | -0.31 | -0.32 | -0.32 | -0.34 | -0.34 | -0.34 | -0.34 | -0.36 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.46 | -1.47 | -1.68 |
| 2013 | -0.97 | -0.82 | -1.04 |
| 2014 | 0.15 | 0.53 | 0.30 |
| 2015 | -1.25 | 0.59 | 0.40 |
| 2016 | 0.10 | 0.66 | 0.44 |
| 2017 | -0.38 | -0.39 | -0.63 |
| 2018 | 0.48 | 0.16 | -0.07 |
| 2019 | 0.23 | 1.30 | 1.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.62 | -0.58 | -0.22 |
