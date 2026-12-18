# r2_ps62_weekly_lag_cont__perp_top

__perp within the more liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.19** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.02 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.35 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.38 |
| Sharpe, net, traded one session later | -1.28 |
| Sharpe, net of the cost model ($100M) | -2.79 |
| annual return, net of 5 bps | -2.57% |
| daily turnover | 34.6% |
| cost-model cost a year | 8.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.89 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.68 | 0.42 |
| residual Sharpe after momentum and reversal | 1.02 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 0.98 |
| rank IC x 100 | 0.17 | 0.14 |
| IC t-stat | 2.42 | 1.31 |
| P&L t-stat, gross, unsmoothed | 2.35 | 1.44 |
| Sharpe, gross, best-net half-life | 0.91 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 | -1.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.19 | **1.02** | -0.04 | 0.20 | 0.13 |
| unsmoothed (h0) | 0.68 | 0.60 | 0.02 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | -0.00 | -0.04 | 0.04 | 0.03 | -0.20 | -0.21 | 0.02 | -0.15 | 0.09 | 0.13 | 0.09 | 0.07 | -0.01 | 0.12 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.06 | 0.68 | -17.88% | 19.14% | 151.9% |
| 2 | -6.18 | 0.88 | -14.52% | 16.32% | 129.5% |
| 5 | -4.80 | 1.03 | -11.11% | 13.23% | 105.0% |
| 10 | -3.54 | 1.15 | -7.85% | 10.16% | 80.6% |
| 20 | -2.38 | 1.19 | -5.08% | 7.37% | 58.5% |
| 40 | -1.49 | 1.06 | -3.22% | 5.27% | 41.8% |
| 60 | -1.14 | 0.91 | -2.57% | 4.36% | 34.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.07 | -0.03 | 0.03 | -0.07 | 0.04 | 0.04 | 0.06 | 0.02 | -0.10 | 0.01 | 0.10 | 0.09 | 0.08 | -0.09 | -0.10 | -0.01 | 0.06 | 0.11 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 1.11 | -1.89 | 2.32 | -9.65 | 0.70 | -0.52 |
| 2013 | 0.01 | 1.69 | -4.33 | 0.38 | -15.00 | 1.47 | -2.02 |
| 2014 | -0.08 | 0.74 | -3.62 | 0.13 | -10.68 | 0.77 | -1.58 |
| 2015 | 0.18 | 0.89 | -3.39 | 1.05 | -7.97 | 0.35 | -2.31 |
| 2016 | 0.32 | 1.55 | -2.42 | 1.74 | -7.92 | 1.44 | -1.17 |
| 2017 | -0.11 | 0.05 | -4.76 | -0.77 | -13.37 | 0.19 | -2.60 |
| 2018 | -0.04 | 1.52 | -3.01 | 0.16 | -11.00 | 1.31 | -1.24 |
| 2019 | -0.02 | 0.89 | -3.34 | 0.06 | -10.58 | 0.40 | -2.14 |
| 2020 | 0.53 | 2.39 | 0.06 | 1.02 | -3.70 | 2.18 | 0.44 |
| 2021 | 0.30 | 0.77 | -2.12 | 0.56 | -6.54 | 0.59 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.19

- Top 1% of name-days: 45% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 2.64% against 2.54%).
- Against the market: long side 1.32% a year (Sharpe 0.67), short side 1.20% (Sharpe 0.57; positive = its names lagged the market); long share 52%. Raw: long 9.19%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.05% | 0.75 | 0.00 |
| mid | 34% | 0.86% | 0.64 | 0.36 |
| high | 64% | 1.63% | 1.09 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.134% | 5.3% | 39 |
| GME@2004-01-02 | GME | -0.128% | -5.0% | 2283 |
| AVII@2004-01-02 | SRPT | -0.096% | -3.8% | 2327 |
| PBYI@2012-10-19 | PBYI | 0.090% | 3.5% | 1950 |
| MARA@2014-07-28 | MARA | 0.085% | 3.4% | 250 |
| MVIS@2004-01-02 | MVIS | -0.066% | -2.6% | 231 |
| CLVS@2011-11-16 | CLVS | 0.060% | 2.3% | 1909 |
| APA@2004-01-02 | APA | 0.055% | 2.2% | 2496 |
| SM@2004-01-02 | SM | 0.054% | 2.1% | 2297 |
| PCG@2004-01-02 | PCG | 0.053% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00815 | 199.7% | -1.6283% | -6.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00932 | 140.1% | 1.3062% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00304 | 295.4% | 0.8989% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00460 | 134.8% | -0.6205% | -2.4% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | 0.01972 | 24.8% | 0.4891% | 1.9% |  |
| 2020-03-05 | NVAX@2004-01-02 | NVAX | 0.02518 | 13.7% | 0.3448% | 1.4% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00902 | -35.6% | 0.3215% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00304 | 92.7% | -0.2816% | -1.1% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00488 | -54.2% | -0.2641% | -1.0% |  |
| 2017-08-03 | CZN@2004-01-02 | FTR | 0.01754 | -14.7% | -0.2582% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 38% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.57% against 1.51%).
- Against the market: long side 0.60% a year (Sharpe 0.30), short side 0.93% (Sharpe 0.45; positive = its names lagged the market); long share 39%. Raw: long 8.46%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 55% | 0.84% | 0.74 | 0.34 |
| high | 45% | 0.67% | 0.41 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -3.5% | 2249 |
| PBYI@2012-10-19 | PBYI | 0.048% | 3.2% | 1276 |
| HZNP@2011-07-28 | HZNP | 0.046% | 3.1% | 1593 |
| ACAD@2004-05-27 | ACAD | 0.046% | 3.0% | 2007 |
| WLL@2004-01-02 | WLL | -0.042% | -2.8% | 1968 |
| CODX@2017-07-12 | CODX | -0.042% | -2.8% | 175 |
| COTY@2013-06-13 | COTY | -0.040% | -2.7% | 1500 |
| SM@2004-01-02 | SM | 0.040% | 2.7% | 2281 |
| NXPI@2010-08-06 | NXPI | 0.040% | 2.6% | 2517 |
| W@2014-10-02 | W | -0.039% | -2.6% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00178 | 295.4% | 0.5264% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00258 | 134.8% | -0.3478% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00248 | -92.8% | -0.2296% | -1.5% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00107 | 199.7% | -0.2140% | -1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00216 | 97.6% | -0.2111% | -1.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00312 | -64.1% | -0.1998% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00210 | 92.7% | -0.1951% | -1.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00221 | 87.0% | 0.1920% | 1.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00280 | 67.6% | -0.1892% | -1.3% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00279 | 57.2% | 0.1597% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.26 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **72,837**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
