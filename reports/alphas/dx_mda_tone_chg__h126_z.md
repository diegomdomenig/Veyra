# dx_mda_tone_chg__h126_z

MD&A tone change: change of LM tone in the 10-K Item 7 / 10-Q MD&A against the previous one, z-scored against the firm's previous 8 changes; held h sessions [h=126, z].

Family D, catalogue idea TX4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, best half-life | -0.26 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.06% / -0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.02 | 0.01 | 0.03 | 0.05 | 0.26 | -0.01 | 0.06 | 0.01 | -0.11 | -0.06 | -0.11 | -0.04 | 0.01 | 0.08 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.10 | -1.09% | 0.70% | 5.6% |
| 2 | -0.82 | -0.21 | -1.09% | 0.56% | 4.4% |
| 5 | -0.80 | -0.23 | -1.07% | 0.51% | 4.0% |
| 10 | -0.79 | -0.26 | -1.06% | 0.47% | 3.7% |
| 20 | -0.82 | -0.33 | -1.12% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.06 | 0.06 | 0.05 | 0.08 | 0.07 | 0.06 | 0.03 | 0.05 | 0.04 | 0.04 | 0.06 | 0.05 | 0.05 | 0.05 | 0.06 | 0.07 | 0.06 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 0.37 | -0.18 |
| 2013 | 0.06 | -0.99 | -1.55 |
| 2014 | 0.06 | -0.68 | -1.32 |
| 2015 | 0.34 | 0.88 | 0.38 |
| 2016 | -0.32 | -0.53 | -1.05 |
| 2017 | 0.30 | -0.43 | -0.96 |
| 2018 | 0.22 | 0.11 | -0.40 |
| 2019 | 0.05 | -0.95 | -1.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.04 | 0.17 |
