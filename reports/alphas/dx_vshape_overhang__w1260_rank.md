# dx_vshape_overhang__w1260_rank

V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss overhang (cost basis at past VWAPs) [window=1260, rank].

Family D, catalogue idea P2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | -0.09 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 7.5% |
| cost-model cost a year | 3.75% |
| long leg / short leg excess return a year | -0.65% / -0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.05 | 0.02 | -0.04 | -0.14 | 0.21 | 0.02 | 0.03 | 0.12 | -0.03 | -0.02 | -0.06 | -0.02 | 0.02 | 0.09 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.04 | -1.76% | 1.26% | 10.0% |
| 2 | -0.28 | -0.09 | -1.75% | 0.95% | 7.5% |
| 5 | -0.30 | -0.14 | -1.85% | 0.74% | 5.9% |
| 10 | -0.35 | -0.21 | -2.16% | 0.63% | 5.0% |
| 20 | -0.42 | -0.29 | -2.61% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.41 | 0.42 | 0.42 | 0.35 | 0.44 | 0.45 | 0.48 | 0.46 | 0.50 | 0.43 | 0.40 | 0.27 | 0.31 | 0.37 | 0.34 | 0.42 | 0.32 | 0.34 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -1.06 | -1.18 |
| 2013 | nan | 0.44 | 0.30 |
| 2014 | 0.84 | 0.09 | -0.13 |
| 2015 | 0.53 | 0.23 | -0.01 |
| 2016 | -0.63 | -0.56 | -0.80 |
| 2017 | -0.60 | -0.42 | -0.71 |
| 2018 | 1.52 | 1.33 | 1.06 |
| 2019 | 0.60 | -0.08 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 1.12 | -3.34 |
