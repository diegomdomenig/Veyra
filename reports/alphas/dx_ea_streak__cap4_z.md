# dx_ea_streak__cap4_z

Consensus EPS surprise (as EA1) times 1 + the length of the run of same-sign surprises before it (at most `cap`), linear decay over 40 sessions [cap=4, z].

Family D, catalogue idea EA6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year | -0.31% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.03 | 0.05 | 0.10 | 0.07 | 0.19 | 0.07 | 0.02 | -0.02 | -0.10 | -0.06 | 0.02 | -0.10 | 0.02 | 0.09 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.36 | -1.13% | 1.65% | 13.1% |
| 2 | -0.63 | 0.08 | -1.23% | 1.15% | 9.1% |
| 5 | -0.55 | 0.06 | -1.03% | 0.90% | 7.2% |
| 10 | -0.40 | 0.10 | -0.73% | 0.69% | 5.4% |
| 20 | -0.27 | 0.13 | -0.50% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.11 | -0.06 | -0.10 | -0.09 | -0.01 | -0.05 | -0.01 | 0.02 | 0.03 | 0.10 | 0.08 | 0.06 | 0.10 | 0.10 | 0.20 | 0.21 | 0.15 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -1.24 | -1.61 |
| 2013 | 0.20 | 1.15 | 0.67 |
| 2014 | 0.60 | 0.52 | 0.10 |
| 2015 | 0.11 | 2.06 | 1.68 |
| 2016 | -0.34 | -1.02 | -1.36 |
| 2017 | -0.37 | 0.98 | 0.53 |
| 2018 | -0.29 | 0.39 | -0.01 |
| 2019 | -0.59 | -1.64 | -2.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.05 | 0.07 |
