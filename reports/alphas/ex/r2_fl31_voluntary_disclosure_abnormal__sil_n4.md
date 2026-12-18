# r2_fl31_voluntary_disclosure_abnormal__sil_n4

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for firms with 4+ voluntary 8-Ks on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 15% / 25% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | -0.02 |
| residual Sharpe after momentum and reversal | 0.78 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.34 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 0.99 | 0.40 |
| P&L t-stat, gross, unsmoothed | 0.57 | -0.07 |
| Sharpe, gross, best-net half-life | 0.66 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.78** | 0.01 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.17 | 0.25 | 0.02 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.09 | -0.01 | 0.04 | -0.26 | 0.05 | 0.13 | -0.01 | 0.10 | 0.03 | -0.03 | 0.01 | -0.09 | -0.05 | 0.10 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.17 | -1.29% | 1.28% | 10.1% |
| 2 | -0.61 | 0.22 | -0.83% | 0.87% | 6.9% |
| 5 | -0.46 | 0.25 | -0.61% | 0.70% | 5.6% |
| 10 | -0.27 | 0.35 | -0.36% | 0.58% | 4.6% |
| 20 | -0.04 | 0.48 | -0.06% | 0.47% | 3.7% |
| 40 | 0.14 | 0.59 | 0.20% | 0.38% | 3.0% |
| 60 | 0.25 | 0.66 | 0.36% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.07 | 0.08 | 0.09 | 0.09 | 0.08 | 0.06 | 0.06 | 0.08 | 0.09 | 0.11 | 0.10 | 0.07 | 0.07 | 0.10 | 0.09 | 0.10 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.64 | 0.21 | -0.11 | -1.43 | 0.64 | 0.21 |
| 2013 | -0.16 | 0.10 | -0.44 | -0.66 | -2.18 | 0.10 | -0.44 |
| 2014 | 0.08 | 0.94 | 0.48 | -0.20 | -1.62 | 0.94 | 0.48 |
| 2015 | -0.07 | -0.09 | -0.56 | 0.23 | -1.00 | -0.09 | -0.56 |
| 2016 | 0.10 | 1.11 | 0.71 | 0.74 | -0.34 | 1.11 | 0.71 |
| 2017 | -0.08 | -0.39 | -0.88 | -0.11 | -1.26 | -0.39 | -0.88 |
| 2018 | 0.24 | 2.71 | 2.25 | 1.64 | 0.50 | 2.71 | 2.25 |
| 2019 | -0.15 | 0.22 | -0.22 | -0.65 | -1.71 | 0.22 | -0.22 |
| 2020 | 0.06 | 0.86 | 0.54 | 0.61 | -0.24 | 0.86 | 0.54 |
| 2021 | 0.25 | 0.39 | 0.05 | -0.07 | -0.94 | 0.39 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 13% of the gross P&L (15% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.84% against 0.96%).
- Against the market: long side 0.53% a year (Sharpe 0.52), short side 0.44% (Sharpe 0.37; positive = its names lagged the market); long share 54%. Raw: long 8.39%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.66% | 0.65 | 0.30 |
| mid | 34% | 0.32% | 0.31 | 0.32 |
| high | -2% | -0.02% | -0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.090% | 9.4% | 525 |
| AVII@2004-01-02 | SRPT | 0.061% | 6.3% | 2328 |
| GME@2004-01-02 | GME | -0.051% | -5.3% | 2285 |
| LRCX@2004-01-02 | LRCX | 0.048% | 5.0% | 2517 |
| STRP@2013-08-01 |  | 0.048% | 5.0% | 565 |
| MELI@2007-08-10 | MELI | 0.048% | 5.0% | 2425 |
| AMC@2013-12-18 | AMC | -0.048% | -5.0% | 1305 |
| PBYI@2012-10-19 | PBYI | 0.045% | 4.7% | 1951 |
| CVNA@2017-04-28 | CVNA | -0.043% | -4.4% | 670 |
| POOL@2004-01-02 | POOL | 0.043% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00330 | 199.7% | 0.6586% | 6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00217 | 295.4% | 0.6406% | 6.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00161 | 171.6% | -0.2763% | -2.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00298 | 92.5% | -0.2753% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2127% | -2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00208 | 101.1% | 0.2106% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00141 | 145.0% | -0.2042% | -2.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00235 | 86.9% | 0.2042% | 2.1% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00304 | 65.8% | -0.2002% | -2.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00239 | -81.4% | 0.1944% | 2.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -13% of the gross P&L (12% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.19% against 0.24%).
- Against the market: long side -0.12% a year (Sharpe -0.11), short side 0.37% (Sharpe 0.32; positive = its names lagged the market); long share -48%. Raw: long 7.74%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 181% | 0.43% | 0.48 | 0.29 |
| mid | -21% | -0.05% | -0.05 | 0.32 |
| high | -60% | -0.14% | -0.17 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.070% | 29.1% | 1009 |
| GME@2004-01-02 | GME | -0.057% | -23.9% | 1406 |
| PRTA@2012-12-21 | PRTA | 0.050% | 20.9% | 1083 |
| NLNK@2011-11-11 | NLNK | -0.050% | -20.8% | 1049 |
| STRP@2013-08-01 |  | 0.048% | 20.1% | 557 |
| X@2004-01-02 | X | 0.047% | 19.6% | 2423 |
| ESPR@2013-06-26 | ESPR | 0.045% | 18.9% | 1609 |
| ITCI@2014-01-31 | ITCI | -0.045% | -18.7% | 1595 |
| SM@2004-01-02 | SM | 0.044% | 18.2% | 2307 |
| IMGN@2004-01-02 | IMGN | 0.044% | 18.2% | 1280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00221 | 230.9% | 0.5099% | 21.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00201 | 199.7% | 0.4021% | 16.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00159 | 193.5% | -0.3082% | -12.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00211 | 130.4% | 0.2749% | 11.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00171 | 151.2% | 0.2580% | 10.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2191% | -9.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00210 | -85.4% | -0.1793% | -7.5% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1792% | -7.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00191 | 92.5% | -0.1766% | -7.4% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00240 | 71.9% | 0.1727% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.08 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **32,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
