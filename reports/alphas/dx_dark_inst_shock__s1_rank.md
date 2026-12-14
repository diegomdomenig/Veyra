# dx_dark_inst_shock__s1_rank

Jump in the non-retail TRF share of volume (to 15:30): S-session mean minus the 63-session mean before [S=1, rank].

Family D, catalogue idea M12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.65 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **-1.18** |
| Sharpe, net, traded one session later | -1.33 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 17.2% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year | 0.84% / 0.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.18 | -0.05 | 0.04 | -0.04 | 0.08 | -0.04 | -0.01 | -0.04 | 0.11 | 0.01 | 0.01 | -0.04 | -0.01 | -0.05 | 0.09 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.79 | 1.10 | -13.03% | 13.99% | 111.1% |
| 2 | -4.63 | 1.00 | -5.71% | 6.69% | 53.1% |
| 5 | -2.61 | 0.87 | -3.28% | 4.12% | 32.7% |
| 10 | -1.67 | 0.77 | -2.15% | 2.89% | 22.9% |
| 20 | -1.18 | 0.63 | -1.57% | 2.17% | 17.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.00 | -0.04 | -0.07 | -0.11 | -0.07 | -0.05 | -0.02 | -0.01 | 0.02 | -0.00 | 0.08 | 0.00 | -0.06 | -0.02 | 0.04 | -0.02 | -0.10 | 0.08 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.32 | -0.72 | -2.45 |
| 2013 | 0.67 | 2.27 | 0.36 |
| 2014 | 0.26 | 1.25 | -0.59 |
| 2015 | 0.42 | 1.01 | -0.74 |
| 2016 | -0.06 | 0.38 | -1.33 |
| 2017 | -0.16 | -0.36 | -2.40 |
| 2018 | 0.05 | 0.49 | -1.49 |
| 2019 | 1.25 | 0.79 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.32 | 0.46 |
