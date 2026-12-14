# dx_footprint_rev

Conditioner K4: minus today's industry-relative return x today's intraday R^2 with the sector ETF over its W-session norm [norm window=63, rank].

Family D, catalogue idea K4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 4.36 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, best half-life | 0.95 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 29.2% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year | 1.68% / 1.10% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.32 | 0.06 | -0.13 | -0.05 | 0.12 | -0.47 | -0.51 | -0.18 | -0.14 | 0.15 | 0.26 | 0.14 | 0.23 | -0.10 | 0.55 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.70 | 0.84 | -15.23% | 16.89% | 134.1% |
| 2 | -2.71 | 1.36 | -6.87% | 10.08% | 80.0% |
| 5 | -1.30 | 1.44 | -3.40% | 6.92% | 54.9% |
| 10 | -0.65 | 1.31 | -1.76% | 5.06% | 40.2% |
| 20 | -0.39 | 0.95 | -1.15% | 3.67% | 29.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.14 | 0.12 | 0.16 | -0.11 | -0.02 | 0.09 | 0.12 | 0.01 | -0.11 | 0.06 | 0.14 | 0.11 | 0.07 | -0.16 | -0.14 | 0.12 | 0.12 | -0.17 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 2.30 | 0.77 |
| 2013 | 0.64 | 2.16 | 0.22 |
| 2014 | 1.37 | -0.51 | -1.76 |
| 2015 | 1.11 | -0.06 | -1.11 |
| 2016 | 0.71 | 2.09 | 0.81 |
| 2017 | 0.59 | 0.83 | -0.75 |
| 2018 | 0.74 | -0.20 | -1.48 |
| 2019 | 0.70 | 1.83 | 0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.92 | 1.16 |
