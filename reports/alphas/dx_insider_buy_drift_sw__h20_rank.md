# dx_insider_buy_drift_sw__h20_rank

IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=20, rank].

Family D, catalogue idea IN1x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year | -0.41% / 1.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.07 | -0.06 | -0.02 | 0.05 | -0.27 | -0.04 | -0.08 | 0.01 | 0.08 | 0.15 | 0.07 | 0.16 | -0.03 | 0.11 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.02 | -2.42% | 2.23% | 17.7% |
| 2 | -0.39 | 0.10 | -1.34% | 1.45% | 11.5% |
| 5 | -0.19 | 0.25 | -0.56% | 1.08% | 8.5% |
| 10 | -0.09 | 0.30 | -0.25% | 0.79% | 6.3% |
| 20 | -0.09 | 0.25 | -0.21% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.70 | 0.59 | 0.51 | 0.48 | 0.55 | 0.56 | 0.56 | 0.63 | 0.69 | 0.65 | 0.58 | 0.67 | 0.68 | 0.58 | 0.63 | 0.53 | 0.58 | 0.47 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.62 | -1.41 | -1.74 |
| 2013 | 0.37 | 2.21 | 1.84 |
| 2014 | 0.94 | -0.89 | -1.25 |
| 2015 | 0.70 | -0.54 | -0.86 |
| 2016 | -0.17 | 0.93 | 0.62 |
| 2017 | 0.65 | 0.47 | 0.16 |
| 2018 | -0.11 | 0.03 | -0.34 |
| 2019 | 1.04 | 1.32 | 0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.69 | 0.49 |
