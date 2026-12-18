# r2_nw8_soft_news_reversal__softlist

Minus z[k] where k was SOFTONLY or LIST-only (written about, nothing hard or analyst), |z[k]| >= 1, decayed over k+1 .. k+5, gated.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.04 / -0.83 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.29 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 22% / -50% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.81% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.29 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.44 | -0.40 |
| residual Sharpe after momentum and reversal | -0.04 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.31 |
| rank IC x 100 | -0.04 | 0.01 |
| IC t-stat | -0.81 | 0.23 |
| P&L t-stat, gross, unsmoothed | -1.39 | -1.41 |
| Sharpe, gross, best-net half-life | 0.20 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.01 |
| best-net half-life | 40 | 60 |
| style R² | 0.30 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **-0.04** | -0.11 | 0.31 | 0.25 |
| unsmoothed (h0) | -0.44 | -0.83 | 0.03 | 0.66 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.23 | -0.04 | -0.05 | 0.03 | 0.17 | -0.27 | -0.39 | -0.07 | -0.21 | 0.07 | 0.22 | 0.19 | 0.16 | 0.01 | 0.30 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | -0.44 | -12.98% | 10.04% | 79.7% |
| 2 | -1.23 | -0.09 | -5.40% | 4.75% | 37.7% |
| 5 | -0.80 | 0.09 | -2.75% | 2.79% | 22.2% |
| 10 | -0.50 | 0.19 | -1.45% | 1.76% | 14.0% |
| 20 | -0.30 | 0.25 | -0.75% | 1.13% | 8.9% |
| 40 | -0.24 | 0.20 | -0.57% | 0.79% | 6.3% |
| 60 | -0.26 | 0.15 | -0.59% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.00 | -0.03 | 0.05 | 0.07 | 0.09 | 0.05 | 0.08 | -0.00 | 0.05 | 0.12 | 0.09 | -0.00 | 0.03 | 0.11 | 0.05 | 0.04 | 0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.89 | -1.42 | -1.93 | -3.66 | -0.57 | -0.99 |
| 2013 | 0.03 | 1.13 | 0.48 | -0.10 | -2.16 | 0.92 | 0.41 |
| 2014 | -0.00 | -0.63 | -1.33 | -2.81 | -4.60 | -0.17 | -0.77 |
| 2015 | -0.12 | -0.81 | -1.39 | -0.10 | -1.93 | -0.76 | -1.23 |
| 2016 | -0.02 | 0.28 | -0.29 | -0.11 | -1.77 | 0.47 | -0.02 |
| 2017 | -0.30 | 0.56 | -0.08 | -0.59 | -2.47 | 0.64 | 0.15 |
| 2018 | 0.21 | 1.72 | 0.82 | 1.62 | -0.52 | 1.10 | 0.37 |
| 2019 | -0.23 | -0.55 | -1.13 | -0.82 | -2.63 | -0.71 | -1.17 |
| 2020 | -0.09 | 0.55 | 0.21 | 0.44 | -0.75 | 0.53 | 0.24 |
| 2021 | 0.16 | 1.42 | 0.85 | -0.16 | -1.54 | 0.62 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: -11% of the gross P&L (22% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.69% against 0.63%).
- Against the market: long side -0.42% a year (Sharpe -0.19), short side 1.06% (Sharpe 0.54; positive = its names lagged the market); long share -66%. Raw: long 7.43%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | -0.34% | -0.28 | 0.23 |
| mid | 48% | 0.31% | 0.23 | 0.30 |
| high | 106% | 0.67% | 0.48 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BODY@2010-10-15 | BODY | -0.120% | -19.1% | 398 |
| ESPR@2013-06-26 | ESPR | -0.084% | -13.4% | 1762 |
| IFRX@2017-11-08 | IFRX | 0.082% | 13.0% | 20 |
| ZYNE@2015-08-05 | ZYNE | -0.074% | -11.8% | 595 |
| CLVS@2011-11-16 | CLVS | 0.068% | 10.7% | 1856 |
| OSG@2004-01-02 | OSG | -0.065% | -10.3% | 210 |
| NVAX@2004-01-02 | NVAX | 0.064% | 10.1% | 977 |
| X@2004-01-02 | X | -0.063% | -10.1% | 2517 |
| MRO@2004-01-02 | MRO | -0.063% | -10.0% | 2421 |
| TNDM@2013-11-14 | TNDM | -0.061% | -9.7% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.02278 | -48.6% | -1.1062% | -17.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00962 | -91.8% | 0.8834% | 14.0% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00965 | -84.5% | 0.8157% | 13.0% | yes |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01106 | 47.2% | -0.5216% | -8.3% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00793 | -62.2% | -0.4927% | -7.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00621 | 74.1% | -0.4607% | -7.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00373 | 121.7% | 0.4539% | 7.2% |  |
| 2013-01-11 | DNDN@2004-01-02 | DNDN | -0.02054 | 21.0% | -0.4309% | -6.8% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01901 | -21.1% | 0.4002% | 6.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.01354 | -29.0% | 0.3921% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 87% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -2.33% against -2.69%).
- Against the market: long side -3.04% a year (Sharpe -0.61), short side 0.36% (Sharpe 0.08; positive = its names lagged the market); long share 113%. Raw: long 4.82%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | -2.08% | -0.61 | 0.20 |
| mid | 4% | -0.11% | -0.03 | 0.27 |
| high | 19% | -0.50% | -0.14 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSG@2004-01-02 | OSG | -0.317% | 11.8% | 13 |
| AVN@2004-01-02 | AVNR | -0.272% | 10.1% | 11 |
| QSC@2004-01-02 | QCOR | -0.256% | 9.5% | 154 |
| ESPR@2013-06-26 | ESPR | -0.245% | 9.1% | 233 |
| KRYS@2017-09-20 | KRYS | 0.239% | -8.9% | 46 |
| OSTK@2004-01-02 | OSTK | -0.238% | 8.8% | 431 |
| MU@2004-01-02 | MU | 0.226% | -8.4% | 731 |
| P@2011-06-15 | P | 0.221% | -8.2% | 466 |
| AIMT@2015-08-06 | AIMT | 0.212% | -7.9% | 136 |
| WATT@2014-03-28 | WATT | 0.207% | -7.7% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.03291 | 85.3% | -2.8075% | 10.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.02103 | 121.7% | 2.5579% | -9.5% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.05583 | -38.4% | 2.1434% | -8.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.01043 | 171.6% | 1.7900% | -6.7% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.04686 | -36.7% | -1.7186% | 6.4% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.05186 | -30.5% | -1.5793% | 5.9% |  |
| 2013-12-16 | AER@2006-11-21 | AER | -0.04226 | 33.1% | -1.3966% | 5.2% |  |
| 2016-08-16 | HAIN@2004-01-02 | HAIN | -0.05213 | -26.3% | 1.3715% | -5.1% |  |
| 2016-05-12 | LXU@2004-01-02 | LXU | -0.03856 | 34.3% | -1.3243% | 4.9% |  |
| 2012-10-16 | OSG@2004-01-02 | OSG | 0.04763 | -27.3% | -1.2989% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.10 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **66,509**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
