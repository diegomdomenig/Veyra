# dx_payout_funding_gap__l252_z

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=252, z].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | -0.25% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.00 | 0.04 | 0.06 | -0.05 | 0.25 | 0.04 | 0.20 | -0.01 | -0.17 | -0.23 | 0.10 | -0.28 | 0.03 | 0.19 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.03 | -0.85% | 0.53% | 4.2% |
| 2 | -0.29 | -0.03 | -0.70% | 0.38% | 3.0% |
| 5 | -0.29 | -0.05 | -0.70% | 0.34% | 2.7% |
| 10 | -0.28 | -0.04 | -0.66% | 0.32% | 2.5% |
| 20 | -0.22 | 0.01 | -0.52% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.27 | -0.30 | -0.30 | -0.29 | -0.29 | -0.25 | -0.26 | -0.28 | -0.27 | -0.27 | -0.25 | -0.26 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.42 | 1.45 | 1.19 |
| 2013 | 0.01 | -0.74 | -1.02 |
| 2014 | -0.18 | 1.48 | 1.22 |
| 2015 | -0.34 | 2.08 | 1.87 |
| 2016 | -0.15 | -1.17 | -1.36 |
| 2017 | -0.31 | -1.28 | -1.55 |
| 2018 | -0.04 | -0.97 | -1.23 |
| 2019 | -0.33 | -0.86 | -1.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.42 | -0.12 |
