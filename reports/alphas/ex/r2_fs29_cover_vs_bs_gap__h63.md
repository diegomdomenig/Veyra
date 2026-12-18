# r2_fs29_cover_vs_bs_gap__h63

As the main score, held 63 sessions from the filing.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 151% / 12% / 53% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.20 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.24 | 0.18 |
| residual Sharpe after momentum and reversal | 0.47 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.22 |
| rank IC x 100 | -0.02 | 0.10 |
| IC t-stat | -0.33 | 1.12 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.57 |
| Sharpe, gross, best-net half-life | 0.19 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.49 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.47** | -0.23 | 0.01 | 0.25 |
| unsmoothed (h0) | 0.24 | 0.47 | -0.23 | 0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.35 | 0.04 | 0.02 | -0.16 | -0.50 | 0.01 | -0.41 | 0.07 | 0.35 | 0.39 | 0.43 | 0.36 | -0.35 | 0.49 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.24 | -0.65% | 0.88% | 7.0% |
| 2 | -0.20 | 0.23 | -0.41% | 0.62% | 4.9% |
| 5 | -0.16 | 0.21 | -0.32% | 0.51% | 4.0% |
| 10 | -0.14 | 0.19 | -0.29% | 0.44% | 3.5% |
| 20 | -0.16 | 0.13 | -0.35% | 0.38% | 3.0% |
| 40 | -0.20 | 0.07 | -0.44% | 0.34% | 2.7% |
| 60 | -0.22 | 0.03 | -0.51% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.04 | -0.05 | -0.03 | -0.03 | -0.04 | -0.03 | -0.04 | -0.03 | -0.04 | -0.03 | -0.04 | -0.02 | -0.02 | -0.02 | -0.01 | -0.02 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.00 | -0.72 | -0.00 | -0.72 | 0.34 | -0.10 |
| 2013 | 0.04 | 0.12 | -0.73 | 0.12 | -0.73 | -0.04 | -0.52 |
| 2014 | -0.08 | 0.11 | -0.51 | 0.11 | -0.51 | -0.01 | -0.40 |
| 2015 | -0.39 | -0.44 | -0.95 | -0.44 | -0.95 | -0.47 | -0.78 |
| 2016 | 0.32 | 1.56 | 1.01 | 1.56 | 1.01 | 1.85 | 1.51 |
| 2017 | -0.11 | -0.48 | -1.15 | -0.48 | -1.15 | -0.85 | -1.24 |
| 2018 | 0.10 | 0.38 | -0.22 | 0.38 | -0.22 | 0.19 | -0.17 |
| 2019 | -0.12 | 0.69 | 0.14 | 0.69 | 0.14 | 0.28 | -0.04 |
| 2020 | -0.43 | -1.26 | -1.68 | -1.26 | -1.68 | -1.06 | -1.31 |
| 2021 | 0.52 | 1.89 | 1.43 | 1.89 | 1.43 | 1.82 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 151% of the gross P&L (12% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.37% against 0.48%).
- Against the market: long side 0.98% a year (Sharpe 0.85), short side -0.51% (Sharpe -0.33; positive = its names lagged the market); long share 211%. Raw: long 8.84%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.33% | 0.30 | 0.35 |
| mid | 4% | 0.02% | 0.01 | 0.35 |
| high | 27% | 0.13% | 0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.105% | 21.7% | 1837 |
| TSLA@2010-06-29 | TSLA | -0.073% | -15.3% | 2397 |
| MYGN@2004-01-02 | MYGN | 0.059% | 12.2% | 2370 |
| HTI@2004-11-01 | HALO | 0.056% | 11.7% | 2320 |
| URI@2004-01-02 | URI | 0.056% | 11.6% | 2417 |
| AZPN@2004-01-02 | AZPN | 0.055% | 11.4% | 2203 |
| RUN@2015-08-05 | RUN | -0.054% | -11.2% | 1157 |
| UBNT@2011-10-14 | UI | 0.054% | 11.2% | 2189 |
| IDTI@2004-01-02 |  | 0.052% | 10.7% | 1706 |
| WD@2010-12-15 | WD | -0.051% | -10.6% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00181 | 295.4% | 0.5337% | 11.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00247 | 199.7% | 0.4933% | 10.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00109 | 281.1% | -0.3053% | -6.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00248 | 114.4% | -0.2839% | -5.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00296 | 91.1% | 0.2694% | 5.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00240 | 95.9% | 0.2298% | 4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00140 | 145.0% | 0.2031% | 4.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00179 | 112.4% | 0.2016% | 4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00161 | 121.7% | 0.1953% | 4.1% |  |
| 2016-02-12 | COUP@2014-03-07 | QUOT | -0.00548 | 35.4% | -0.1941% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.03 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **9,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
