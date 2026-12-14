# dx_payout_funding_gap__l126_z

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=126, z].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.57 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | -0.09 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | -0.45% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | -0.00 | 0.04 | 0.05 | -0.08 | 0.29 | 0.05 | 0.20 | 0.01 | -0.15 | -0.27 | 0.08 | -0.33 | 0.05 | 0.23 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.11 | -1.02% | 0.51% | 4.1% |
| 2 | -0.36 | -0.09 | -0.83% | 0.38% | 3.0% |
| 5 | -0.39 | -0.13 | -0.90% | 0.34% | 2.7% |
| 10 | -0.44 | -0.19 | -1.01% | 0.32% | 2.5% |
| 20 | -0.48 | -0.24 | -1.08% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.21 | -0.23 | -0.23 | -0.21 | -0.23 | -0.23 | -0.24 | -0.23 | -0.22 | -0.22 | -0.21 | -0.21 | -0.22 | -0.24 | -0.24 | -0.23 | -0.23 | -0.24 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 1.16 | 0.89 |
| 2013 | -0.35 | -1.32 | -1.65 |
| 2014 | 0.13 | 1.95 | 1.63 |
| 2015 | -0.25 | 2.05 | 1.80 |
| 2016 | -0.17 | -1.64 | -1.86 |
| 2017 | -0.15 | -1.19 | -1.50 |
| 2018 | -0.12 | -0.16 | -0.44 |
| 2019 | -0.50 | -1.24 | -1.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.38 | -0.11 |
