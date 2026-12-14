# dx_sbc_adjusted_quality__k200_rank

Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0) [k=200, rank].

Family D, catalogue idea FN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 6.02 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, best half-life | 0.97 |
| **Sharpe, net of 5 bps/side** | **0.64** |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.55 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 1.19% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.13 | 0.11 | 0.01 | -0.01 | 0.10 | 0.11 | 0.03 | 0.05 | -0.01 | -0.31 | 0.44 | -0.25 | 0.05 | 0.33 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 0.97 | 1.17% | 0.34% | 2.7% |
| 2 | 0.62 | 0.92 | 1.13% | 0.28% | 2.2% |
| 5 | 0.58 | 0.87 | 1.06% | 0.27% | 2.1% |
| 10 | 0.56 | 0.84 | 1.00% | 0.26% | 2.0% |
| 20 | 0.52 | 0.80 | 0.94% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.66 | 0.64 | 0.63 | 0.62 | 0.63 | 0.63 | 0.63 | 0.62 | 0.61 | 0.60 | 0.59 | 0.58 | 0.57 | 0.57 | 0.57 | 0.57 | 0.57 | 0.56 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | -0.66 | -0.99 |
| 2013 | -0.02 | -0.69 | -1.04 |
| 2014 | 1.04 | 2.43 | 2.09 |
| 2015 | 0.49 | 0.96 | 0.63 |
| 2016 | 0.82 | 2.62 | 2.31 |
| 2017 | 1.43 | 1.44 | 1.13 |
| 2018 | 1.31 | 1.77 | 1.47 |
| 2019 | 0.17 | -0.40 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.47 | 0.78 |
