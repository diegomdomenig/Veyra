# r2_al62_tech_peer_momentum__large

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers; names in the upper half of the universe by 63-session dollar volume only.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 15% / 60% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.63% / -0.95% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.12 |
| residual Sharpe after momentum and reversal | 0.49 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.30 |
| rank IC x 100 | -0.02 | -0.07 |
| IC t-stat | -0.17 | -0.43 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.39 |
| Sharpe, gross, best-net half-life | 0.54 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.49** | 0.25 | -0.05 | 0.13 |
| unsmoothed (h0) | -0.10 | 0.04 | 0.04 | -0.16 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.12 | 0.01 | -0.00 | -0.02 | 0.35 | 0.07 | 0.15 | 0.08 | -0.14 | -0.17 | -0.18 | -0.17 | 0.15 | 0.15 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | -0.10 | -4.45% | 3.91% | 31.1% |
| 2 | -0.83 | -0.07 | -2.27% | 1.84% | 14.6% |
| 5 | -0.56 | 0.02 | -1.54% | 1.33% | 10.5% |
| 10 | -0.26 | 0.20 | -0.74% | 1.06% | 8.4% |
| 20 | 0.03 | 0.40 | 0.08% | 0.84% | 6.7% |
| 40 | 0.21 | 0.52 | 0.65% | 0.68% | 5.4% |
| 60 | 0.26 | 0.54 | 0.83% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.08 | -0.08 | -0.09 | -0.03 | 0.03 | 0.08 | 0.05 | 0.10 | 0.10 | 0.18 | 0.33 | 0.36 | 0.38 | 0.36 | 0.38 | 0.31 | 0.35 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.25 | 0.95 | -0.66 | -2.34 | 1.25 | 0.95 |
| 2013 | 0.42 | 1.94 | 1.61 | 0.96 | -0.94 | 1.94 | 1.61 |
| 2014 | 0.20 | 0.59 | 0.35 | 0.87 | -0.55 | 0.59 | 0.35 |
| 2015 | 0.24 | 0.58 | 0.35 | 0.14 | -1.38 | 0.58 | 0.35 |
| 2016 | -0.76 | -0.13 | -0.52 | -1.75 | -3.33 | -0.13 | -0.52 |
| 2017 | 0.20 | 0.01 | -0.33 | 0.88 | -0.98 | 0.01 | -0.33 |
| 2018 | 0.39 | 0.67 | 0.41 | 0.21 | -1.50 | 0.67 | 0.41 |
| 2019 | -0.32 | -0.15 | -0.46 | -0.12 | -1.81 | -0.15 | -0.46 |
| 2020 | -0.22 | 0.02 | -0.19 | -0.02 | -1.12 | 0.02 | -0.19 |
| 2021 | -0.19 | 0.86 | 0.62 | -1.26 | -2.73 | 0.86 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -8% of the gross P&L (15% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.30% against 1.68%).
- Against the market: long side 2.63% a year (Sharpe 0.71), short side -0.95% (Sharpe -0.32; positive = its names lagged the market); long share 156%. Raw: long 10.48%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.12% | 0.23 | 0.01 |
| mid | 21% | 0.36% | 0.17 | 0.35 |
| high | 71% | 1.20% | 0.59 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.145% | 8.6% | 653 |
| INHX@2004-06-04 |  | 0.145% | 8.6% | 39 |
| IMMU@2004-01-02 |  | 0.136% | 8.1% | 775 |
| ARQL@2004-01-02 |  | 0.135% | 8.0% | 122 |
| PBYI@2012-10-19 | PBYI | 0.134% | 8.0% | 1444 |
| SNTA@2007-02-06 | MDGL | -0.128% | -7.6% | 354 |
| SPWRA@2008-09-30 | SPWR | 0.119% | 7.1% | 1891 |
| MRNA@2018-12-07 | MRNA | 0.112% | 6.7% | 524 |
| TDSC@2004-01-02 | DDD | 0.107% | 6.4% | 2024 |
| LRCX@2004-01-02 | LRCX | 0.106% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00652 | 295.4% | 1.9256% | 11.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00955 | 140.1% | 1.3379% | 8.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00834 | 145.0% | -1.2091% | -7.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01121 | 103.9% | 1.1642% | 6.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00943 | 69.2% | 0.6525% | 3.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00902 | 70.5% | -0.6367% | -3.8% |  |
| 2020-03-19 | POL@2004-01-02 | POL | -0.01692 | 32.0% | -0.5411% | -3.2% |  |
| 2020-03-18 | POL@2004-01-02 | POL | -0.01677 | -32.2% | 0.5407% | 3.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00515 | 99.8% | 0.5142% | 3.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00548 | 87.3% | -0.4786% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -198% of the gross P&L (12% of the absolute contributions); top 10 names: -181%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.43% against -0.28%).
- Against the market: long side 1.19% a year (Sharpe 0.34), short side -1.47% (Sharpe -0.46; positive = its names lagged the market); long share -416%. Raw: long 9.03%, short -9.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | -26% | 0.07% | 0.05 | 0.26 |
| high | 126% | -0.36% | -0.17 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.206% | -73.0% | 1237 |
| TDSC@2004-01-02 | DDD | 0.119% | -42.3% | 1798 |
| SABR@2014-04-17 | SABR | -0.114% | 40.6% | 1034 |
| VRX@2004-01-02 | BHC | 0.113% | -40.2% | 2348 |
| ICPT@2012-10-11 | ICPT | 0.108% | -38.2% | 1716 |
| GT@2004-01-02 | GT | -0.090% | 32.1% | 2351 |
| FCEL@2004-01-02 | FCEL | 0.086% | -30.7% | 272 |
| PCYC@2004-01-02 |  | -0.086% | 30.6% | 753 |
| TRMB@2004-01-02 | TRMB | 0.085% | -30.2% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.083% | -29.5% | 869 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00592 | 295.4% | 1.7482% | -62.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00510 | 140.1% | 0.7142% | -25.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00590 | 112.2% | -0.6620% | 23.5% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00854 | 51.9% | -0.4430% | 15.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00642 | 67.6% | -0.4342% | 15.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00430 | 99.8% | 0.4288% | -15.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00559 | 70.5% | -0.3941% | 14.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00464 | 73.9% | -0.3426% | 12.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00605 | 54.5% | 0.3293% | -11.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00630 | -48.0% | -0.3026% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.10 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **59,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
