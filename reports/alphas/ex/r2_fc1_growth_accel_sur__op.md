# r2_fc1_growth_accel_sur__op

Operating-income acceleration: g = SD4(op income) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 c).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.18 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.05 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3488% / 13% / -65% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.13 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.19 | -0.10 |
| residual Sharpe after momentum and reversal | -0.18 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.14 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 1.83 | 2.12 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.35 |
| Sharpe, gross, best-net half-life | -0.03 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.02 | **-0.18** | 0.14 | -0.00 | 0.17 |
| unsmoothed (h0) | -0.19 | -0.32 | 0.09 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.10 | -0.02 | 0.01 | 0.00 | -0.10 | 0.45 | -0.07 | 0.05 | 0.17 | -0.16 | -0.14 | -0.13 | -0.02 | 0.14 | 0.29 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.19 | -1.58% | 1.07% | 8.5% |
| 2 | -0.84 | -0.09 | -1.20% | 0.81% | 6.5% |
| 5 | -0.71 | -0.07 | -1.05% | 0.70% | 5.6% |
| 10 | -0.54 | -0.02 | -0.83% | 0.56% | 4.4% |
| 20 | -0.48 | -0.02 | -0.80% | 0.51% | 4.0% |
| 40 | -0.43 | -0.03 | -0.77% | 0.47% | 3.7% |
| 60 | -0.45 | -0.08 | -0.85% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.09 | 0.09 | 0.09 | 0.11 | 0.13 | 0.14 | 0.15 | 0.14 | 0.17 | 0.17 | 0.13 | 0.13 | 0.14 | 0.15 | 0.16 | 0.16 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.13 | -0.64 | -0.50 | -1.37 | -0.01 | -0.48 |
| 2013 | 0.15 | -1.90 | -2.68 | -1.66 | -2.87 | -1.98 | -2.62 |
| 2014 | -0.02 | -0.29 | -1.04 | -0.88 | -2.04 | 0.16 | -0.40 |
| 2015 | 0.62 | 0.05 | -0.54 | 1.48 | 0.48 | 0.07 | -0.37 |
| 2016 | -0.00 | -1.73 | -2.36 | -2.22 | -3.27 | -0.58 | -1.07 |
| 2017 | 0.46 | 1.09 | 0.43 | 1.47 | 0.29 | 1.03 | 0.52 |
| 2018 | 0.03 | 0.49 | -0.15 | -0.37 | -1.52 | 0.28 | -0.24 |
| 2019 | -0.18 | 0.75 | 0.17 | -0.06 | -1.09 | -0.49 | -0.94 |
| 2020 | -0.01 | -0.40 | -0.71 | -0.17 | -0.77 | -0.62 | -0.85 |
| 2021 | 0.26 | 1.50 | 1.02 | 0.58 | -0.27 | 1.71 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.02

- Top 1% of name-days: 3488% of the gross P&L (13% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.08% against -0.03%).
- Against the market: long side 0.54% a year (Sharpe 0.41), short side -0.58% (Sharpe -0.46; positive = its names lagged the market); long share -1748%. Raw: long 8.42%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -63% | 0.02% | 0.02 | 0.29 |
| mid | 604% | -0.15% | -0.18 | 0.31 |
| high | -441% | 0.11% | 0.13 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.068% | -270.9% | 1487 |
| SIG@2004-11-16 | SIG | -0.055% | 217.3% | 2505 |
| MU@2004-01-02 | MU | 0.044% | -173.8% | 2259 |
| NRG@2004-03-25 | NRG | -0.044% | 173.1% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.043% | 168.4% | 2054 |
| FSLR@2006-11-17 | FSLR | 0.040% | -160.2% | 2515 |
| EOG@2004-01-02 | EOG | 0.040% | -160.1% | 2517 |
| GCI@2004-01-02 | TGNA | 0.040% | -157.2% | 2517 |
| MW@2004-01-02 | TLRD | -0.038% | 149.2% | 1948 |
| STRP@2013-08-01 |  | -0.038% | 149.0% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2406% | 95.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00156 | 146.0% | 0.2275% | -90.2% |  |
| 2012-09-06 | MW@2004-01-02 | MW | -0.01147 | 18.7% | -0.2143% | 85.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00162 | 120.1% | -0.1941% | 76.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00103 | 168.1% | 0.1731% | -68.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1702% | -67.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00180 | 92.5% | 0.1666% | -66.0% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | -0.00964 | 17.3% | -0.1663% | 66.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00173 | 95.9% | -0.1660% | 65.8% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | -0.01074 | 15.1% | -0.1617% | 64.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 303% of the gross P&L (12% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.31% against -0.27%).
- Against the market: long side 0.54% a year (Sharpe 0.43), short side -0.82% (Sharpe -0.64; positive = its names lagged the market); long share -197%. Raw: long 8.42%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.01% | 0.01 | 0.29 |
| mid | 45% | -0.12% | -0.14 | 0.31 |
| high | 58% | -0.15% | -0.18 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.093% | -34.8% | 2270 |
| KMRT@2004-01-02 | SHLD | 0.090% | -33.7% | 1333 |
| CHS@2004-01-02 | CHS | -0.065% | 24.3% | 1206 |
| ESPR@2013-06-26 | ESPR | -0.046% | 17.3% | 1412 |
| HAL@2004-01-02 | HAL | 0.040% | -14.9% | 2316 |
| SIG@2004-11-16 | SIG | -0.039% | 14.8% | 2267 |
| NRG@2004-03-25 | NRG | -0.039% | 14.5% | 2263 |
| RDUS@2014-06-06 | RDUS | 0.039% | -14.5% | 1511 |
| EOG@2004-01-02 | EOG | 0.038% | -14.3% | 2288 |
| ALK@2004-01-02 | ALK | -0.038% | 14.3% | 2154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-22 | CHS@2004-01-02 | CHS | -0.01814 | 16.6% | -0.3017% | 11.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2277% | -8.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00149 | 151.2% | -0.2257% | 8.5% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | 0.00846 | -21.7% | -0.1833% | 6.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00187 | 91.1% | -0.1700% | 6.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00114 | 146.0% | 0.1662% | -6.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1659% | -6.2% |  |
| 2012-10-25 | PSSI@2004-01-02 | PSSI | -0.00512 | 32.3% | -0.1652% | 6.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00144 | 114.4% | -0.1647% | 6.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1632% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.03 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **10,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
