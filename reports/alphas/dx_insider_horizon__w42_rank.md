# dx_insider_horizon__w42_rank

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=42, rank].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.25% / 0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.13 | -0.03 | -0.04 | -0.02 | -0.01 | -0.50 | -0.03 | -0.32 | -0.03 | 0.17 | 0.26 | 0.12 | 0.22 | -0.13 | 0.33 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.49 | -0.45% | 1.00% | 7.9% |
| 2 | -0.26 | 0.33 | -0.43% | 0.73% | 5.8% |
| 5 | -0.26 | 0.25 | -0.44% | 0.60% | 4.7% |
| 10 | -0.20 | 0.25 | -0.33% | 0.49% | 3.9% |
| 20 | -0.13 | 0.27 | -0.20% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.34 | 0.32 | 0.33 | 0.31 | 0.31 | 0.32 | 0.30 | 0.32 | 0.38 | 0.39 | 0.39 | 0.39 | 0.41 | 0.41 | 0.43 | 0.44 | 0.42 | 0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 0.93 | 0.55 |
| 2013 | 0.70 | -0.77 | -1.26 |
| 2014 | 0.52 | -0.45 | -0.97 |
| 2015 | 0.56 | -0.50 | -0.87 |
| 2016 | -0.53 | 1.14 | 0.79 |
| 2017 | 0.57 | 0.63 | 0.11 |
| 2018 | -0.00 | -0.21 | -0.62 |
| 2019 | 0.76 | 0.81 | 0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.42 | 0.44 |
