# dx_mda_tone_chg

MD&A tone change: change of LM tone in the 10-K Item 7 / 10-Q MD&A against the previous one, z-scored against the firm's previous 8 changes; held h sessions [h=63, rank].

Family D, catalogue idea TX4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-0.74** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.25% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.00 | 0.04 | 0.02 | 0.04 | 0.23 | 0.02 | 0.02 | 0.02 | -0.10 | -0.06 | -0.08 | -0.04 | 0.01 | 0.07 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.05 | -1.08% | 0.89% | 7.1% |
| 2 | -0.76 | -0.08 | -0.87% | 0.53% | 4.2% |
| 5 | -0.74 | -0.11 | -0.87% | 0.49% | 3.9% |
| 10 | -0.74 | -0.15 | -0.88% | 0.45% | 3.6% |
| 20 | -0.77 | -0.22 | -0.93% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.10 | 0.09 | 0.09 | 0.11 | 0.10 | 0.11 | 0.08 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 | 0.10 | 0.11 | 0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | -0.11 | -0.75 |
| 2013 | 0.22 | -0.43 | -1.10 |
| 2014 | 0.01 | -0.75 | -1.49 |
| 2015 | 0.44 | 1.10 | 0.50 |
| 2016 | -0.31 | -0.83 | -1.42 |
| 2017 | 0.35 | -0.07 | -0.70 |
| 2018 | 0.19 | 0.18 | -0.40 |
| 2019 | -0.01 | -0.16 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.09 | 0.13 |
