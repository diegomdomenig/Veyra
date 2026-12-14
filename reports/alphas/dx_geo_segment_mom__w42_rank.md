# dx_geo_segment_mom__w42_rank

Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix (hand-mapped members) of share x the country/region ETF's return in excess of SPY over the last w sessions (merged with L2 foreign_ops_leadlag) [w=42, rank].

Family D, catalogue idea SG1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 3.98 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.80 |
| **Sharpe, net of 5 bps/side** | **0.35** |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 4.7% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year | 1.32% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.04 | -0.04 | 0.02 | 0.04 | 0.18 | 0.03 | 0.04 | 0.02 | -0.05 | -0.07 | -0.08 | -0.04 | 0.10 | 0.05 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.87 | -1.11% | 2.55% | 20.2% |
| 2 | -0.01 | 0.75 | -0.02% | 1.18% | 9.3% |
| 5 | 0.17 | 0.75 | 0.32% | 0.85% | 6.8% |
| 10 | 0.26 | 0.76 | 0.50% | 0.70% | 5.5% |
| 20 | 0.35 | 0.80 | 0.67% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.42 | 0.41 | 0.45 | 0.46 | 0.45 | 0.42 | 0.46 | 0.44 | 0.43 | 0.44 | 0.40 | 0.42 | 0.41 | 0.41 | 0.43 | 0.42 | 0.37 | 0.36 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 0.23 | -0.25 |
| 2013 | 0.16 | 0.46 | 0.03 |
| 2014 | 0.94 | 1.49 | 1.02 |
| 2015 | 1.04 | 1.20 | 0.80 |
| 2016 | 0.42 | 0.78 | 0.34 |
| 2017 | 0.69 | 1.75 | 1.25 |
| 2018 | 0.48 | 2.35 | 1.89 |
| 2019 | 0.53 | -1.22 | -1.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 1.02 | 0.24 |
