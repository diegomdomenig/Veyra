# r2_nw7_large_move_no_news_reversal__up_hold42_large

__up_hold42 in the large half (market-cap rank <= 1,000).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.85 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.90 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 1.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.61 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.55 | 0.32 |
| residual Sharpe after momentum and reversal | 0.85 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.54 |
| rank IC x 100 | 0.43 | -0.03 |
| IC t-stat | 2.94 | -0.28 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.06 |
| Sharpe, gross, best-net half-life | 0.90 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.36 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.90 | **0.85** | -0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.36 | 0.01 | 0.10 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.05 | -0.08 | -0.28 | 0.39 | -0.09 | -0.06 | -0.02 | 0.10 | -0.14 | -0.03 | -0.03 | 0.10 | -0.03 | 0.05 | 0.24 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.55 | -0.39% | 0.96% | 7.6% |
| 2 | -0.09 | 0.57 | -0.13% | 0.71% | 5.6% |
| 5 | 0.09 | 0.69 | 0.12% | 0.61% | 4.9% |
| 10 | 0.25 | 0.82 | 0.34% | 0.54% | 4.3% |
| 20 | 0.38 | 0.90 | 0.51% | 0.46% | 3.7% |
| 40 | 0.44 | 0.90 | 0.61% | 0.39% | 3.1% |
| 60 | 0.42 | 0.84 | 0.60% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.41 | 0.40 | 0.38 | 0.42 | 0.44 | 0.45 | 0.45 | 0.44 | 0.43 | 0.44 | 0.44 | 0.46 | 0.48 | 0.48 | 0.48 | 0.47 | 0.45 | 0.44 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.06 | 0.49 | 0.85 | -0.07 | 1.09 | 0.59 |
| 2013 | 0.13 | 0.79 | 0.21 | 0.93 | 0.02 | 0.98 | 0.50 |
| 2014 | 0.71 | 0.99 | 0.37 | 0.33 | -0.77 | 1.15 | 0.64 |
| 2015 | 0.69 | 1.20 | 0.63 | 1.14 | 0.19 | 0.94 | 0.45 |
| 2016 | -0.07 | 0.16 | -0.29 | -1.11 | -1.94 | 0.43 | 0.03 |
| 2017 | 0.54 | 1.02 | 0.38 | 0.37 | -0.63 | 0.90 | 0.34 |
| 2018 | 0.28 | 2.79 | 2.14 | 1.78 | 0.87 | 3.01 | 2.44 |
| 2019 | 0.29 | 0.36 | -0.17 | -0.30 | -1.17 | -0.19 | -0.65 |
| 2020 | 0.86 | 0.90 | 0.47 | 1.23 | 0.61 | 1.03 | 0.63 |
| 2021 | 0.77 | 0.53 | 0.08 | 0.43 | -0.24 | 0.32 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.90

- Top 1% of name-days: 3% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.19% against 1.23%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 1.17% (Sharpe 0.73; positive = its names lagged the market); long share 5%. Raw: long 7.93%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 1.51% | 1.01 | 0.20 |
| mid | -55% | -0.68% | -0.53 | 0.35 |
| high | 32% | 0.39% | 0.43 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIG@2004-01-02 | RIG | 0.045% | 3.7% | 1950 |
| GLNG@2004-01-02 | GLNG | -0.043% | -3.5% | 2517 |
| PPC@2009-12-29 | PPC | -0.043% | -3.5% | 2493 |
| STMP@2004-01-02 |  | 0.042% | 3.4% | 2475 |
| FSL@2011-05-26 |  | -0.040% | -3.3% | 902 |
| MOXC@2016-11-15 | MOXC | 0.040% | 3.3% | 85 |
| GERN@2004-01-02 | GERN | 0.039% | 3.2% | 81 |
| LINTA@2006-05-10 | QRTEA | -0.037% | -3.0% | 2497 |
| ATOS@2012-11-08 | ATOS | 0.037% | 3.0% | 21 |
| SU@2004-01-02 | SU | 0.036% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00295 | 109.7% | -0.3236% | -2.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00375 | -81.2% | 0.3048% | 2.5% | yes |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00412 | -62.9% | 0.2592% | 2.1% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00405 | 51.3% | -0.2078% | -1.7% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00308 | -66.0% | 0.2033% | 1.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00417 | -48.4% | 0.2019% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00202 | 95.2% | -0.1927% | -1.6% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00314 | 57.8% | -0.1814% | -1.5% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00484 | -35.6% | 0.1725% | 1.4% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00277 | -62.3% | 0.1724% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -65% of the gross P&L (19% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.90% against 0.82%).
- Against the market: long side 0.13% a year (Sharpe 0.10), short side 0.71% (Sharpe 0.37; positive = its names lagged the market); long share 15%. Raw: long 7.98%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 1.27% | 0.95 | 0.18 |
| mid | -54% | -0.45% | -0.34 | 0.35 |
| high | -0% | -0.00% | -0.00 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.110% | -13.5% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.064% | 7.8% | 2014 |
| PANL@2004-01-02 | OLED | 0.059% | 7.2% | 2517 |
| SAM@2004-01-02 | SAM | -0.054% | -6.5% | 2517 |
| RIG@2004-01-02 | RIG | 0.050% | 6.0% | 1950 |
| ANAC@2010-11-24 |  | -0.046% | -5.7% | 568 |
| KSS@2004-01-02 | KSS | -0.044% | -5.4% | 2517 |
| RCL@2004-01-02 | RCL | 0.042% | 5.1% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.041% | 5.0% | 1151 |
| H@2009-11-05 | H | 0.039% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00648 | 95.2% | -0.6166% | -7.5% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | -0.01129 | -39.7% | 0.4487% | 5.5% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00773 | 57.2% | -0.4422% | -5.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00366 | 109.7% | -0.4018% | -4.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00357 | -81.2% | 0.2898% | 3.5% | yes |
| 2021-05-27 | AMC@2013-12-18 | AMC | -0.00635 | 35.6% | -0.2259% | -2.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00341 | -62.9% | 0.2146% | 2.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00224 | 92.6% | -0.2076% | -2.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00378 | 54.5% | -0.2058% | -2.5% |  |
| 2020-07-24 | SAM@2004-01-02 | SAM | -0.00780 | 25.7% | -0.2001% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.27 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **55,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
