# dx_own_13f_options__age32_rank

Disclosed 13F options of active filers: (call notional - naked put notional) over market cap, used for 32 sessions after the quarter's snapshot [age=32, rank].

Family D, catalogue idea O4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -2.16 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.01% / 0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.05 | 0.08 | -0.10 | -0.05 | 0.16 | -0.30 | -0.09 | -0.20 | -0.05 | 0.08 | 0.14 | -0.01 | 0.14 | -0.01 | 0.18 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.11 | -0.54% | 0.52% | 4.1% |
| 2 | -0.25 | 0.21 | -0.36% | 0.40% | 3.2% |
| 5 | -0.17 | 0.26 | -0.25% | 0.37% | 3.0% |
| 10 | -0.08 | 0.34 | -0.11% | 0.35% | 2.8% |
| 20 | 0.01 | 0.39 | 0.02% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.31 | -0.32 | -0.32 | -0.31 | -0.31 | -0.31 | -0.34 | -0.37 | -0.36 | -0.43 | -0.41 | -0.40 | -0.37 | -0.39 | -0.42 | -0.44 | -0.43 | -0.41 | -0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | -0.43 | -0.81 |
| 2013 | -0.06 | 0.98 | 0.58 |
| 2014 | 0.10 | 1.09 | 0.69 |
| 2015 | -0.50 | -0.87 | -1.22 |
| 2016 | -0.37 | 0.73 | 0.36 |
| 2017 | -0.80 | 0.84 | 0.40 |
| 2018 | -0.53 | -1.12 | -1.48 |
| 2019 | -0.02 | 2.19 | 1.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.11 | -0.57 |
