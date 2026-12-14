# dx_payout_funding_gap__l126_rank

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=126, rank].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | -0.27 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | -0.28% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.01 | 0.04 | 0.05 | -0.07 | 0.25 | 0.03 | 0.17 | 0.02 | -0.12 | -0.23 | 0.08 | -0.31 | 0.01 | 0.19 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.30 | -1.14% | 0.40% | 3.2% |
| 2 | -0.63 | -0.27 | -1.01% | 0.33% | 2.6% |
| 5 | -0.63 | -0.29 | -1.02% | 0.30% | 2.4% |
| 10 | -0.65 | -0.32 | -1.05% | 0.28% | 2.3% |
| 20 | -0.66 | -0.34 | -1.07% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.01 | -0.02 | 0.00 | -0.02 | -0.01 | -0.01 | 0.01 | 0.01 | 0.00 | 0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | 0.00 | 0.00 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | 1.11 | 0.77 |
| 2013 | -0.22 | -1.70 | -2.12 |
| 2014 | 0.55 | 1.44 | 1.00 |
| 2015 | 0.16 | 1.87 | 1.53 |
| 2016 | -0.21 | -1.20 | -1.51 |
| 2017 | 0.36 | -1.07 | -1.48 |
| 2018 | 0.13 | -0.15 | -0.50 |
| 2019 | -0.52 | -2.39 | -2.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.11 | -0.00 |
