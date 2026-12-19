# r2_fc33_accruals_at_filing__xc_rk

The rank of -acc_s minus its cross-sectional OLS fit on the rank of SUR(cfo_q / assets[1]), ranks over names whose 10-Q became usable in the last 63 sessions; held 20 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 22% / -2% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.57 |
| residual Sharpe after momentum and reversal | 0.65 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.55 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.76 | 1.72 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.97 |
| Sharpe, gross, best-net half-life | 0.32 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.65** | -0.10 | 0.06 | 0.04 |
| unsmoothed (h0) | 0.63 | 0.65 | -0.10 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.17 | -0.10 | -0.01 | -0.00 | -0.04 | -0.39 | -0.01 | -0.25 | -0.09 | 0.20 | 0.20 | 0.10 | 0.13 | -0.27 | 0.22 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.63 | -2.10% | 3.54% | 28.1% |
| 2 | -0.63 | 0.35 | -1.50% | 2.09% | 16.6% |
| 5 | -0.47 | 0.37 | -0.87% | 1.31% | 10.4% |
| 10 | -0.33 | 0.43 | -0.47% | 0.83% | 6.6% |
| 20 | -0.20 | 0.40 | -0.28% | 0.58% | 4.6% |
| 40 | -0.14 | 0.36 | -0.20% | 0.48% | 3.8% |
| 60 | -0.12 | 0.32 | -0.19% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | 0.03 | 0.02 | 0.03 | 0.02 | 0.00 | 0.01 | 0.07 | 0.05 | 0.02 | -0.00 | 0.02 | 0.03 | 0.01 | 0.03 | 0.02 | 0.06 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.03 | -0.69 | 1.03 | -0.69 | -0.23 | -0.69 |
| 2013 | 0.13 | 2.25 | 0.29 | 2.25 | 0.29 | 0.19 | -0.51 |
| 2014 | -0.05 | -0.44 | -2.40 | -0.44 | -2.40 | -0.82 | -1.34 |
| 2015 | -0.09 | -1.25 | -2.72 | -1.25 | -2.72 | -1.00 | -1.45 |
| 2016 | 0.26 | 0.51 | -0.84 | 0.51 | -0.84 | 2.01 | 1.58 |
| 2017 | 0.07 | 0.49 | -1.05 | 0.49 | -1.05 | 1.08 | 0.63 |
| 2018 | 0.09 | 1.44 | -0.18 | 1.44 | -0.18 | 1.94 | 1.46 |
| 2019 | 0.20 | 1.39 | -0.26 | 1.39 | -0.26 | 2.37 | 1.84 |
| 2020 | 0.01 | 0.30 | -0.74 | 0.30 | -0.74 | -1.29 | -1.61 |
| 2021 | 0.16 | 1.01 | -0.05 | 1.01 | -0.05 | 0.06 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 51% of the gross P&L (22% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.61% against 1.68%).
- Against the market: long side -0.15% a year (Sharpe -0.06), short side 1.84% (Sharpe 0.68; positive = its names lagged the market); long share -9%. Raw: long 6.81%, short -5.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.06% | 0.63 | 0.28 |
| mid | 28% | 0.48% | 0.26 | 0.30 |
| high | 9% | 0.15% | 0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PAY@2005-04-29 | PAY | 0.157% | 9.4% | 440 |
| GCO@2004-01-02 | GCO | -0.149% | -8.9% | 714 |
| JOYG@2004-01-02 | JOY | -0.139% | -8.3% | 414 |
| ZUMZ@2005-05-06 | ZUMZ | -0.130% | -7.8% | 656 |
| PETS@2004-01-23 | PETS | 0.124% | 7.4% | 677 |
| CODX@2017-07-12 | CODX | -0.122% | -7.2% | 159 |
| SCHN@2004-01-02 | SCHN | -0.121% | -7.2% | 694 |
| CRUS@2004-01-02 | CRUS | 0.117% | 6.9% | 680 |
| AIR@2004-01-02 | AIR | 0.114% | 6.8% | 719 |
| SFIX@2017-11-17 | SFIX | 0.114% | 6.8% | 171 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.05721 | -26.4% | 1.5087% | 9.0% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.05287 | 12.1% | -0.6410% | -3.8% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.02814 | -22.4% | 0.6302% | 3.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00769 | 81.1% | 0.6232% | 3.7% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.02991 | 20.1% | -0.5997% | -3.6% |  |
| 2020-07-15 | SIG@2004-11-16 | SIG | -0.05874 | 9.9% | -0.5830% | -3.5% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | 0.01534 | 32.9% | 0.5046% | 3.0% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.02608 | -19.2% | 0.5021% | 3.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00673 | 72.9% | 0.4905% | 2.9% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | 0.02068 | -22.8% | -0.4717% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | -0.01 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **81,489**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
