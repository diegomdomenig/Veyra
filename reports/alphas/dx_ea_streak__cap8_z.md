# dx_ea_streak__cap8_z

Consensus EPS surprise (as EA1) times 1 + the length of the run of same-sign surprises before it (at most `cap`), linear decay over 40 sessions [cap=8, z].

Family D, catalogue idea EA6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | -0.33% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.04 | 0.04 | 0.09 | 0.09 | 0.18 | 0.07 | 0.03 | -0.03 | -0.10 | -0.05 | 0.03 | -0.10 | 0.02 | 0.09 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.30 | -1.25% | 1.63% | 12.9% |
| 2 | -0.70 | 0.02 | -1.34% | 1.14% | 9.0% |
| 5 | -0.62 | -0.01 | -1.14% | 0.89% | 7.1% |
| 10 | -0.47 | 0.04 | -0.84% | 0.68% | 5.4% |
| 20 | -0.33 | 0.07 | -0.60% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.13 | -0.14 | -0.09 | -0.11 | -0.10 | -0.02 | -0.05 | -0.00 | 0.02 | 0.03 | 0.09 | 0.08 | 0.06 | 0.09 | 0.11 | 0.20 | 0.22 | 0.16 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -1.24 | -1.61 |
| 2013 | 0.19 | 1.14 | 0.65 |
| 2014 | 0.52 | 0.41 | -0.01 |
| 2015 | 0.08 | 1.99 | 1.60 |
| 2016 | -0.31 | -1.15 | -1.50 |
| 2017 | -0.44 | 0.97 | 0.51 |
| 2018 | -0.28 | 0.16 | -0.26 |
| 2019 | -0.64 | -1.56 | -1.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.06 | 0.04 |
