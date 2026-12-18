# r2_al62_tech_peer_momentum__xind_l2_1530_xown_strict

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), peers outside own 2-digit SIC, residual on own; patents matched by exact name only (catalogue D7).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.59 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.59 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 13% / 34% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.93 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -2.39 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 16.4% |
| cost-model cost a year | 9.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.57% / -1.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.72 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.72 |
| residual Sharpe after momentum and reversal | 0.59 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.78 |
| rank IC x 100 | 0.14 | 0.21 |
| IC t-stat | 1.07 | 1.49 |
| P&L t-stat, gross, unsmoothed | 1.61 | 2.31 |
| Sharpe, gross, best-net half-life | 0.43 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.28 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.59** | 0.01 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.51 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | 0.02 | -0.01 | 0.01 | -0.03 | 0.14 | 0.01 | 0.07 | 0.02 | -0.06 | -0.06 | -0.06 | -0.04 | 0.04 | 0.02 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.83 | 0.50 | -11.11% | 12.33% | 97.8% |
| 2 | -1.93 | 0.53 | -5.85% | 7.20% | 57.2% |
| 5 | -1.29 | 0.45 | -3.84% | 4.95% | 39.3% |
| 10 | -0.89 | 0.40 | -2.70% | 3.65% | 29.0% |
| 20 | -0.56 | 0.39 | -1.75% | 2.71% | 21.5% |
| 40 | -0.27 | 0.43 | -0.88% | 2.06% | 16.4% |
| 60 | -0.27 | 0.35 | -0.90% | 1.80% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | -0.14 | 0.05 | 0.26 | 0.14 | 0.02 | -0.06 | -0.04 | -0.15 | 0.03 | 0.07 | 0.02 | -0.12 | 0.17 | -0.04 | -0.13 | -0.02 | -0.17 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | -1.02 | -3.84 | 0.36 | -4.42 | -0.12 | -0.74 |
| 2013 | 0.56 | 2.02 | -0.94 | 2.80 | -2.52 | 1.70 | 0.79 |
| 2014 | 0.39 | 1.44 | -1.49 | 1.56 | -3.67 | -0.07 | -0.99 |
| 2015 | -0.23 | 0.94 | -1.70 | -0.79 | -5.16 | 1.23 | 0.58 |
| 2016 | -0.01 | 0.61 | -1.92 | -0.58 | -5.02 | -0.01 | -0.84 |
| 2017 | 0.48 | 0.53 | -2.20 | 0.45 | -4.42 | 0.91 | 0.06 |
| 2018 | -0.08 | 0.81 | -1.73 | 0.37 | -4.21 | 0.13 | -0.66 |
| 2019 | -0.27 | 0.09 | -2.49 | -1.03 | -6.24 | 0.56 | -0.21 |
| 2020 | -0.03 | -0.35 | -2.02 | 0.99 | -1.85 | 0.11 | -0.36 |
| 2021 | 0.35 | 1.00 | -1.33 | 1.03 | -2.97 | 0.51 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: 27% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.70% against 1.60%).
- Against the market: long side 2.14% a year (Sharpe 0.65), short side -0.51% (Sharpe -0.16; positive = its names lagged the market); long share 131%. Raw: long 9.99%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.88% | 0.50 | 0.32 |
| mid | 6% | 0.10% | 0.06 | 0.33 |
| high | 38% | 0.62% | 0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.235% | 14.7% | 1570 |
| GB@2004-01-02 | ITGR | -0.127% | -7.9% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.125% | 7.8% | 2517 |
| ITRI@2004-01-02 | ITRI | 0.112% | 7.0% | 2517 |
| ROG@2004-01-02 | ROG | -0.108% | -6.7% | 2014 |
| AZPN@2004-01-02 | AZPN | 0.106% | 6.6% | 2516 |
| IIVI@2004-01-02 | IIVI | 0.105% | 6.6% | 1803 |
| CEMP@2012-02-03 | CEMP | -0.101% | -6.3% | 327 |
| MNTA@2004-06-22 | MNTA | 0.101% | 6.3% | 2185 |
| UEIC@2004-01-02 | UEIC | 0.100% | 6.2% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00511 | 230.9% | 1.1789% | 7.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00400 | 199.7% | -0.7997% | -5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00773 | 87.7% | -0.6778% | -4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00426 | 140.1% | 0.5971% | 3.7% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | -0.01072 | 43.1% | -0.4627% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00249 | 172.2% | 0.4291% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00289 | 145.0% | 0.4193% | 2.6% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00649 | -58.1% | 0.3769% | 2.4% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00662 | 56.9% | -0.3769% | -2.4% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00861 | 42.4% | 0.3654% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.54% against 1.46%).
- Against the market: long side 2.31% a year (Sharpe 0.73), short side -0.85% (Sharpe -0.27; positive = its names lagged the market); long share 158%. Raw: long 10.19%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.42% | 0.25 | 0.32 |
| mid | 26% | 0.37% | 0.21 | 0.33 |
| high | 46% | 0.67% | 0.49 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.158% | 10.8% | 1558 |
| SSYS@2004-01-02 | SSYS | -0.148% | -10.1% | 2307 |
| GB@2004-01-02 | ITGR | -0.127% | -8.7% | 2517 |
| FLDM@2011-02-10 | FLDM | -0.106% | -7.3% | 881 |
| OSTK@2004-01-02 | OSTK | -0.105% | -7.2% | 1654 |
| CEMP@2012-02-03 | CEMP | -0.103% | -7.0% | 315 |
| UEIC@2004-01-02 | UEIC | 0.102% | 7.0% | 2433 |
| AZPN@2004-01-02 | AZPN | 0.097% | 6.6% | 2516 |
| PLT@2004-01-02 | POLY | -0.095% | -6.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.093% | 6.4% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00415 | 230.9% | 0.9579% | 6.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00499 | 112.2% | -0.5595% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00264 | 199.7% | -0.5273% | -3.6% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | 0.00908 | -57.4% | -0.5212% | -3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00298 | 168.1% | -0.5003% | -3.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00499 | 91.1% | 0.4542% | 3.1% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00552 | 67.1% | -0.3701% | -2.5% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00837 | 42.4% | 0.3552% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00180 | 193.5% | -0.3474% | -2.4% |  |
| 2015-09-30 | ESPR@2013-06-26 | ESPR | 0.01203 | 28.7% | 0.3453% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.23 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **57,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
