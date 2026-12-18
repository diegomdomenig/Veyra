# r2_pr20_semibeta_spread__mc_mm_xrv

As __mc_mm, neutral also to residual volatility (resvol).

Family PX-R, catalogue idea PR20; neutralisation: industry+style:beta,vol,size,resvol; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 12% / -42% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style:beta,vol,size,resvol** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.04 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | -0.01 |
| residual Sharpe after momentum and reversal | 0.53 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.13 |
| rank IC x 100 | 0.20 | 0.77 |
| IC t-stat | 1.88 | 4.14 |
| P&L t-stat, gross, unsmoothed | 0.98 | -0.02 |
| Sharpe, gross, best-net half-life | 0.25 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.07 |
| best-net half-life | 10 | 60 |
| style R² | 0.56 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.53** | -0.19 | -0.05 | 0.13 |
| unsmoothed (h0) | 0.30 | 0.53 | -0.19 | -0.05 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.54 | 0.06 | 0.00 | -0.37 | -0.38 | 0.13 | -0.22 | 0.26 | 0.30 | 0.22 | 0.43 | 0.29 | -0.35 | 0.56 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.30 | -0.40% | 0.86% | 6.8% |
| 2 | -0.07 | 0.28 | -0.16% | 0.56% | 4.4% |
| 5 | -0.05 | 0.26 | -0.11% | 0.46% | 3.6% |
| 10 | -0.04 | 0.25 | -0.09% | 0.41% | 3.2% |
| 20 | -0.07 | 0.22 | -0.16% | 0.37% | 3.0% |
| 40 | -0.15 | 0.14 | -0.31% | 0.36% | 2.9% |
| 60 | -0.22 | 0.08 | -0.45% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.21 | 0.20 | 0.20 | 0.20 | 0.20 | 0.21 | 0.22 | 0.21 | 0.24 | 0.23 | 0.23 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.27 | 0.55 | 1.27 | 0.55 | 1.49 | 1.03 |
| 2013 | 0.28 | -1.14 | -1.91 | -1.14 | -1.91 | -1.38 | -1.86 |
| 2014 | 0.36 | 0.69 | 0.13 | 0.69 | 0.13 | 0.67 | 0.33 |
| 2015 | 0.11 | 0.67 | 0.18 | 0.67 | 0.18 | 0.78 | 0.49 |
| 2016 | 0.55 | 1.90 | 1.39 | 1.90 | 1.39 | 2.06 | 1.75 |
| 2017 | 0.28 | 0.38 | -0.26 | 0.38 | -0.26 | 0.30 | -0.09 |
| 2018 | -0.22 | -0.05 | -0.62 | -0.05 | -0.62 | -0.33 | -0.66 |
| 2019 | -0.01 | 0.24 | -0.44 | 0.24 | -0.44 | 0.15 | -0.27 |
| 2020 | -0.58 | -0.90 | -1.20 | -0.90 | -1.20 | -1.21 | -1.40 |
| 2021 | 0.62 | 0.71 | 0.38 | 0.71 | 0.38 | 0.83 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 0% of the gross P&L (12% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.75% against 0.71%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side 0.79% (Sharpe 0.51; positive = its names lagged the market); long share -9%. Raw: long 7.78%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 0.83% | 0.74 | 0.34 |
| mid | 11% | 0.08% | 0.07 | 0.34 |
| high | -27% | -0.19% | -0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.052% | -7.3% | 2517 |
| AMD@2004-01-02 | AMD | -0.039% | -5.5% | 1532 |
| TRGP@2010-12-07 | TRGP | -0.039% | -5.5% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.038% | -5.3% | 2517 |
| NAV@2004-01-02 |  | -0.034% | -4.8% | 2411 |
| NVDA@2004-01-02 | NVDA | -0.034% | -4.8% | 2517 |
| SHOP@2015-05-21 | SHOP | -0.032% | -4.5% | 1407 |
| ITCI@2014-01-31 | ITCI | -0.031% | -4.3% | 1595 |
| ETSY@2015-04-16 | ETSY | -0.030% | -4.3% | 1449 |
| CRR@2004-01-02 | CRR | 0.029% | 4.0% | 1721 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00165 | 83.0% | 0.1369% | 1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00136 | 95.2% | 0.1298% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00072 | 171.6% | -0.1233% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00056 | 199.7% | 0.1116% | 1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00126 | 85.3% | -0.1075% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00114 | -92.8% | 0.1058% | 1.5% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00144 | 72.4% | -0.1045% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00089 | 112.2% | -0.0999% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00085 | 110.5% | -0.0943% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00135 | 68.6% | 0.0923% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **10,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
