# net_issuance

Net share issuance: minus the log change in shares outstanding over a year (market cap growth not explained by the price change and splits).

Family D, catalogue idea D8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.74% / -0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | -0.30 | 0.12 | -0.06 | -0.15 | -0.55 | 0.04 | -0.40 | 0.05 | 0.26 | 0.24 | 0.48 | 0.29 | -0.31 | 0.61 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.19 | -0.26% | 0.40% | 3.1% |
| 2 | -0.07 | 0.19 | -0.15% | 0.30% | 2.4% |
| 5 | -0.07 | 0.18 | -0.15% | 0.27% | 2.2% |
| 10 | -0.06 | 0.19 | -0.12% | 0.26% | 2.0% |
| 20 | -0.04 | 0.21 | -0.08% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.07 | 0.07 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 0.29 | -0.06 |
| 2013 | 0.73 | 1.72 | 1.35 |
| 2014 | 0.19 | -0.40 | -0.73 |
| 2015 | -0.45 | -0.41 | -0.63 |
| 2016 | 0.74 | 1.87 | 1.67 |
| 2017 | -0.25 | -0.55 | -0.82 |
| 2018 | -0.42 | -0.85 | -1.07 |
| 2019 | -0.20 | 0.11 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.16 | 0.06 |
