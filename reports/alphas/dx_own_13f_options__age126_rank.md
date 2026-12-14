# dx_own_13f_options__age126_rank

Disclosed 13F options of active filers: (call notional - naked put notional) over market cap, used for 126 sessions after the quarter's snapshot [age=126, rank].

Family D, catalogue idea O4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -1.39 |
| IC t-stat (Newey-West, 10 lags) | -4.08 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.00** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | -0.01% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.04 | 0.09 | -0.11 | -0.04 | 0.16 | -0.31 | -0.08 | -0.18 | -0.06 | 0.07 | 0.14 | -0.02 | 0.13 | -0.00 | 0.19 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.19 | -0.40% | 0.43% | 3.4% |
| 2 | -0.23 | 0.22 | -0.33% | 0.40% | 3.2% |
| 5 | -0.16 | 0.28 | -0.23% | 0.38% | 3.0% |
| 10 | -0.07 | 0.34 | -0.11% | 0.35% | 2.8% |
| 20 | 0.00 | 0.39 | 0.00% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 | -0.38 | -0.37 | -0.37 | -0.36 | -0.36 | -0.35 | -0.34 | -0.34 | -0.32 | -0.32 | -0.34 | -0.34 | -0.35 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.53 | -0.55 | -0.93 |
| 2013 | -0.15 | 0.91 | 0.50 |
| 2014 | -0.07 | 1.03 | 0.63 |
| 2015 | -0.51 | -0.91 | -1.27 |
| 2016 | -0.14 | 0.69 | 0.31 |
| 2017 | -0.65 | 0.85 | 0.41 |
| 2018 | -0.71 | -1.11 | -1.48 |
| 2019 | -0.04 | 2.47 | 2.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.33 | -0.41 |
