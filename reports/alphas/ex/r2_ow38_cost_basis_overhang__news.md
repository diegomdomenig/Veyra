# r2_ow38_cost_basis_overhang__news

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; zc where its sign matches the 21-session news (variant e).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -136% / 16% / 13% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | 0.0055 / 2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.92% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.41 | -0.30 |
| residual Sharpe after momentum and reversal | 0.56 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.16 | 0.33 |
| IC t-stat | 1.29 | 2.01 |
| P&L t-stat, gross, unsmoothed | -1.08 | -0.90 |
| Sharpe, gross, best-net half-life | 0.54 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.80 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.56** | 0.62 | -0.12 | 0.62 |
| unsmoothed (h0) | -0.41 | -0.08 | 0.29 | -0.63 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.27 | 0.00 | 0.09 | -0.02 | -0.22 | 0.71 | 0.10 | 0.54 | 0.29 | -0.41 | -0.42 | -0.24 | -0.31 | 0.26 | 0.80 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | -0.41 | -5.08% | 3.29% | 26.1% |
| 2 | -0.82 | -0.33 | -3.03% | 1.55% | 12.3% |
| 5 | -0.57 | -0.22 | -2.09% | 1.06% | 8.4% |
| 10 | -0.31 | -0.03 | -1.13% | 0.78% | 6.2% |
| 20 | -0.01 | 0.21 | -0.04% | 0.57% | 4.5% |
| 40 | 0.24 | 0.43 | 0.87% | 0.44% | 3.5% |
| 60 | 0.36 | 0.54 | 1.28% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.17 | 0.19 | 0.20 | 0.20 | 0.24 | 0.21 | 0.23 | 0.25 | 0.21 | 0.27 | 0.28 | 0.32 | 0.31 | 0.34 | 0.38 | 0.37 | 0.43 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.57 | -0.82 | -2.37 | -4.08 | -0.57 | -0.82 |
| 2013 | 0.10 | 0.83 | 0.56 | 0.88 | -0.72 | 0.83 | 0.56 |
| 2014 | -0.02 | 0.94 | 0.73 | 0.86 | -0.25 | 0.94 | 0.73 |
| 2015 | 0.39 | 1.77 | 1.58 | 0.42 | -0.63 | 1.77 | 1.58 |
| 2016 | -0.35 | -1.41 | -1.64 | -1.62 | -2.87 | -1.41 | -1.64 |
| 2017 | 0.11 | 1.29 | 1.09 | 0.37 | -1.04 | 1.29 | 1.09 |
| 2018 | 0.55 | 1.35 | 1.14 | -0.13 | -1.53 | 1.35 | 1.14 |
| 2019 | 0.26 | 0.04 | -0.18 | -0.92 | -2.13 | 0.04 | -0.18 |
| 2020 | 0.37 | 0.48 | 0.36 | -0.83 | -1.31 | 0.48 | 0.36 |
| 2021 | 0.49 | 0.69 | 0.55 | -0.69 | -1.52 | 0.69 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -136% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.99% against 1.93%).
- Against the market: long side 1.01% a year (Sharpe 0.59), short side 0.92% (Sharpe 0.36; positive = its names lagged the market); long share 53%. Raw: long 8.87%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.36% | 0.25 | 0.36 |
| mid | 73% | 1.40% | 0.89 | 0.34 |
| high | 9% | 0.17% | 0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.092% | 4.7% | 2014 |
| CPE@2004-01-02 | CPE | 0.059% | 3.1% | 1426 |
| CLVS@2011-11-16 | CLVS | 0.055% | 2.9% | 1913 |
| STMP@2004-01-02 |  | 0.053% | 2.8% | 2475 |
| SM@2004-01-02 | SM | 0.051% | 2.6% | 2307 |
| ITCI@2014-01-31 | ITCI | -0.048% | -2.5% | 1595 |
| MGNX@2013-10-10 | MGNX | -0.048% | -2.5% | 1742 |
| ESI@2004-01-02 | ESI | 0.047% | 2.4% | 691 |
| GME@2004-01-02 | GME | 0.047% | 2.4% | 2285 |
| ALLK@2018-07-19 | ALLK | -0.046% | -2.4% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00285 | 281.1% | 0.7997% | 4.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00329 | 199.7% | 0.6577% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00112 | 295.4% | -0.3314% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00232 | 140.1% | -0.3250% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00161 | 170.8% | -0.2754% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00234 | 110.5% | -0.2584% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2327% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00167 | 130.0% | -0.2170% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00134 | 151.2% | 0.2026% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 130.4% | -0.2011% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 270% of the gross P&L (17% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -1.56% against -1.54%).
- Against the market: long side -0.73% a year (Sharpe -0.46), short side -0.82% (Sharpe -0.27; positive = its names lagged the market); long share 47%. Raw: long 7.15%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | -0.12% | -0.08 | 0.36 |
| mid | 30% | -0.47% | -0.30 | 0.33 |
| high | 62% | -0.95% | -0.55 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.078% | -5.1% | 2012 |
| AMC@2013-12-18 | AMC | 0.056% | -3.7% | 1491 |
| LL@2007-11-09 | LL | -0.055% | 3.6% | 2075 |
| MGNX@2013-10-10 | MGNX | -0.055% | 3.6% | 1742 |
| TGI@2004-01-02 | TGI | -0.051% | 3.3% | 2517 |
| STRP@2013-08-01 |  | 0.050% | -3.2% | 565 |
| ESPR@2013-06-26 | ESPR | 0.047% | -3.0% | 1762 |
| BOOT@2014-10-30 | BOOT | 0.046% | -3.0% | 1471 |
| LORL@2005-12-08 | LORL | -0.045% | 2.9% | 2390 |
| ITMN@2004-01-02 |  | -0.044% | 2.9% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00190 | 281.1% | 0.5352% | -3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00221 | 170.8% | -0.3767% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00188 | 199.7% | 0.3746% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00232 | 151.2% | 0.3509% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00194 | 171.6% | -0.3321% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00232 | 130.4% | -0.3023% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00206 | 145.0% | -0.2989% | 1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00241 | 108.0% | 0.2606% | -1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00221 | 112.2% | 0.2481% | -1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00168 | 140.1% | -0.2356% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.16 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **33,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
