# dx_rule201_trigger__h1_rank

Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous close, -1 for near misses (8-10%), held 1 sessions [h=1, rank].

Family D, catalogue idea S6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | -0.37 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.67 |
| annual return, net of 5 bps | -3.37% |
| daily turnover | 12.4% |
| cost-model cost a year | 5.33% |
| long leg / short leg excess return a year | -2.46% / 0.92% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.02 | 0.01 | 0.01 | -0.00 | -0.01 | -0.07 | 0.06 | 0.11 | 0.03 | 0.03 | 0.05 | 0.10 | -0.10 | 0.05 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.53 | -13.78% | 19.85% | 157.6% |
| 2 | -1.70 | -0.57 | -11.21% | 7.20% | 57.1% |
| 5 | -1.40 | -0.60 | -7.08% | 3.80% | 30.2% |
| 10 | -1.07 | -0.48 | -4.72% | 2.35% | 18.6% |
| 20 | -0.80 | -0.37 | -3.37% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.04 | -0.25 | 0.15 | -0.19 | -0.05 | -0.35 | 0.24 | 0.01 | 0.06 | 0.15 | 0.33 | 0.04 | 0.19 | 0.12 | -0.12 | 0.16 | -0.22 | 0.03 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.22 | -1.26 | -1.83 |
| 2013 | 0.57 | -0.73 | -1.19 |
| 2014 | -0.30 | 1.12 | 0.65 |
| 2015 | 1.58 | -0.82 | -1.15 |
| 2016 | 1.25 | 1.00 | 0.47 |
| 2017 | 0.23 | -1.99 | -2.40 |
| 2018 | 0.00 | 0.76 | 0.31 |
| 2019 | 0.19 | -0.85 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.63 | 0.14 |
