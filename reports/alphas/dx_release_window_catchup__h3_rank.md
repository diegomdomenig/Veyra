# dx_release_window_catchup__h3_rank

Release-day catch-up (FOMC statement, employment, CPI, PPI sessions): implied move from SPY/TLT exposures estimated on the previous 40 release days minus the actual return, held 3 sessions (daily-close version) [h=3, rank].

Family D, catalogue idea R2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 11.5% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year | 0.39% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.02 | -0.05 | -0.02 | 0.02 | -0.39 | -0.18 | -0.13 | -0.06 | 0.15 | 0.15 | 0.11 | 0.20 | -0.13 | 0.22 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 0.34 | -3.40% | 3.80% | 30.2% |
| 2 | -1.01 | 0.38 | -2.23% | 2.80% | 22.3% |
| 5 | -0.77 | 0.38 | -1.72% | 2.31% | 18.4% |
| 10 | -0.60 | 0.34 | -1.36% | 1.86% | 14.8% |
| 20 | -0.51 | 0.23 | -1.18% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.00 | -0.20 | -0.04 | -0.12 | -0.30 | -0.39 | -0.24 | -0.29 | -0.18 | 0.09 | 0.11 | 0.04 | 0.06 | -0.05 | -0.10 | -0.03 | 0.01 | -0.06 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 2.07 | 1.19 |
| 2013 | 0.36 | -0.29 | -1.15 |
| 2014 | 0.83 | 0.85 | -0.02 |
| 2015 | 0.81 | -1.01 | -1.57 |
| 2016 | -0.09 | 1.28 | 0.58 |
| 2017 | -0.16 | -1.56 | -2.31 |
| 2018 | -0.22 | -0.21 | -0.85 |
| 2019 | -0.09 | 1.41 | 0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.43 | 0.38 |
