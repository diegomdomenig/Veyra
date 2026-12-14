# dx_insider_indirect__w21_rank

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=21, rank].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.46 |
| **Sharpe, net of 5 bps/side** | **-0.87** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.11% / -1.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.13 | -0.08 | -0.07 | -0.02 | -0.08 | -0.48 | -0.04 | -0.19 | 0.02 | 0.18 | 0.27 | 0.16 | 0.29 | -0.13 | 0.30 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.19 | -2.74% | 2.04% | 16.2% |
| 2 | -1.19 | -0.49 | -2.75% | 1.37% | 10.9% |
| 5 | -1.13 | -0.54 | -2.47% | 1.04% | 8.3% |
| 10 | -1.06 | -0.57 | -2.20% | 0.78% | 6.2% |
| 20 | -0.87 | -0.46 | -1.73% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.32 | 0.26 | 0.22 | 0.25 | 0.18 | 0.19 | 0.20 | 0.25 | 0.28 | 0.31 | 0.21 | 0.20 | 0.26 | 0.36 | 0.37 | 0.31 | 0.37 | 0.33 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.90 | 0.06 | -0.37 |
| 2013 | 0.56 | -0.47 | -1.02 |
| 2014 | 0.35 | -0.45 | -0.92 |
| 2015 | 0.49 | -2.26 | -2.61 |
| 2016 | -0.32 | 1.06 | 0.67 |
| 2017 | 0.48 | -1.56 | -1.98 |
| 2018 | 0.45 | -1.17 | -1.56 |
| 2019 | 0.69 | 1.20 | 0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.67 | 0.16 |
