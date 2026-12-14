# dx_ea_cons_surprise

Consensus EPS surprise (Benzinga actual - estimate, release share basis) over the close before the release, from the release's known session, linear decay over h sessions [h=40, rank].

Family D, catalogue idea EA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year | 0.58% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.02 | 0.01 | 0.07 | 0.00 | 0.11 | 0.03 | 0.03 | 0.02 | -0.07 | -0.04 | -0.04 | -0.03 | 0.02 | 0.03 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.61 | -0.38% | 1.66% | 13.2% |
| 2 | -0.14 | 0.47 | -0.33% | 1.17% | 9.3% |
| 5 | -0.18 | 0.38 | -0.37% | 0.92% | 7.3% |
| 10 | -0.30 | 0.21 | -0.56% | 0.70% | 5.6% |
| 20 | -0.39 | 0.06 | -0.68% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.21 | -0.20 | -0.15 | -0.12 | -0.15 | -0.12 | -0.14 | -0.13 | -0.05 | 0.03 | 0.02 | 0.03 | 0.03 | 0.06 | 0.04 | 0.08 | 0.12 | 0.04 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.24 | 1.09 | 0.84 |
| 2013 | 0.40 | 1.89 | 0.55 |
| 2014 | 0.23 | 0.20 | -0.97 |
| 2015 | 0.52 | 1.61 | 0.68 |
| 2016 | -0.29 | -1.27 | -2.28 |
| 2017 | -0.22 | 0.46 | -0.73 |
| 2018 | -0.30 | 0.98 | -0.09 |
| 2019 | -0.47 | -1.38 | -2.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.18 | 0.02 |
