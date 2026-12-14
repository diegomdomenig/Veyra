# dx_insider_buy_drift

Filtered open-market insider purchases (>= $250k, $100k for CEO/CFO; no plan flag; no pure 10% holders), +1 from the Form 4's known session, linear decay over h sessions, summed over events [h=40, rank].

Family D, catalogue idea IN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0051 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year | -0.16% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.06 | -0.09 | -0.01 | 0.09 | -0.28 | -0.06 | -0.10 | -0.02 | 0.09 | 0.16 | 0.06 | 0.18 | -0.06 | 0.13 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.26 | -0.85% | 1.23% | 9.8% |
| 2 | -0.26 | 0.20 | -0.62% | 0.85% | 6.8% |
| 5 | -0.19 | 0.22 | -0.43% | 0.69% | 5.5% |
| 10 | -0.15 | 0.22 | -0.32% | 0.57% | 4.5% |
| 20 | -0.15 | 0.18 | -0.33% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.42 | 0.43 | 0.40 | 0.39 | 0.40 | 0.47 | 0.45 | 0.48 | 0.49 | 0.53 | 0.48 | 0.58 | 0.54 | 0.53 | 0.52 | 0.51 | 0.50 | 0.48 | 0.54 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | -1.06 | -1.46 |
| 2013 | 0.59 | 1.52 | 1.11 |
| 2014 | 0.56 | -0.11 | -0.50 |
| 2015 | 0.33 | -1.05 | -1.39 |
| 2016 | -0.05 | 1.68 | 1.35 |
| 2017 | 0.44 | 0.54 | 0.20 |
| 2018 | 0.41 | -0.70 | -1.08 |
| 2019 | 0.79 | 0.89 | 0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.53 | 0.46 |
