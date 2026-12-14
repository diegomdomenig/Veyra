# dx_dark_inst_shock__s4_rank

Jump in the non-retail TRF share of volume (to 15:30): S-session mean minus the 63-session mean before [S=4, rank].

Family D, catalogue idea M12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 11.0% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year | 0.81% / 0.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.21 | -0.11 | 0.07 | -0.02 | 0.02 | -0.02 | 0.02 | -0.01 | 0.16 | 0.02 | -0.00 | -0.02 | 0.00 | -0.04 | 0.09 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.48 | 0.99 | -5.12% | 6.00% | 47.6% |
| 2 | -2.25 | 0.84 | -2.66% | 3.40% | 27.0% |
| 5 | -1.32 | 0.79 | -1.63% | 2.34% | 18.6% |
| 10 | -0.81 | 0.77 | -1.03% | 1.76% | 14.0% |
| 20 | -0.51 | 0.73 | -0.67% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.07 | -0.08 | -0.09 | -0.07 | -0.04 | 0.00 | 0.01 | 0.04 | 0.07 | 0.04 | 0.05 | 0.01 | 0.01 | -0.04 | -0.01 | 0.05 | 0.01 | 0.04 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | -0.49 | -1.66 |
| 2013 | 0.59 | 2.24 | 0.93 |
| 2014 | 0.19 | 1.51 | 0.24 |
| 2015 | -0.07 | 1.22 | 0.03 |
| 2016 | -0.46 | 0.60 | -0.56 |
| 2017 | -0.02 | 0.19 | -1.17 |
| 2018 | -0.02 | 0.28 | -1.03 |
| 2019 | 0.44 | 0.38 | -0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.16 | 0.19 |
