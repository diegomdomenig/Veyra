# r2_ps18_lowvol_move_rev__int_top

Interaction alone (+ sum clip(av, -1, 1) z / sqrt 3) within the more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.32 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -87% / 16% / -77% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.16 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | -0.16 |
| residual Sharpe after momentum and reversal | -0.26 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.20 |
| rank IC x 100 | -0.11 | -0.13 |
| IC t-stat | -2.21 | -2.32 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.46 |
| Sharpe, gross, best-net half-life | -0.21 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.21 | **-0.26** | 0.21 | -0.12 | 0.23 |
| unsmoothed (h0) | -0.26 | 0.16 | 0.00 | -0.22 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | 0.23 | -0.01 | -0.05 | 0.02 | 0.42 | 0.15 | 0.05 | 0.17 | -0.17 | -0.19 | -0.29 | -0.16 | 0.07 | 0.31 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.92 | -0.26 | -9.75% | 9.07% | 72.0% |
| 2 | -3.54 | -0.30 | -6.35% | 5.56% | 44.2% |
| 5 | -2.56 | -0.37 | -4.81% | 3.87% | 30.7% |
| 10 | -2.00 | -0.41 | -3.88% | 2.83% | 22.5% |
| 20 | -1.54 | -0.40 | -3.10% | 2.04% | 16.2% |
| 40 | -1.10 | -0.30 | -2.37% | 1.47% | 11.7% |
| 60 | -0.87 | -0.21 | -1.96% | 1.23% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.11 | -0.13 | -0.16 | -0.10 | -0.12 | -0.05 | -0.06 | -0.04 | -0.06 | 0.01 | -0.03 | -0.09 | -0.12 | -0.09 | -0.03 | -0.07 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -1.21 | -1.81 | -0.70 | -8.18 | -1.21 | -1.81 |
| 2013 | -0.08 | -0.39 | -1.38 | 0.26 | -8.81 | -0.39 | -1.38 |
| 2014 | -0.09 | 0.23 | -0.55 | -0.82 | -7.52 | 0.23 | -0.55 |
| 2015 | -0.23 | -0.29 | -1.04 | -1.12 | -7.44 | -0.29 | -1.04 |
| 2016 | 0.21 | -0.61 | -1.46 | -0.09 | -6.61 | -0.61 | -1.46 |
| 2017 | 0.03 | 0.75 | -0.02 | 0.91 | -6.34 | 0.75 | -0.02 |
| 2018 | -0.32 | 0.30 | -0.47 | -1.29 | -8.81 | 0.30 | -0.47 |
| 2019 | -0.33 | -0.85 | -1.74 | -0.96 | -8.30 | -0.85 | -1.74 |
| 2020 | 0.19 | -0.79 | -1.24 | 0.22 | -2.97 | -0.79 | -1.24 |
| 2021 | -0.28 | 0.59 | 0.13 | 0.14 | -4.07 | 0.59 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.21

- Top 1% of name-days: -87% of the gross P&L (16% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.68% against -0.48%).
- Against the market: long side -0.09% a year (Sharpe -0.04), short side -0.39% (Sharpe -0.21; positive = its names lagged the market); long share 18%. Raw: long 7.76%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.08% | -0.63 | 0.01 |
| mid | 50% | -0.24% | -0.20 | 0.37 |
| high | 33% | -0.16% | -0.08 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.164% | 34.1% | 39 |
| GME@2004-01-02 | GME | 0.134% | -27.9% | 2284 |
| TSLA@2010-06-29 | TSLA | 0.086% | -17.8% | 2517 |
| MARA@2014-07-28 | MARA | 0.081% | -16.9% | 250 |
| ARRY@2004-01-02 |  | 0.069% | -14.3% | 689 |
| BLNK@2018-02-14 | BLNK | 0.060% | -12.4% | 335 |
| SQ@2015-11-19 | SQ | 0.056% | -11.5% | 1278 |
| BVSN@2004-01-02 | BVSN | 0.054% | -11.1% | 224 |
| CLVS@2011-11-16 | CLVS | -0.054% | 11.1% | 1911 |
| SAM@2004-01-02 | SAM | 0.051% | -10.6% | 1725 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01112 | 140.1% | -1.5575% | 32.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00320 | 199.7% | 0.6382% | -13.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00615 | 85.8% | 0.5277% | -11.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00318 | 134.8% | 0.4292% | -8.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00139 | 295.4% | -0.4093% | 8.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00476 | 68.6% | 0.3268% | -6.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00666 | 46.8% | 0.3114% | -6.5% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00920 | 31.8% | 0.2929% | -6.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00302 | 92.7% | 0.2796% | -5.8% |  |
| 2021-02-16 | MVIS@2004-01-02 | MVIS | 0.00903 | 29.4% | 0.2655% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 9% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.47% against -0.42%).
- Against the market: long side -0.39% a year (Sharpe -0.20), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 94%. Raw: long 7.48%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 127% | -0.54% | -0.58 | 0.34 |
| high | -27% | 0.11% | 0.09 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.062% | -14.7% | 2249 |
| ACAD@2004-05-27 | ACAD | -0.055% | 13.1% | 2006 |
| BLI@2004-01-02 | BIG | -0.051% | 12.0% | 2434 |
| DVN@2004-01-02 | DVN | 0.049% | -11.7% | 2517 |
| ERI@2014-09-22 | CZR | 0.042% | -10.0% | 877 |
| GOOS@2017-03-16 | GOOS | -0.042% | 9.9% | 717 |
| AKS@2004-01-02 | AKS | 0.040% | -9.6% | 875 |
| SIG@2004-11-16 | SIG | -0.040% | 9.5% | 2376 |
| IST@2004-01-02 | MT | -0.039% | 9.2% | 2369 |
| PLNT@2015-08-06 | PLNT | -0.038% | 9.1% | 1105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00194 | 140.1% | -0.2714% | 6.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00218 | 99.8% | -0.2175% | 5.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00179 | 112.2% | -0.2010% | 4.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00214 | -84.5% | -0.1805% | 4.3% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00086 | 199.7% | 0.1716% | -4.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00186 | 85.8% | 0.1598% | -3.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00202 | 77.5% | -0.1564% | 3.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00284 | -55.0% | -0.1560% | 3.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00178 | 87.0% | 0.1553% | -3.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00228 | 67.6% | -0.1542% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.13 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **18,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
