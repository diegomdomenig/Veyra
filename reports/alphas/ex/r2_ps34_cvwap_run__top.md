# r2_ps34_cvwap_run__top

Main within the more liquid half.

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 16.9% |
| cost-model cost a year | 3.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.91% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.04 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.81 |
| residual Sharpe after momentum and reversal | 0.97 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.06 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 1.82 | 1.71 |
| P&L t-stat, gross, unsmoothed | 2.69 | 2.26 |
| Sharpe, gross, best-net half-life | 0.90 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.15 |
| best-net half-life | 10 | 5 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **0.97** | -0.03 | 0.47 | 0.47 |
| unsmoothed (h0) | 1.03 | 0.72 | -0.03 | 0.45 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.23 | 0.01 | -0.13 | 0.10 | 0.22 | -0.24 | -0.51 | -0.15 | -0.18 | 0.13 | 0.22 | 0.19 | 0.18 | -0.07 | 0.41 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | 1.03 | -5.95% | 8.36% | 66.4% |
| 2 | -0.58 | 1.22 | -1.46% | 4.32% | 34.3% |
| 5 | -0.08 | 1.17 | -0.20% | 2.95% | 23.4% |
| 10 | -0.02 | 0.90 | -0.06% | 2.13% | 16.9% |
| 20 | -0.11 | 0.55 | -0.29% | 1.52% | 12.0% |
| 40 | -0.15 | 0.31 | -0.45% | 1.08% | 8.6% |
| 60 | -0.16 | 0.23 | -0.46% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.20 | 0.14 | 0.15 | 0.14 | 0.10 | 0.02 | 0.09 | 0.05 | 0.10 | 0.17 | 0.03 | -0.02 | -0.09 | -0.05 | -0.08 | -0.13 | -0.07 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.80 | -0.97 | 1.91 | -3.37 | 1.96 | 0.67 |
| 2013 | 0.71 | 3.09 | -0.18 | 3.35 | -2.71 | 2.00 | 0.53 |
| 2014 | -0.21 | 0.29 | -2.00 | -1.02 | -5.54 | -0.44 | -1.60 |
| 2015 | 0.23 | 1.22 | -0.90 | 1.43 | -2.78 | 0.04 | -0.96 |
| 2016 | 0.05 | 0.99 | -1.27 | 1.01 | -3.20 | 0.47 | -0.61 |
| 2017 | 0.31 | 1.55 | -1.25 | 2.27 | -3.32 | 0.12 | -1.16 |
| 2018 | -0.25 | -0.60 | -3.19 | -0.99 | -6.16 | -0.09 | -1.21 |
| 2019 | -0.02 | 2.06 | -0.39 | 0.20 | -4.77 | 2.81 | 1.69 |
| 2020 | 0.49 | 1.74 | 0.81 | 2.37 | 0.72 | 0.77 | 0.25 |
| 2021 | -0.21 | 1.28 | -0.07 | 0.27 | -2.20 | 1.93 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.14% against 3.10%).
- Against the market: long side 1.61% a year (Sharpe 0.76), short side 1.49% (Sharpe 0.71; positive = its names lagged the market); long share 52%. Raw: long 9.49%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.13 | 0.00 |
| mid | 52% | 1.60% | 1.27 | 0.34 |
| high | 48% | 1.50% | 0.80 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.091% | -2.9% | 2327 |
| PBYI@2012-10-19 | PBYI | -0.090% | -2.9% | 1651 |
| OAS@2010-06-17 | OAS | 0.051% | 1.6% | 1907 |
| BMRN@2004-01-02 | BMRN | 0.048% | 1.5% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.048% | -1.5% | 518 |
| DVN@2004-01-02 | DVN | -0.047% | -1.5% | 2517 |
| PKw@2016-12-13 | PK | -0.044% | -1.4% | 1026 |
| SIG@2004-11-16 | SIG | 0.044% | 1.4% | 2517 |
| PENN@2004-01-02 | PENN | 0.043% | 1.4% | 2011 |
| LBTYK@2005-09-07 | LBTYK | 0.043% | 1.4% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00313 | 95.2% | -0.2981% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00140 | 199.7% | -0.2798% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00093 | 295.4% | -0.2762% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00189 | 140.1% | 0.2650% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00232 | 103.9% | 0.2408% | 0.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00267 | 77.5% | 0.2070% | 0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00283 | 65.5% | -0.1851% | -0.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00270 | 67.9% | -0.1832% | -0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00202 | -86.4% | 0.1747% | 0.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00161 | 108.0% | -0.1744% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.74% against 2.66%).
- Against the market: long side 1.42% a year (Sharpe 0.67), short side 1.25% (Sharpe 0.59; positive = its names lagged the market); long share 53%. Raw: long 9.30%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 52% | 1.39% | 1.09 | 0.34 |
| high | 48% | 1.27% | 0.68 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.074% | -2.8% | 2224 |
| PBYI@2012-10-19 | PBYI | -0.065% | -2.5% | 1276 |
| CLF@2004-01-02 | CLF | -0.053% | -2.0% | 2219 |
| GME@2004-01-02 | GME | -0.052% | -1.9% | 2249 |
| STMP@2004-01-02 |  | -0.050% | -1.9% | 1424 |
| BMRN@2004-01-02 | BMRN | 0.047% | 1.8% | 2515 |
| PENN@2004-01-02 | PENN | 0.045% | 1.7% | 1543 |
| FOLD@2007-05-31 | FOLD | 0.042% | 1.6% | 860 |
| GBT@2015-08-12 | GBT | 0.042% | 1.6% | 941 |
| LAZ@2005-05-05 | LAZ | 0.040% | 1.5% | 1653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00165 | 199.7% | -0.3294% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00321 | 95.2% | -0.3058% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00299 | 99.8% | -0.2982% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00276 | 92.7% | -0.2557% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2463% | 0.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00344 | 67.9% | -0.2335% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00155 | 140.1% | 0.2174% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2033% | -0.8% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00366 | -52.4% | -0.1918% | -0.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00266 | 71.9% | -0.1912% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.27 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **81,335**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
