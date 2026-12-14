# dx_payout_funding_gap__l504_z

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=504, z].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | -0.44% / 0.49% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.17 | -0.03 | 0.06 | 0.04 | -0.09 | 0.21 | 0.07 | 0.18 | -0.00 | -0.16 | -0.17 | 0.07 | -0.23 | 0.03 | 0.15 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.03 | -0.85% | 0.54% | 4.3% |
| 2 | -0.23 | 0.04 | -0.56% | 0.40% | 3.1% |
| 5 | -0.23 | 0.02 | -0.55% | 0.35% | 2.8% |
| 10 | -0.24 | 0.00 | -0.57% | 0.33% | 2.6% |
| 20 | -0.26 | -0.02 | -0.60% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.19 | -0.23 | -0.23 | -0.25 | -0.25 | -0.23 | -0.24 | -0.26 | -0.26 | -0.26 | -0.27 | -0.25 | -0.26 | -0.28 | -0.28 | -0.23 | -0.20 | -0.22 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.89 | 0.21 | -0.03 |
| 2013 | -0.09 | -0.33 | -0.69 |
| 2014 | 0.09 | 1.08 | 0.79 |
| 2015 | -0.50 | 2.04 | 1.81 |
| 2016 | -0.02 | -0.95 | -1.15 |
| 2017 | -0.18 | -0.86 | -1.14 |
| 2018 | 0.23 | -0.48 | -0.74 |
| 2019 | -0.31 | -0.45 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.45 | -0.18 |
