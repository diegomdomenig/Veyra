# dx_insider_horizon__w10_rank

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=10, rank].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year | 0.25% / 0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.17 | -0.03 | -0.06 | -0.02 | 0.01 | -0.49 | -0.03 | -0.31 | -0.04 | 0.13 | 0.24 | 0.15 | 0.21 | -0.14 | 0.32 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.66 | -1.87% | 3.41% | 27.0% |
| 2 | -0.61 | 0.39 | -1.49% | 2.19% | 17.3% |
| 5 | -0.45 | 0.36 | -0.97% | 1.49% | 11.9% |
| 10 | -0.24 | 0.41 | -0.47% | 0.99% | 7.9% |
| 20 | -0.12 | 0.39 | -0.21% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.24 | 0.37 | 0.30 | 0.31 | 0.26 | 0.29 | 0.16 | 0.12 | 0.08 | 0.24 | 0.26 | 0.23 | 0.21 | 0.19 | 0.25 | 0.29 | 0.23 | 0.21 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 1.42 | 0.92 |
| 2013 | 0.74 | -0.12 | -0.80 |
| 2014 | -0.18 | -0.67 | -1.33 |
| 2015 | 0.52 | -0.58 | -1.02 |
| 2016 | -0.21 | 1.34 | 0.89 |
| 2017 | 0.23 | 0.52 | -0.16 |
| 2018 | 0.27 | -1.23 | -1.77 |
| 2019 | 0.60 | 1.61 | 1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.26 | 0.25 |
