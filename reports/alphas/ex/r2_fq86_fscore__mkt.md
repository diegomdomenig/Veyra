# r2_fq86_fscore__mkt

The F-score neutralised to market and styles instead of industry: the checks are absolute (signs and own changes), not industry-relative.

Family FU-Q, catalogue idea FQ86; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.02 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -577% / 11% / -55% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.86 |
| IC t-stat (Newey-West, 10 lags) | 5.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 5.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.77.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.03 |
| residual Sharpe after momentum and reversal | -0.02 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.16 |
| rank IC x 100 | 0.61 | 0.86 |
| IC t-stat | 5.81 | 5.59 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.09 |
| Sharpe, gross, best-net half-life | 0.15 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.47 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **-0.02** | 0.12 | 0.03 | 0.09 |
| unsmoothed (h0) | 0.15 | -0.02 | 0.12 | 0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | -0.29 | -0.01 | 0.04 | -0.15 | 0.24 | -0.06 | 0.01 | 0.25 | -0.02 | 0.03 | 0.47 | 0.13 | 0.06 | 0.47 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.15 | -0.30% | 0.42% | 3.3% |
| 2 | -0.17 | 0.09 | -0.40% | 0.37% | 2.9% |
| 5 | -0.20 | 0.06 | -0.47% | 0.35% | 2.8% |
| 10 | -0.23 | 0.03 | -0.53% | 0.33% | 2.6% |
| 20 | -0.26 | -0.01 | -0.59% | 0.32% | 2.5% |
| 40 | -0.22 | 0.01 | -0.51% | 0.29% | 2.3% |
| 60 | -0.21 | 0.02 | -0.49% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.58 | 0.56 | 0.55 | 0.55 | 0.54 | 0.53 | 0.54 | 0.52 | 0.51 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 | 0.50 | 0.49 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | -0.27 | -0.81 | -0.27 | -0.81 | -0.27 | -0.81 |
| 2013 | 0.45 | 0.03 | -0.46 | 0.03 | -0.46 | 0.03 | -0.46 |
| 2014 | 0.69 | 0.23 | -0.15 | 0.23 | -0.15 | 0.23 | -0.15 |
| 2015 | 0.54 | 0.27 | -0.08 | 0.27 | -0.08 | 0.27 | -0.08 |
| 2016 | 0.56 | -0.13 | -0.48 | -0.13 | -0.48 | -0.13 | -0.48 |
| 2017 | 0.98 | 0.44 | 0.10 | 0.44 | 0.10 | 0.44 | 0.10 |
| 2018 | 0.76 | 0.71 | 0.37 | 0.71 | 0.37 | 0.71 | 0.37 |
| 2019 | -0.03 | -1.50 | -1.86 | -1.50 | -1.86 | -1.50 | -1.86 |
| 2020 | 0.05 | -0.85 | -1.03 | -0.85 | -1.03 | -0.85 | -1.03 |
| 2021 | 1.56 | 2.14 | 1.95 | 2.14 | 1.95 | 2.14 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: -577% of the gross P&L (11% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.68% against 0.37%).
- Against the market: long side 0.39% a year (Sharpe 0.26), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 114%. Raw: long 8.27%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.25% | 0.23 | 0.31 |
| mid | 45% | 0.16% | 0.15 | 0.33 |
| high | -13% | -0.05% | -0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.065% | -17.7% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.059% | -16.1% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.045% | -12.4% | 2392 |
| GME@2004-01-02 | GME | 0.044% | 12.0% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.040% | 10.8% | 442 |
| NFLX@2004-01-02 | NFLX | -0.039% | -10.7% | 2517 |
| REGN@2004-01-02 | REGN | -0.038% | -10.4% | 2517 |
| HTI@2004-11-01 | HALO | -0.036% | -9.9% | 2402 |
| NVAX@2004-01-02 | NVAX | -0.036% | -9.8% | 985 |
| BOOT@2014-10-30 | BOOT | 0.035% | 9.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2448% | -6.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00111 | 199.7% | -0.2214% | -6.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2197% | -6.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2098% | -5.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00083 | 172.2% | -0.1422% | -3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1371% | -3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1309% | -3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00108 | 119.6% | -0.1289% | -3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00133 | 95.2% | -0.1269% | -3.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1262% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.67 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **83,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
