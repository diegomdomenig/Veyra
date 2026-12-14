# dx_dom_seasonality__m96_z

Mean industry-relative return on the coming session's trading day of the month (1-10 from the start, last 10 from the end) over the past M months (skip 21 sessions) [months=96, z].

Family D, catalogue idea C2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 17.5% |
| cost-model cost a year | 3.13% |
| long leg / short leg excess return a year | 1.18% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.04 | 0.06 | 0.05 | 0.10 | 0.49 | 0.02 | 0.45 | 0.03 | -0.25 | -0.41 | -0.15 | -0.37 | 0.22 | 0.50 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.66 | 0.57 | -16.92% | 17.66% | 140.2% |
| 2 | -4.54 | 0.22 | -9.30% | 9.49% | 75.3% |
| 5 | -2.39 | 0.26 | -5.80% | 6.19% | 49.1% |
| 10 | -1.17 | 0.36 | -3.17% | 3.88% | 30.8% |
| 20 | -0.45 | 0.42 | -1.27% | 2.21% | 17.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.07 | 0.03 | -0.00 | 0.10 | 0.09 | 0.04 | 0.00 | 0.05 | 0.18 | 0.01 | 0.01 | 0.13 | 0.14 | 0.34 | 0.16 | 0.07 | 0.19 | 0.12 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | 0.18 | -0.75 |
| 2013 | 0.22 | -1.39 | -3.00 |
| 2014 | 0.08 | -0.16 | -1.70 |
| 2015 | 0.44 | 1.67 | 0.81 |
| 2016 | -0.13 | -0.89 | -1.61 |
| 2017 | 0.40 | 1.80 | 0.95 |
| 2018 | 0.02 | 0.56 | -0.11 |
| 2019 | 0.49 | 0.91 | 0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.18 | 0.27 |
