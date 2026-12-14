# dx_insider_buy_drift_sw__h20_z

IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=20, z].

Family D, catalogue idea IN1x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.41% |
| long leg / short leg excess return a year | -0.23% / 1.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 75% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.02 | -0.05 | -0.04 | 0.02 | -0.15 | 0.00 | -0.05 | 0.01 | 0.02 | 0.06 | 0.05 | 0.03 | -0.00 | 0.03 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.04 | -2.12% | 1.81% | 14.4% |
| 2 | -0.10 | 0.31 | -0.34% | 1.16% | 9.2% |
| 5 | -0.12 | 0.25 | -0.38% | 0.90% | 7.1% |
| 10 | -0.15 | 0.19 | -0.40% | 0.69% | 5.5% |
| 20 | -0.18 | 0.12 | -0.45% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.57 | 0.54 | 0.47 | 0.46 | 0.45 | 0.42 | 0.40 | 0.43 | 0.43 | 0.53 | 0.52 | 0.68 | 0.71 | 0.71 | 0.73 | 0.58 | 0.66 | 0.56 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.97 | -2.02 | -2.41 |
| 2013 | 0.42 | 2.18 | 1.69 |
| 2014 | 1.41 | -1.12 | -1.60 |
| 2015 | 0.76 | 0.10 | -0.31 |
| 2016 | -0.39 | 0.23 | -0.07 |
| 2017 | 0.49 | 0.65 | 0.27 |
| 2018 | -0.56 | 2.03 | 1.50 |
| 2019 | 0.95 | 1.06 | 0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.49 | 0.49 |
