# dx_footprint_rev__n63_z

Conditioner K4: minus today's industry-relative return x today's intraday R^2 with the sector ETF over its W-session norm [norm window=63, z].

Family D, catalogue idea K4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.90 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.76 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 25.8% |
| cost-model cost a year | 6.01% |
| long leg / short leg excess return a year | 1.31% / 1.22% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.33 | 0.08 | -0.14 | -0.05 | 0.13 | -0.44 | -0.52 | -0.17 | -0.15 | 0.14 | 0.26 | 0.12 | 0.22 | -0.09 | 0.55 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.52 | 0.63 | -16.90% | 18.58% | 147.5% |
| 2 | -2.15 | 1.00 | -6.65% | 9.49% | 75.3% |
| 5 | -1.01 | 1.07 | -3.14% | 6.23% | 49.4% |
| 10 | -0.49 | 1.01 | -1.56% | 4.48% | 35.6% |
| 20 | -0.29 | 0.76 | -0.97% | 3.25% | 25.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.09 | 0.03 | 0.10 | -0.10 | -0.04 | 0.11 | 0.09 | -0.01 | -0.05 | 0.10 | 0.12 | 0.11 | 0.10 | -0.18 | -0.07 | 0.08 | 0.14 | -0.23 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.53 | 2.60 | 1.34 |
| 2013 | 0.61 | 1.68 | 0.15 |
| 2014 | 1.42 | -0.60 | -1.52 |
| 2015 | 1.03 | -0.31 | -1.10 |
| 2016 | 0.57 | 1.99 | 0.99 |
| 2017 | 0.56 | 0.57 | -0.67 |
| 2018 | 0.76 | -0.28 | -1.35 |
| 2019 | 0.46 | 1.40 | 0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.83 | 1.09 |
