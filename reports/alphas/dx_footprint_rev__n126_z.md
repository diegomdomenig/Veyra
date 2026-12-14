# dx_footprint_rev__n126_z

Conditioner K4: minus today's industry-relative return x today's intraday R^2 with the sector ETF over its W-session norm [norm window=126, z].

Family D, catalogue idea K4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.83 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.78 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 25.8% |
| cost-model cost a year | 5.91% |
| long leg / short leg excess return a year | 1.28% / 1.34% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.33 | 0.07 | -0.15 | -0.05 | 0.13 | -0.43 | -0.52 | -0.17 | -0.14 | 0.16 | 0.25 | 0.13 | 0.21 | -0.09 | 0.54 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.60 | 0.59 | -17.02% | 18.55% | 147.2% |
| 2 | -2.16 | 1.01 | -6.63% | 9.47% | 75.2% |
| 5 | -1.00 | 1.09 | -3.10% | 6.22% | 49.4% |
| 10 | -0.47 | 1.03 | -1.48% | 4.48% | 35.6% |
| 20 | -0.26 | 0.78 | -0.88% | 3.25% | 25.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.10 | 0.03 | 0.11 | -0.12 | -0.04 | 0.13 | 0.09 | -0.02 | -0.05 | 0.13 | 0.12 | 0.11 | 0.09 | -0.20 | -0.05 | 0.08 | 0.11 | -0.23 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 2.23 | 0.98 |
| 2013 | 0.57 | 1.67 | 0.09 |
| 2014 | 1.40 | -0.77 | -1.67 |
| 2015 | 1.02 | -0.33 | -1.12 |
| 2016 | 0.56 | 1.83 | 0.82 |
| 2017 | 0.48 | 0.52 | -0.67 |
| 2018 | 0.78 | 0.59 | -0.48 |
| 2019 | 0.43 | 1.51 | 0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.82 | 1.04 |
